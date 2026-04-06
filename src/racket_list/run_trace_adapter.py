from __future__ import annotations

import re
from typing import Any, Dict, List

"""Trace-to-legacy step adapter.

Purpose:
- Translate trace bundles into the legacy animation step schema expected by the
    visual engine while normalizing symbols, operators, and fragmented list tokens.

Linked usage:
- Called from `src/main.py` after trace execution and from run-mode tests.
- Output consumed by `racket_list.visual_engine.run_visual_simulation`.

Traceability:
- REQ-CORE-FUNC-007: fragmented list-token normalization.
- REQ-UI-FUNC-026: display output shaping for animation rendering.
"""


def bundles_to_legacy_steps(bundles: List[Dict[str, Any]], *, wrapper_prefix: str = "rl-") -> List[Dict[str, Any]]:
    """Map trace bundles to the legacy animation step schema and sanitize labels/values.

    The legacy renderer expects dictionaries with keys such as:
    - type, values, out_values
    - start/end (range), n (take), op/base (fold/sort), predicate/func_name
    - element (cons), out_value (first/empty?)
    - value (display)
    """

    out: List[Dict[str, Any]] = []
    for bundle in bundles or []:
        op = str(bundle.get("op") or "").strip()
        if not op:
            continue
        if wrapper_prefix and op.startswith(wrapper_prefix):
            op = op[len(wrapper_prefix) :]

        args = list(bundle.get("args") or [])
        result = bundle.get("result")

        if op == "range":
            nums = [_to_int(a) for a in args[:2]]
            while len(nums) < 2:
                nums.append(None)
            values = _as_list(result)
            if nums[0] is None and values:
                nums[0] = _to_int(values[0])
            if nums[1] is None and values:
                last_val = _to_int(values[-1])
                if last_val is not None:
                    nums[1] = last_val + 1
            out.append({
                "type": "range",
                "start": nums[0] if nums[0] is not None else 0,
                "end": nums[1] if nums[1] is not None else 0,
                "values": values,
            })
            continue

        if op == "map":
            func_name = _resolve_callable_name(
                args[0] if args else "",
                bundle,
                wrapper_prefix,
                fallback="func",
            )
            values = _as_list(_arg_list_source(args[1:]))
            out_values = _as_list(result)
            step: Dict[str, Any] = {
                "type": "map",
                "func_name": func_name or "func",
                "values": values,
                "out_values": out_values,
            }
            step["func_body"] = _derive_map_func_body_hint(
                func_name=func_name,
                values=values,
                out_values=out_values,
                bundle=bundle,
                wrapper_prefix=wrapper_prefix,
            )
            out.append(step)
            continue

        if op == "filter":
            pred = _resolve_callable_name(
                args[0] if args else "",
                bundle,
                wrapper_prefix,
                fallback="even?",
            )
            values = _as_list(_arg_list_source(args[1:]))
            out_values = _as_list(result)
            step = {
                "type": "filter",
                "predicate": pred or "even?",
                "values": values,
            }
            if out_values:
                step["out_values"] = out_values
            out.append(step)
            continue

        if op in {"foldr", "foldl"}:
            op_name = _resolve_callable_name(
                args[0] if args else "+",
                bundle,
                wrapper_prefix,
                fallback="+",
            ) or "+"
            base = _to_number(args[1]) if len(args) > 1 else 0
            values = _as_list(_arg_list_source(args[2:]))
            out.append(
                {
                    "type": op,
                    "op": op_name,
                    "base": base,
                    "values": values,
                }
            )
            continue

        if op == "sort":
            values = _as_list(_arg_list_source(args[:-1] if len(args) >= 2 else args))
            out_values = _as_list(result)
            op_name = _resolve_callable_name(
                args[-1] if args else "<",
                bundle,
                wrapper_prefix,
                fallback="<",
            ) or "<"
            out.append(
                {
                    "type": "sort",
                    "op": op_name,
                    "values": values,
                    "out_values": out_values,
                }
            )
            continue

        if op == "take":
            values = _as_list(_arg_list_source(args[:-1] if len(args) >= 2 else args))
            n = _to_int(args[-1]) if args else None
            if n is None:
                out_vals = _as_list(result)
                n = len(out_vals)
            out.append(
                {
                    "type": "take",
                    "n": int(n),
                    "values": values,
                    "out_values": _as_list(result),
                }
            )
            continue

        if op == "cons":
            elem = _parse_value(args[0]) if args else 0
            values = _as_list(_arg_list_source(args[1:]))
            out.append(
                {
                    "type": "cons",
                    "element": elem,
                    "values": values,
                    "out_values": _as_list(result),
                }
            )
            continue

        if op == "first":
            values = _as_list(_arg_list_source(args))
            out_value = _to_number(result)
            if isinstance(out_value, str):
                out_value = _to_number(values[0]) if values else out_value
            out.append(
                {
                    "type": "first",
                    "values": values,
                    "out_value": out_value,
                }
            )
            continue

        if op == "rest":
            values = _as_list(_arg_list_source(args))
            out.append(
                {
                    "type": "rest",
                    "values": values,
                    "out_values": _as_list(result),
                }
            )
            continue

        if op == "empty?":
            values = _as_list(_arg_list_source(args))
            if _contains_only_procedure_objects(values):
                # Keep UI output stable when trace prints opaque procedure objects.
                # Use the callable name for clarity instead of a generic placeholder.
                callable_name = _resolve_callable_name(args[0] if args else "fn", bundle, wrapper_prefix, fallback="fn")
                values = [f"fn()->{callable_name or 'fn'}"] if _to_bool(result) is False else []
            out.append(
                {
                    "type": "empty?",
                    "values": values,
                    "out_value": bool(_to_bool(result)),
                }
            )
            continue

        if op == "display":
            if args:
                raw = _joined_args(args)
            else:
                raw = ""
            parsed_list = _parse_racket_list_text(raw)
            if parsed_list is not None:
                text = "(" + " ".join(str(x) for x in parsed_list) + ")"
            else:
                val = _parse_value(raw)
                if isinstance(val, list):
                    text = "(" + " ".join(str(x) for x in val) + ")"
                elif isinstance(val, bool):
                    text = "#t" if val else "#f"
                else:
                    text = str(val)
            out.append({"type": "display", "value": text})
            continue

    return out


