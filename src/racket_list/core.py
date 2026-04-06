from __future__ import annotations

import os
import re
import json
import urllib.request
from typing import List, Dict, Tuple, Optional

from racket_list.constants import (
    BOOL_LITERAL_LABELS,
    CAT_BOOL_NULL,
    CAT_KEYWORD,
    CAT_LIST_VALUE,
    CAT_NUMBER,
    CAT_STRING,
    CAT_VARIABLE,
    FIRST_REST_EMPTY_LABELS,
    FOLD_LABELS,
    LBL_DEFINE,
    LBL_FILTER,
    LBL_LIST,
    LBL_MAP,
    LBL_RANGE,
    LBL_SORT,
    LBL_TAKE,
    LIST_LIKE_SOURCE_LABELS,
    MAP_FILTER_LABELS,
)

"""Pure core helpers for codegen, formatting, tracing, and OneCompiler contracts.

Purpose:
- Keep deterministic business logic outside UI/runtime transport code.
- Provide stable, testable helpers used by `src/main.py` and unit tests.

Linked usage:
- `src/main.py`: imports codegen, trace-source, payload, and parse helpers.
- `tests/test_core.py` + transport tests: direct validation of contracts.

Traceability:
- REQ-CORE-FUNC-001/002/006/009: code generation + syntax/check shaping.
- REQ-UI-FUNC-016..019: normalized status formatting.
- REQ-CORE-FUNC-007: trace parsing robustness.
"""


def env_truthy(name: str, default: str = "0") -> bool:
    """Return True for common truthy env values.

    Traceability:
    - REQ-BUILD-NFR-001: predictable env-driven behavior across UV run paths.
    """
    v = str(os.environ.get(name, default)).lower()
    return v in ("1", "true", "yes", "on")


def select_onecompiler_web_target(api_url: str, proxy_url: str, origin_host: str = "") -> str:
    """Choose web OneCompiler target URL based on browser origin.

    Behavior:
    - If no proxy is configured, use api_url.
    - If running from a local origin (localhost/127.0.0.1/::1/0.0.0.0),
      prefer api_url so local web test runs do not route through proxy.
    - Otherwise (non-local origin, e.g. GitHub Pages), use proxy_url.

        Traceability:
        - REQ-CORE-FUNC-002: browser-safe OneCompiler transport routing.
        - REQ-CORE-POL-002: deterministic external request target selection.
    """

    api = str(api_url or "").strip()
    proxy = str(proxy_url or "").strip()
    host = str(origin_host or "").strip().lower()
    if ":" in host:
        host = host.split(":", 1)[0]

    if not proxy:
        return api

    local_hosts = {"localhost", "127.0.0.1", "::1", "0.0.0.0"}
    if host in local_hosts or host.startswith("127."):
        return api or proxy

    return proxy


# ----------------- Code generation (pure) -----------------
def _nested_expr(kind: str, args: List[str]) -> str:
    if kind == LBL_LIST:
        return f"(list {' '.join(args)})" if args else "(list)"
    if kind == LBL_RANGE:
        return f"(range {' '.join(args)})" if args else "(range)"
    return kind


def _format_take_expr(labels: List[str]) -> str | None:
    if len(labels) < 2:
        return None
    source = labels[1]
    if source == LBL_LIST:
        if len(labels) == 2:
            return "(take (list))"
        if len(labels) == 3:
            return f"(take (list) {labels[2]})"
        nested = _nested_expr(LBL_LIST, labels[2:-1])
        return f"(take {nested} {labels[-1]})"
    if source == LBL_RANGE:
        if len(labels) == 2:
            return "(take (range))"
        if len(labels) == 3:
            return f"(take (range {labels[2]}))"
        if len(labels) == 4:
            return f"(take (range {labels[2]} {labels[3]}))"
        nested = _nested_expr(LBL_RANGE, labels[2:-1])
        return f"(take {nested} {labels[-1]})"
    return None


def _format_sort_expr(labels: List[str]) -> str | None:
    sort_comparators = {"<", ">", "<=", ">=", "="}

    if len(labels) < 2:
        return None
    source = labels[1]
    if source == LBL_LIST:
        tail = labels[2:]
        if not tail:
            return "(sort (list))"
        has_comparator = tail[-1] in sort_comparators
        list_args = tail[:-1] if has_comparator else tail
        nested = _nested_expr(LBL_LIST, list_args)
        if has_comparator:
            return f"(sort {nested} {tail[-1]})"
        return f"(sort {nested})"
    if source == LBL_RANGE:
        tail = labels[2:]
        if not tail:
            return "(sort (range))"
        has_comparator = tail[-1] in sort_comparators
        range_args = tail[:-1] if has_comparator else tail
        nested = _nested_expr(LBL_RANGE, range_args)
        if has_comparator:
            return f"(sort {nested} {tail[-1]})"
        return f"(sort {nested})"
    return None


def _format_cons_expr(labels: List[str]) -> str | None:
    if len(labels) < 3:
        return None

    head = labels[0]
    if head != "cons":
        return None

    first_arg = labels[1]
    source = labels[2]

    if source in {LBL_LIST, LBL_RANGE}:
        nested = _nested_expr(source, labels[3:])
        return f"(cons {first_arg} {nested})"

    return None


def _format_nested_map_expr(labels: List[str]) -> str | None:
    if LBL_MAP not in labels[1:]:
        return None
    map_idx = labels.index(LBL_MAP, 1)
    map_fn_idx = map_idx + 1
    map_source_idx = map_idx + 2
    if map_source_idx >= len(labels) or labels[map_source_idx] not in LIST_LIKE_SOURCE_LABELS:
        return None

    head = labels[0]
    before_map_args = labels[1:map_idx]
    map_fn = labels[map_fn_idx] if map_fn_idx < len(labels) else "_"
    map_source = labels[map_source_idx]
    source_args = labels[map_source_idx + 1 :]
    nested_source = _nested_expr(map_source, source_args)
    nested_map = f"(map {map_fn} {nested_source})"
    parts = [head] + before_map_args + [nested_map]
    return f"({' '.join(parts)})"


def _format_nested_list_expr(labels: List[str]) -> str | None:
    if LBL_LIST not in labels[1:]:
        return None
    idx = labels.index(LBL_LIST, 1)
    head = labels[0]
    before_list_args = labels[1:idx]
    list_args = labels[idx + 1 :]
    nested_list = _nested_expr(LBL_LIST, list_args)
    parts = [head] + before_list_args + [nested_list]
    return f"({' '.join(parts)})"


def _format_tokens(labels: List[str]) -> str:
    if not labels:
        return ""

    head = labels[0]

    if head in FIRST_REST_EMPTY_LABELS and len(labels) >= 2 and labels[1] in LIST_LIKE_SOURCE_LABELS:
        nested = _nested_expr(labels[1], labels[2:])
        return f"({head} {nested})"

    if head in MAP_FILTER_LABELS and len(labels) >= 3 and labels[2] in LIST_LIKE_SOURCE_LABELS:
        nested = _nested_expr(labels[2], labels[3:])
        return f"({head} {labels[1]} {nested})"

    if head in FOLD_LABELS and len(labels) >= 4 and labels[3] in LIST_LIKE_SOURCE_LABELS:
        nested = _nested_expr(labels[3], labels[4:])
        return f"({head} {labels[1]} {labels[2]} {nested})"

    if head == LBL_TAKE:
        expr = _format_take_expr(labels)
        if expr is not None:
            return expr

    if head == LBL_SORT:
        expr = _format_sort_expr(labels)
        if expr is not None:
            return expr

    cons_expr = _format_cons_expr(labels)
    if cons_expr is not None:
        return cons_expr

    nested_map = _format_nested_map_expr(labels)
    if nested_map is not None:
        return nested_map

    nested_list = _format_nested_list_expr(labels)
    if nested_list is not None:
        return nested_list

    return f"({' '.join(labels)})"