def _derive_map_func_body_hint(
    *,
    func_name: str,
    values: List[Any],
    out_values: List[Any],
    bundle: Dict[str, Any],
    wrapper_prefix: str,
) -> str:
    """Build a learner-facing map transformation hint from trace/value evidence.

    The hint must avoid name-based hardcoding so custom user functions render
    consistently with their observed behavior.
    """

    inferred = _infer_map_symbolic_rule(values, out_values, bundle, wrapper_prefix)
    if inferred:
        return inferred

    if out_values and all(isinstance(v, bool) for v in out_values):
        safe_name = str(func_name or "").strip()
        if safe_name and safe_name not in {"func", "f"}:
            return f"x -> {safe_name}(x)"

    return "x -> f(x)"


def _infer_map_symbolic_rule(
    values: List[Any],
    out_values: List[Any],
    bundle: Dict[str, Any],
    wrapper_prefix: str,
) -> str:
    """Infer simple unary transform rules from input/output pairs and trace cues."""

    pairs = _numeric_pairs(values, out_values)
    if len(pairs) < 2:
        return ""

    if all(_is_close(out_v, in_v + 1.0) for in_v, out_v in pairs):
        return "x -> x + 1"
    if all(_is_close(out_v, in_v - 1.0) for in_v, out_v in pairs):
        return "x -> x - 1"
    if all(_is_close(out_v, in_v + in_v) for in_v, out_v in pairs):
        return "x -> x + x"
    if all(_is_close(out_v, in_v * in_v) for in_v, out_v in pairs):
        return "x -> x * x"
    if all(_is_close(out_v, -in_v) for in_v, out_v in pairs):
        return "x -> -x"

    op = _infer_operator_from_sub_steps(bundle, wrapper_prefix)
    if op == "/" and all(_is_close(out_v, 1.0) and not _is_close(in_v, 0.0) for in_v, out_v in pairs):
        return "x -> x / x"
    if op == "-" and all(_is_close(out_v, 0.0) for _, out_v in pairs):
        return "x -> x - x"

    return ""