def generate_racket_code_for_line(current_line_pills: List[Dict]) -> str:
    """Generates Racket code string for a single line of pills.

    Pills are dictionaries with at least keys: 'label' and 'category'.
    """
    if not current_line_pills:
        return ""

    first_pill = current_line_pills[0]
    if first_pill.get("label") == LBL_DEFINE and len(current_line_pills) >= 2:
        name = current_line_pills[1].get("label", "_unnamed_")
        if len(current_line_pills) == 2:
            return f"({first_pill.get('label')} {name})"

        # Function define (teaching scope): define <fname> <param> <body...>
        # Render as real Racket: (define (fname param) <body-expr>)
        if (
            len(current_line_pills) >= 3
            and current_line_pills[1].get("category") == CAT_VARIABLE
            and current_line_pills[2].get("category") == CAT_VARIABLE
        ):
            param = current_line_pills[2].get("label", "arg")
            body_pills = current_line_pills[3:]
            if not body_pills:
                return f"({first_pill.get('label')} ({name} {param}))"

            body_labels = [p.get("label", "") for p in body_pills]
            # Body is an expression; current UI builds it as a flat sequence.
            body_expr = f"({' '.join(body_labels)})" if len(body_labels) > 1 else body_labels[0]
            return f"({first_pill.get('label')} ({name} {param}) {body_expr})"

        # Variable define
        value_pills = current_line_pills[2:]
        if not value_pills:
            return f"({first_pill.get('label')} {name})"

        if (
            len(value_pills) == 1
            and value_pills[0].get("category") in [
                CAT_VARIABLE,
                CAT_NUMBER,
                CAT_STRING,
                CAT_LIST_VALUE,
                CAT_BOOL_NULL,
            ]
        ):
            return f"({first_pill.get('label')} {name} {value_pills[0].get('label')})"

        value_expr_parts = [p.get("label", "") for p in value_pills]
        return f"({first_pill.get('label')} {name} ({' '.join(value_expr_parts)}))"

    if len(current_line_pills) == 1:
        pill = current_line_pills[0]
        if pill.get("category") in [CAT_VARIABLE, CAT_NUMBER, CAT_STRING, CAT_LIST_VALUE] or (
            pill.get("category") == CAT_KEYWORD and pill.get("label") in BOOL_LITERAL_LABELS
        ):
            return pill.get("label", "")
        else:
            return f"({pill.get('label', '')})"

    labels = [p.get("label", "") for p in current_line_pills]
    return _format_tokens(labels)


def generate_racket_code(all_lines: List[List[Dict]]) -> str:
    """Generate full program text from builder lines, skipping empty lines.

    Traceability:
    - REQ-CORE-FUNC-001: Code View generation must mirror the builder state.
    """
    code_lines: List[str] = []
    for line_pills in all_lines:
        line_code = generate_racket_code_for_line(line_pills)
        if line_code:
            code_lines.append(line_code)
    return "\n".join(code_lines)


# ----------------- Formatting and error helpers (pure) -----------------
def extract_error_line_index(error_text: str) -> Optional[int]:
    """Extract a zero-based line index from common Racket/OneCompiler messages."""
    if not error_text:
        return None
    m = re.search(r"main\.rkt:(\d+)(?::\d+)?", error_text)
    if m:
        try:
            return max(0, int(m.group(1)) - 1)
        except ValueError:
            pass
    m2 = re.search(r"line\s+(\d+)", error_text, re.IGNORECASE)
    if m2:
        try:
            return max(0, int(m2.group(1)) - 1)
        except ValueError:
            pass
    return None


def _friendly_type(type_name: str) -> str:
    """Map low-level contract type names into learner-friendly phrases."""
    mapping = {
        "integer?": "an integer",
        "exact-integer?": "an integer",
        "real?": "a real number",
        "number?": "a number",
        "string?": "text",
        "boolean?": "true/false",
        "list?": "a list",
        "pair?": "a pair",
        "symbol?": "a symbol",
        "procedure?": "a function",
    }
    return mapping.get(type_name, type_name.replace("?", "") if isinstance(type_name, str) else str(type_name))


def beautify_stdout(stdout_text: str) -> str:
    """Normalize stdout into readable learner-facing result text.

    Traceability:
    - REQ-UI-FUNC-016: OneCompiler output readability.
    """
    if not stdout_text:
        return "No output."
    lines = [ln.strip() for ln in stdout_text.splitlines()]
    pretty_lines = []
    for ln in lines:
        if ln == "#t":
            pretty_lines.append("true")
        elif ln == "#f":
            pretty_lines.append("false")
        else:
            pretty_lines.append(ln)
    text = "\n".join([l for l in pretty_lines if l != ""]).strip()
    return text or "No output."


def simplify_error_output(err_text: str) -> str:
    """Condense noisy runtime errors into concise, actionable feedback.

    Traceability:
    - REQ-UI-FUNC-016 and REQ-UI-FUNC-019: readable/high-contrast error states.
    """
    if not err_text:
        return "An error occurred."
    filtered = []
    for ln in err_text.splitlines():
        if ln.startswith("Error: Command failed:"):
            continue
        filtered.append(ln)
    cleaned = "\n".join(filtered).strip()

    fn_match = re.search(r"^([^\s:][^:]*):\s+contract violation", cleaned, flags=re.MULTILINE)
    expected_match = re.search(r"expected:\s+([^\n\r]+)", cleaned)
    given_match = re.search(r"given:\s+([^\n\r]+)", cleaned)

    if fn_match and expected_match and given_match:
        fn = fn_match.group(1).strip()
        expected = _friendly_type(expected_match.group(1).strip())
        given = given_match.group(1).strip()
        if given.startswith('"') and given.endswith('"') and len(given) > 1:
            given = given[1:-1]
        return (
            f"Type mismatch in '{fn}': expected {expected}, but got {given}.\n\n"
            f"Tip: Make sure the argument you pass to '{fn}' matches what it expects."
        )

    lines = cleaned.splitlines()
    if len(lines) > 8:
        return "\n".join(lines[:6]) + "\n…"
    return cleaned


def format_onecompiler_for_display(result_dict: Dict) -> Tuple[str, str, str]:
    """Return (status_text, details_text, color) for the result panel.

    Color is a string so callers outside Flet can still test it. UI can map it to theme.
    """
    ok = bool(result_dict.get("isValid"))
    if ok:
        raw_out = result_dict.get("simulatedEvaluation") or ""
        pretty = beautify_stdout(raw_out.replace("// OneCompiler: No output", "").strip())
        status = "Code ran successfully."
        if pretty.lower() == "no output.":
            details = (
                "No output. This is normal for definitions like (define …). "
                "Add an expression (e.g., x or (even? x)) to see a result."
            )
        else:
            details = f"Result:\n{pretty}"
        return status, details, "green"
    else:
        err = result_dict.get("simulatedEvaluation") or result_dict.get("message") or "An error occurred."
        simplified = simplify_error_output(err)
        status = "There is an issue in your code."
        details = simplified
        return status, details, "red"


# ----------------- OneCompiler payload/response helpers (pure) -----------------
def build_onecompiler_payload(content: str, identifier: str) -> Dict:
    """Build the canonical OneCompiler request payload for Racket execution.

    Contract:
    - Request shape must include `_id`, `title`, and `properties.files[0].content`.
    - Language is fixed to `racket` for this application.

    Traceability:
    - REQ-CORE-FUNC-001: OneCompiler check payload construction.
    - REQ-CORE-FUNC-003: stable payload schema across run paths.
    """

    ident = str(identifier or "").strip()
    return {
        "_id": ident,
        "type": "code",
        "title": ident,
        "visibility": "public",
        "properties": {
            "language": "racket",
            "files": [
                {
                    "name": "main.rkt",
                    "content": str(content or ""),
                }
            ],
            "stdin": None,
        },
        "user": {"_id": None},
    }