def _infer_operator_from_sub_steps(bundle: Dict[str, Any], wrapper_prefix: str) -> str:
    """Find a likely operator token from nested call sub-steps when available."""

    for step in list(bundle.get("sub_steps") or []):
        if str(step.get("kind") or "") != "call":
            continue
        fn = _normalize_symbol(step.get("fn") or step.get("raw_fn") or "", wrapper_prefix)
        if fn in {"+", "-", "*", "/", "mod", "="}:
            return fn
    return ""


def _numeric_pairs(values: List[Any], out_values: List[Any]) -> List[tuple[float, float]]:
    """Return numeric input/output pairs only; ignore non-numeric map elements."""

    pairs: List[tuple[float, float]] = []
    for in_raw, out_raw in zip(values or [], out_values or []):
        in_num = _to_float_if_numeric(in_raw)
        out_num = _to_float_if_numeric(out_raw)
        if in_num is None or out_num is None:
            continue
        pairs.append((in_num, out_num))
    return pairs


def _to_float_if_numeric(val: Any) -> float | None:
    """Best-effort numeric parse that returns None for non-numeric values."""

    if isinstance(val, bool):
        return None
    if isinstance(val, (int, float)):
        return float(val)

    text = str(val or "").strip()
    if not text:
        return None
    if text in {"#t", "#f"}:
        return None

    try:
        return float(text)
    except Exception:
        return None


def _is_close(left: float, right: float) -> bool:
    """Small tolerance compare for numeric inference stability."""

    return abs(left - right) <= 1e-9


def _normalize_symbol(value: Any, wrapper_prefix: str) -> str:
    """Normalize trace symbol text by removing wrappers and non-UI path payloads."""

    text = str(value or "").strip()
    # Use a greedy capture so operator procedures like '>' or '>=' are extracted
    # correctly from strings such as '#<procedure:>>' and '#<procedure:>=>'.
    proc_match = re.match(r"^#<procedure:(.+)>$", text)
    if proc_match:
        text = proc_match.group(1).strip()

    if wrapper_prefix and text.startswith(wrapper_prefix):
        text = text[len(wrapper_prefix) :]

    # Path-like procedure object payloads (e.g. /box/main.rkt:7:7) are not
    # useful labels for the animation UI.
    if "/" in text or ".rkt" in text:
        return ""

    return text


def _resolve_callable_name(
    raw_value: Any,
    bundle: Dict[str, Any],
    wrapper_prefix: str,
    *,
    fallback: str,
) -> str:
    """Resolve a callable label from raw trace value or nested sub-step inference."""

    normalized = _normalize_symbol(raw_value, wrapper_prefix)
    if normalized:
        return normalized

    # Try inferring from nested trace calls of map/filter/fold/sort bundle.
    inferred = _infer_callable_from_sub_steps(bundle, wrapper_prefix)
    if inferred:
        return inferred

    return fallback


def _infer_callable_from_sub_steps(bundle: Dict[str, Any], wrapper_prefix: str) -> str:
    """Infer non-wrapper callable names from nested trace call sub-steps."""

    sub_steps = list(bundle.get("sub_steps") or [])
    skip_names = {
        "range",
        "map",
        "filter",
        "sort",
        "take",
        "cons",
        "first",
        "rest",
        "empty?",
        "foldl",
        "foldr",
        "display",
        "list",
    }

    for step in sub_steps:
        if str(step.get("kind") or "") != "call":
            continue

        fn = _normalize_symbol(step.get("fn") or step.get("raw_fn") or "", wrapper_prefix)
        if not fn:
            continue
        if fn in skip_names:
            continue

        return fn

    return ""