def build_onecompiler_standard_source(code: str) -> str:
    """Build source text for the non-trace OneCompiler execution path.

    Traceability:
    - REQ-CORE-FUNC-001: standard syntax/evaluation source shaping.
    """

    return f"#lang racket/base\n(require racket/list)\n{str(code or '')}"


def build_onecompiler_http_request(api_url: str, payload: Dict) -> Tuple[urllib.request.Request, bytes]:
    """Build OneCompiler HTTP request object + exact JSON bytes body.

    Traceability:
    - REQ-CORE-FUNC-002: resilient external request composition.
    - REQ-CORE-POL-002: explicit transport headers and method contract.
    """

    data_bytes = json.dumps(payload).encode("utf-8")
    headers = {
        "Content-Type": "application/json",
        # Present as a regular browser to avoid WAF bot heuristics (Cloudflare 1010).
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "*/*",
    }
    req = urllib.request.Request(
        str(api_url or ""),
        data=data_bytes,
        headers=headers,
        method="POST",
    )
    return req, data_bytes


def parse_onecompiler_response_data(
    data: Dict,
    *,
    parse_trace: bool = False,
    no_output_sentinel: str = "// OneCompiler: No output",
) -> Dict:
    """Normalize raw OneCompiler JSON data into app-level result shape.

    Traceability:
    - REQ-CORE-FUNC-003: consistent response envelope for UI/runtime.
    - REQ-CORE-FUNC-010: trace parsing path via `parse_trace=True`.
    """

    stderr = data.get("stderr")
    exception = data.get("exception")
    stdout = data.get("stdout")

    if stderr or exception:
        parts = []
        if isinstance(stderr, str) and stderr.strip():
            parts.append(stderr.strip())
        if exception:
            if isinstance(exception, str):
                parts.append(exception.strip())
            else:
                try:
                    import json as _json

                    parts.append(_json.dumps(exception))
                except Exception:
                    parts.append(str(exception))
        error_output = "\n".join(parts) if parts else "Unknown error"
        return {
            "isValid": False,
            "message": "OneCompiler Error",
            "simulatedEvaluation": error_output,
            "errorLineIndex": extract_error_line_index(error_output),
        }

    if isinstance(stdout, str):
        if parse_trace:
            parsed = parse_trace_stdout(stdout)
            return {
                "isValid": True,
                "message": "OneCompiler Trace OK.",
                "simulatedEvaluation": parsed.get("result"),
                "errorLineIndex": None,
                "trace": parsed,
                "raw_stdout": stdout,
            }

        trimmed = stdout.strip()
        return {
            "isValid": True,
            "message": "OneCompiler Check OK.",
            "simulatedEvaluation": trimmed or no_output_sentinel,
            "errorLineIndex": None,
        }

    return {
        "isValid": True,
        "message": "OneCompiler Check OK.",
        "simulatedEvaluation": no_output_sentinel,
        "errorLineIndex": None,
    }


def onecompiler_http_status_result(status: int, body_text: str | None) -> Dict:
    """Build standardized non-2xx HTTP failure payload for OneCompiler.

    Traceability:
    - REQ-CORE-FUNC-002: actionable HTTP failure feedback.
    """
    return {
        "isValid": False,
        "message": f"OneCompiler API request failed - {status}",
        "simulatedEvaluation": body_text,
        "errorLineIndex": None,
    }


def onecompiler_processing_error_result(exc: Exception) -> Dict:
    """Build standardized JSON/processing failure payload for OneCompiler.

    Traceability:
    - REQ-CORE-FUNC-002: robust malformed-response handling.
    """
    return {
        "isValid": False,
        "message": f"Processing Error: {exc}",
        "simulatedEvaluation": None,
        "errorLineIndex": None,
    }


def onecompiler_http_exception_result(code: int | None, reason: str | None, body_text: str | None) -> Dict:
    """Build standardized HTTP exception payload with Cloudflare-1010 handling.

    Traceability:
    - REQ-CORE-FUNC-002: robust external syntax-check feedback handling.
    - REQ-CORE-POL-002: normalized HTTP exception handling contract.
    """
    if code == 403 and "1010" in str(body_text or ""):
        return {
            "isValid": False,
            "message": "OneCompiler blocked the request (Cloudflare 1010). Try another network or VPN.",
            "simulatedEvaluation": body_text,
            "errorLineIndex": None,
        }
    return {
        "isValid": False,
        "message": f"HTTP Error: {code} {reason}",
        "simulatedEvaluation": body_text,
        "errorLineIndex": None,
    }


def onecompiler_url_error_result(reason: str) -> Dict:
    """Build standardized network error payload for failed requests.

    Traceability:
    - REQ-CORE-FUNC-002: consistent network-failure messaging.
    """
    return {
        "isValid": False,
        "message": f"Network Error: {reason}",
        "simulatedEvaluation": None,
        "errorLineIndex": None,
    }


def onecompiler_timeout_result(timeout_sec: float) -> Dict:
    """Build standardized timeout payload for request timeouts.

    Traceability:
    - REQ-CORE-FUNC-002: timeout-specific feedback contract.
    """
    return {
        "isValid": False,
        "message": f"Network Error: timed out after {timeout_sec}s",
        "simulatedEvaluation": None,
        "errorLineIndex": None,
    }


def onecompiler_web_fetch_error_result(err_text: str, *, using_proxy: bool) -> Dict:
    """Build standardized web-fetch errors with proxy/direct guidance.

    Traceability:
    - REQ-CORE-FUNC-002: actionable OneCompiler failure messaging in web mode.
    - REQ-CORE-POL-002: web transport fallback and guidance policy.
    """
    text = str(err_text or "")
    if "failed to fetch" in text.lower():
        if using_proxy:
            msg = (
                "Network Error: Failed to fetch. "
                "Web proxy endpoint is unreachable or blocked. Verify "
                "ONECOMPILER_WEB_PROXY_URL and proxy CORS settings."
            )
        else:
            msg = (
                "Network Error: Failed to fetch. Browser blocked direct OneCompiler calls in web mode. "
                "Set ONECOMPILER_WEB_PROXY_URL to a CORS-enabled proxy endpoint for web builds."
            )
        return {
            "isValid": False,
            "message": msg,
            "simulatedEvaluation": None,
            "errorLineIndex": None,
        }

    return onecompiler_url_error_result(text)


# ----------------- Trace instrumentation & parsing (pure) -----------------
_TOKEN_RE = re.compile(r"[^()\s]+")


def _replace_tokens(line: str, replacements: Dict[str, str]) -> str:
    """Replace s-expression tokens in a single line using the replacements map.

    Tokens are sequences without parentheses or whitespace; this matches the
    generated code shape from `generate_racket_code`.
    """

    return _TOKEN_RE.sub(lambda m: replacements.get(m.group(0), m.group(0)), line)