def _joined_args(args: List[Any]) -> str:
    """Join argument fragments into one display string."""

    parts = []
    for a in args or []:
        parts.append(str(a))
    return " ".join(parts)


def _arg_list_source(args: List[Any]) -> List[Any]:
    """Resolve list-source arguments from tokens, joined text, or nested list values."""

    parts = list(args or [])
    if not parts:
        return []

    if len(parts) == 1:
        only = parts[0]
        if isinstance(only, list):
            return only
        parsed_single = _parse_racket_list_text(str(only))
        if parsed_single is not None:
            return parsed_single

    joined = " ".join(str(p).strip() for p in parts).strip()
    parsed_joined = _parse_racket_list_text(joined)
    if parsed_joined is not None:
        return parsed_joined

    return parts


def _parse_value(val: Any):
    """Parse scalar/list-like trace tokens into Python primitive values."""

    if isinstance(val, list):
        return [_parse_value(v) for v in val]
    if isinstance(val, (int, float, bool)):
        return val
    text = str(val)
    if text == "#t":
        return True
    if text == "#f":
        return False
    try:
        if "." in text:
            return float(text)
        return int(text)
    except Exception:
        return text


def _as_list(val: Any) -> List[Any]:
    """Coerce traced values into a normalized list for legacy renderer steps."""

    if isinstance(val, list):
        if len(val) == 1 and isinstance(val[0], str):
            parsed_single = _parse_racket_list_text(val[0])
            if parsed_single is not None:
                return parsed_single

        if val and all(isinstance(v, str) for v in val):
            joined = " ".join(str(v).strip() for v in val).strip()
            parsed_joined = _parse_racket_list_text(joined)
            if parsed_joined is not None:
                return parsed_joined

        return [_parse_value(v) for v in val]
    if val is None:
        return []
    text = str(val)
    if text.startswith("'(") and text.endswith(")"):
        inner = text[2:-1].strip()
        return [_parse_value(tok) for tok in inner.split()] if inner else []
    if text.startswith("(") and text.endswith(")"):
        inner = text[1:-1].strip()
        return [_parse_value(tok) for tok in inner.split()] if inner else []
    return [_parse_value(val)]


def _parse_racket_list_text(text: str) -> List[Any] | None:
    """Parse quoted or unquoted Racket list text into Python list values."""

    raw = str(text or "").strip()
    if not raw:
        return None

    if raw.startswith("'(") and raw.endswith(")"):
        inner = raw[2:-1].strip()
        return [_parse_value(tok) for tok in inner.split()] if inner else []

    if raw.startswith("(") and raw.endswith(")"):
        inner = raw[1:-1].strip()
        return [_parse_value(tok) for tok in inner.split()] if inner else []

    return None


def _to_number(val: Any):
    """Best-effort numeric coercion used by legacy animation payload shaping."""

    try:
        if val is None:
            return 0
        if isinstance(val, bool):
            return int(val)
        if isinstance(val, (int, float)):
            return val
        text = str(val)
        if text == "#t":
            return 1
        if text == "#f":
            return 0
        if "." in text:
            return float(text)
        return int(text)
    except Exception:
        return 0


def _to_int(val: Any):
    """Convert values to int when possible; return None on conversion failure."""

    try:
        return int(_to_number(val))
    except Exception:
        return None


def _to_bool(val: Any) -> bool:
    """Convert common trace scalar encodings into boolean values."""

    if isinstance(val, bool):
        return val
    text = str(val).strip().lower()
    return text not in {"", "0", "#f", "false", "none", "null"}


def _contains_only_procedure_objects(values: List[Any]) -> bool:
    """Return True when all list items are opaque Racket procedure-object text."""

    if not values:
        return False
    for v in values:
        if not _is_procedure_object_text(str(v or "")):
            return False
    return True


def _is_procedure_object_text(text: str) -> bool:
    """Identify textual Racket procedure-object forms like #<procedure:...>."""

    t = str(text or "")
    return t.startswith("#<procedure:") and t.endswith(">")