def generate_traced_racket_source(
    program_lines: List[List[Dict]],
    *,
    wrapper_prefix: str = "rl-",
    traced_builtins: Optional[List[str] | set[str]] = None,
) -> Dict:
    """Build a traced Racket source from builder lines.

    - Wraps listed built-ins with `wrapper_prefix` and traces them.
    - Traces user-defined functions (define with two variables).
    - Substitutes call sites for traced built-ins with their wrapper names.

    Returns:
      {
        "source": <full racket source with headers>,
        "wrappers": set[str],
        "user_functions": set[str],
      }
    """

    traced_set: set[str] = set(traced_builtins or [])

    used_builtins: set[str] = set()
    func_define_by_line: list[Optional[str]] = []

    # Collect built-ins used and user-defined function names per line.
    for line in program_lines:
        labels = [str(p.get("label") or "") for p in line]
        used_builtins.update(lbl for lbl in labels if lbl in traced_set)

        fn_name: Optional[str] = None
        if (
            len(line) >= 3
            and str(line[0].get("label") or "") == "define"
            and str(line[1].get("category") or "") == "variable"
            and str(line[2].get("category") or "") == "variable"
            and not bool(line[2].get("isTerminal"))
        ):
            fn_name = str(line[1].get("label") or "").strip()
        func_define_by_line.append(fn_name)

    base_code = generate_racket_code(program_lines)
    lines = base_code.splitlines()

    replacements = {name: f"{wrapper_prefix}{name}" for name in used_builtins}
    instrumented_lines = [_replace_tokens(line, replacements) for line in lines]

    header_lines = [
        "#lang racket/base",
        "(require racket/list)",
        "(require racket/trace)",
    ]

    wrappers_sorted = sorted(used_builtins)
    wrapper_defs = [
        f"(define ({wrapper_prefix}{name} . args) (apply {name} args))" for name in wrappers_sorted
    ]
    trace_wrappers = [f"(trace {wrapper_prefix}{name})" for name in wrappers_sorted]
    untrace_wrappers = [f"(untrace {wrapper_prefix}{name})" for name in wrappers_sorted]

    user_functions: set[str] = {fn for fn in func_define_by_line if fn}

    final_lines: list[str] = []
    final_lines.extend(header_lines)
    final_lines.extend(wrapper_defs)
    final_lines.extend(trace_wrappers)

    for line_text, fn_name in zip(instrumented_lines, func_define_by_line):
        final_lines.append(line_text)
        if fn_name:
            final_lines.append(f"(trace {fn_name})")

    final_lines.extend(untrace_wrappers)
    for fn in sorted(user_functions):
        final_lines.append(f"(untrace {fn})")

    return {
        "source": "\n".join(final_lines),
        "wrappers": set(wrappers_sorted),
        "user_functions": user_functions,
    }


def parse_trace_stdout(stdout_text: str) -> Dict:
    """Parse OneCompiler/Racket trace stdout into structured events while preserving order.

    Returns:
      {
        "trace_events": [...],  # ordered events (call/return/output)
        "functions": {fn: {"calls": [{"args": [...], "result": str | None}]}}
        "result": <joined non-trace lines in order>,
        "raw_stdout": <original stdout string>,
      }
    """

    raw_stdout = "" if stdout_text is None else str(stdout_text)
    events: list[dict] = []
    functions: dict[str, dict] = {}
    result_lines: list[str] = []

    call_stack: list[str] = []

    call_re = re.compile(r"^>\s*\(([^()\s]+)\s*(.*?)\)\s*$")

    for line in raw_stdout.splitlines():
        stripped = line.strip()
        if stripped.startswith(">"):
            m = call_re.match(stripped)
            fn = m.group(1) if m else None
            args_str = m.group(2) if m else ""
            args = [a for a in args_str.split() if a] if args_str else []
            if fn:
                functions.setdefault(fn, {"calls": []})
                functions[fn]["calls"].append({"args": args, "result": None})
                call_stack.append(fn)
            events.append({"fn": fn, "args": args, "direction": "call", "raw": stripped})
            continue

        if stripped.startswith("<"):
            result_val = stripped[1:].strip()
            fn_for_return = call_stack.pop() if call_stack else None
            if fn_for_return:
                funcs_calls = functions.setdefault(fn_for_return, {"calls": []})["calls"]
                for idx in range(len(funcs_calls) - 1, -1, -1):
                    if funcs_calls[idx].get("result") is None:
                        funcs_calls[idx]["result"] = result_val
                        break
            events.append({"fn": fn_for_return, "result": result_val, "direction": "return", "raw": stripped})
            continue

        # Non-trace output line.
        result_lines.append(stripped)
        events.append({"direction": "output", "text": stripped})

    return {
        "trace_events": events,
        "functions": functions,
        "result": "\n".join(result_lines),
        "raw_stdout": raw_stdout,
    }
