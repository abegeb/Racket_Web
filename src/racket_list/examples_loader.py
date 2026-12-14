from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re
import os
from typing import Iterable

from racket_list.custom_inputs import (
    is_valid_custom_number_text,
    is_valid_custom_string_text,
    is_valid_custom_variable_name,
    unquote_racket_string,
)
from racket_list.pills import PILLS
from racket_list.rules import set_beginner_mode, validate_program


@dataclass(frozen=True)
class ExampleEntry:
    key: str
    group_name: str
    name: str
    source_file: str
    code_lines: list[str]
    expression_lines: list[list[dict]]
    resolved_version: str | None = None


@dataclass(frozen=True)
class ExampleGroup:
    name: str
    source_file: str
    version: str | None
    examples: list[ExampleEntry]


class ExampleParseError(ValueError):
    """Raised when an example file cannot be parsed into builder-compatible lines."""


_HEAD_PILL_IDS: dict[str, str] = {
    "define": "kw-define",
    "list": "kw-list",
    "display": "kw-display",
    "range": "func-range",
    "take": "func-take",
    "sort": "func-sort",
    "cons": "func-cons",
    "rest": "func-rest",
    "first": "func-first",
    "filter": "func-filter",
    "map": "func-map",
    "foldl": "func-fold",
    "foldr": "func-fold",
    "+": "op-plus",
    "-": "op-plus",
    "*": "op-plus",
    "/": "op-plus",
    "mod": "op-plus",
    "=": "op-eq",
    "<": "op-eq",
    ">": "op-eq",
    "<=": "op-eq",
    ">=": "op-eq",
    "and": "logic-bool",
    "or": "logic-bool",
    "not": "logic-bool",
    "even?": "cond-even",
    "odd?": "cond-even",
    "empty?": "cond-empty",
}


_PILL_BY_ID: dict[str, dict] = {str(p.get("id") or ""): p for p in PILLS}


def default_examples_dir() -> Path:
    env_dir = str(os.environ.get("RACKETLIST_EXAMPLES_DIR") or "").strip()
    if env_dir:
        return Path(env_dir)
    return Path(__file__).resolve().parents[1] / "examples"


def load_examples_catalog(examples_dir: str | Path | None = None) -> list[ExampleGroup]:
    base = Path(examples_dir) if examples_dir is not None else default_examples_dir()
    if not base.exists():
        return []

    groups: list[ExampleGroup] = []
    for file_path in sorted(base.glob("*.xml")):
        groups.append(_parse_example_file(file_path))
    return groups


def iter_example_entries(groups: Iterable[ExampleGroup]) -> Iterable[ExampleEntry]:
    for group in groups:
        for entry in group.examples:
            yield entry


def find_example_entry(
    groups: Iterable[ExampleGroup],
    *,
    key: str | None = None,
    group_name: str | None = None,
    example_name: str | None = None,
) -> ExampleEntry | None:
    for entry in iter_example_entries(groups):
        if key is not None and entry.key == key:
            return entry
        if group_name is not None and example_name is not None:
            if entry.group_name == group_name and entry.name == example_name:
                return entry
    return None


def validate_examples_catalog(examples_dir: str | Path | None = None) -> list[str]:
    errors: list[str] = []
    try:
        groups = load_examples_catalog(examples_dir)
    except Exception as ex:
        return [str(ex)]

    seen_group_names: set[str] = set()
    seen_example_keys: set[str] = set()

    for group in groups:
        if group.name in seen_group_names:
            errors.append(f"Duplicate group name: {group.name}")
        seen_group_names.add(group.name)
        if not group.examples:
            errors.append(f"No examples found in file: {group.source_file}")

        for entry in group.examples:
            if entry.key in seen_example_keys:
                errors.append(f"Duplicate example key: {entry.key}")
            seen_example_keys.add(entry.key)
            set_beginner_mode(False)
            validation = validate_program(entry.expression_lines)
            if not validation.ok:
                errors.append(
                    f"Invalid example {entry.key} ({entry.source_file}): {validation.message}"
                )

    return errors


def _parse_example_file(file_path: Path) -> ExampleGroup:
    text = file_path.read_text(encoding="utf-8")
    text_wo_xml_decl = re.sub(r"^\s*<\?xml[^>]*\?>\s*", "", text, count=1, flags=re.IGNORECASE)

    doc_open_tags = re.findall(r"<doc\b[^>]*>", text_wo_xml_decl, flags=re.IGNORECASE)
    doc_close_tags = re.findall(r"</doc\s*>", text_wo_xml_decl, flags=re.IGNORECASE)

    doc_self_tags = [tag for tag in doc_open_tags if tag.rstrip().endswith("/>")]
    doc_pair_open_tags = [tag for tag in doc_open_tags if not tag.rstrip().endswith("/>")]

    if len(doc_pair_open_tags) == 1 and len(doc_self_tags) == 0 and len(doc_close_tags) == 0:
        raise ExampleParseError(
            f"{file_path.name}: non-self-closing <doc ...> must have a closing </doc> at end of file."
        )

    has_single_self_doc = len(doc_self_tags) == 1 and len(doc_pair_open_tags) == 0 and len(doc_close_tags) == 0
    has_single_pair_doc = len(doc_pair_open_tags) == 1 and len(doc_self_tags) == 0 and len(doc_close_tags) == 1

    if not (has_single_self_doc or has_single_pair_doc):
        raise ExampleParseError(
            f"{file_path.name}: exactly one doc declaration is required (single self-closing or single paired)."
        )

    if has_single_pair_doc:
        match = re.fullmatch(r"\s*<doc\b([^>]*)>(.*?)</doc\s*>\s*", text_wo_xml_decl, flags=re.IGNORECASE | re.DOTALL)
        if match is None:
            raise ExampleParseError(
                f"{file_path.name}: paired <doc> must wrap the file and end with </doc>; all examples must be inside this block."
            )
        doc_attr_text = match.group(1)
        body = match.group(2)
    else:
        match = re.search(r"<doc\b([^>]*)/\s*>", text_wo_xml_decl, flags=re.IGNORECASE | re.DOTALL)
        if match is None:
            raise ExampleParseError(f"{file_path.name}: could not parse self-closing doc declaration.")
        doc_attr_text = match.group(1)
        body = text_wo_xml_decl[: match.start()] + text_wo_xml_decl[match.end() :]

    example_open_tags = re.findall(r"<example\b[^>]*>", body, flags=re.IGNORECASE)
    example_close_tags = re.findall(r"</example\s*>", body, flags=re.IGNORECASE)
    example_self_tags = [tag for tag in example_open_tags if tag.rstrip().endswith("/>")]
    if example_self_tags:
        raise ExampleParseError(f"{file_path.name}: <example> tags must use explicit opening and closing tags.")
    if len(example_open_tags) != len(example_close_tags):
        raise ExampleParseError(f"{file_path.name}: each <example> opening tag must have a matching </example> closing tag.")

    doc_attrs = _parse_attrs(doc_attr_text)
    group_name = str(doc_attrs.get("name") or "").strip()
    if not group_name:
        raise ExampleParseError(f"{file_path.name}: doc name attribute is required.")

    doc_version = _resolve_version(doc_attrs)

    examples: list[ExampleEntry] = []
    seen_names: set[str] = set()

    for m in re.finditer(r"<example\b([^>]*)>(.*?)</example\s*>", body, flags=re.IGNORECASE | re.DOTALL):
        example_attrs = _parse_attrs(m.group(1))
        example_name = str(example_attrs.get("name") or "").strip()
        if not example_name:
            raise ExampleParseError(f"{file_path.name}: example name attribute is required.")
        if example_name in seen_names:
            raise ExampleParseError(f"{file_path.name}: duplicate example name '{example_name}'.")
        seen_names.add(example_name)

        example_version = _resolve_version(example_attrs)
        resolved_version = example_version or doc_version

        raw_lines = [ln.strip() for ln in m.group(2).splitlines() if ln.strip()]
        if not raw_lines:
            raise ExampleParseError(f"{file_path.name}: example '{example_name}' must include at least one code line.")

        expression_lines: list[list[dict]] = []
        for line_idx, line in enumerate(raw_lines):
            try:
                expression_lines.append(parse_code_line_to_expression_line(line))
            except Exception as ex:
                raise ExampleParseError(
                    f"{file_path.name}: example '{example_name}' line {line_idx + 1} failed: {ex}"
                ) from ex

        key = f"{group_name}/{example_name}"
        examples.append(
            ExampleEntry(
                key=key,
                group_name=group_name,
                name=example_name,
                source_file=file_path.name,
                code_lines=raw_lines,
                expression_lines=expression_lines,
                resolved_version=resolved_version,
            )
        )

    if not examples:
        raise ExampleParseError(f"{file_path.name}: at least one <example> block is required.")

    return ExampleGroup(
        name=group_name,
        source_file=file_path.name,
        version=doc_version,
        examples=examples,
    )


def parse_code_line_to_expression_line(line: str) -> list[dict]:
    clean = _strip_comments(str(line or "").strip())
    if not clean:
        raise ExampleParseError("Code line is empty.")

    tokens = _tokenize(clean)
    expr, idx = _parse_expr(tokens, 0)
    if idx != len(tokens):
        raise ExampleParseError("Unexpected trailing tokens.")
    return _flatten_expr_to_pills(expr)


def _strip_comments(line: str) -> str:
    in_string = False
    escaped = False
    out: list[str] = []
    for ch in line:
        if escaped:
            out.append(ch)
            escaped = False
            continue
        if ch == "\\":
            out.append(ch)
            escaped = True
            continue
        if ch == '"':
            out.append(ch)
            in_string = not in_string
            continue
        if ch == ";" and not in_string:
            break
        out.append(ch)
    return "".join(out).strip()


def _tokenize(source: str) -> list[str]:
    tokens: list[str] = []
    i = 0
    n = len(source)

    while i < n:
        ch = source[i]
        if ch.isspace():
            i += 1
            continue
        if source[i : i + 3] == "'()":
            tokens.append("'()")
            i += 3
            continue
        if ch == "(":
            tokens.append("(")
            i += 1
            continue
        if ch == ")":
            tokens.append(")")
            i += 1
            continue
        if ch == '"':
            j = i + 1
            escaped = False
            while j < n:
                cj = source[j]
                if escaped:
                    escaped = False
                    j += 1
                    continue
                if cj == "\\":
                    escaped = True
                    j += 1
                    continue
                if cj == '"':
                    break
                j += 1
            if j >= n or source[j] != '"':
                raise ExampleParseError("Unterminated string literal.")
            tokens.append(source[i : j + 1])
            i = j + 1
            continue

        j = i
        while j < n and (not source[j].isspace()) and source[j] not in "()":
            j += 1
        tokens.append(source[i:j])
        i = j

    return tokens


def _parse_expr(tokens: list[str], idx: int) -> tuple[object, int]:
    if idx >= len(tokens):
        raise ExampleParseError("Unexpected end of input.")

    tok = tokens[idx]
    if tok == "(":
        arr: list[object] = []
        idx += 1
        while idx < len(tokens) and tokens[idx] != ")":
            child, idx = _parse_expr(tokens, idx)
            arr.append(child)
        if idx >= len(tokens) or tokens[idx] != ")":
            raise ExampleParseError("Missing closing parenthesis.")
        return arr, idx + 1
    if tok == ")":
        raise ExampleParseError("Unexpected closing parenthesis.")
    return tok, idx + 1


def _flatten_expr_to_pills(node: object) -> list[dict]:
    if isinstance(node, str):
        return [_atom_to_pill(node)]
    if not isinstance(node, list):
        raise ExampleParseError("Unsupported expression node.")
    if not node:
        raise ExampleParseError("Empty list expression is unsupported.")

    head = node[0]
    if not isinstance(head, str):
        raise ExampleParseError("Expression head must be a symbol.")

    if head == "define":
        return _flatten_define(node)

    pills = [_atom_to_pill(head, as_head=True)]
    for arg in node[1:]:
        pills.extend(_flatten_expr_to_pills(arg))
    return pills


def _flatten_define(node: list[object]) -> list[dict]:
    if len(node) < 3:
        raise ExampleParseError("define requires at least two arguments.")

    pills = [_atom_to_pill("define", as_head=True)]
    signature = node[1]

    if isinstance(signature, list):
        if len(signature) != 2 or not isinstance(signature[0], str) or not isinstance(signature[1], str):
            raise ExampleParseError("Function define signature must be (name param).")
        pills.append(_atom_to_pill(signature[0]))
        pills.append(_atom_to_pill(signature[1]))
        for body_part in node[2:]:
            pills.extend(_flatten_expr_to_pills(body_part))
        return pills

    if not isinstance(signature, str):
        raise ExampleParseError("define name must be a symbol.")

    pills.append(_atom_to_pill(signature))
    for value_part in node[2:]:
        pills.extend(_flatten_expr_to_pills(value_part))
    return pills


def _atom_to_pill(atom: str, *, as_head: bool = False) -> dict:
    token = str(atom or "").strip()
    if not token:
        raise ExampleParseError("Empty token is not allowed.")

    head_id = _HEAD_PILL_IDS.get(token) if as_head else None
    if head_id:
        return _pill_from_template(head_id, label=token)
    if as_head:
        raise ExampleParseError(f"Unsupported expression head: {token}")

    # Shared token mapping regardless of expression position.
    if token in _HEAD_PILL_IDS:
        return _pill_from_template(_HEAD_PILL_IDS[token], label=token)

    if token in {"#t", "#f"}:
        return _pill_from_template("bool-true" if token == "#t" else "bool-false", label=token)

    if token == "'()":
        return _pill_from_template("list-empty", label=token)

    if _looks_like_number(token):
        if not is_valid_custom_number_text(token):
            raise ExampleParseError(f"Unsupported number literal: {token}")
        if token == "0":
            return _pill_from_template("num-0", label=token)
        if token == "1":
            return _pill_from_template("num-1", label=token)
        return _pill_from_template("num-custom", label=token)

    if token.startswith('"') and token.endswith('"'):
        inner = unquote_racket_string(token)
        if not is_valid_custom_string_text(inner):
            raise ExampleParseError(f"Unsupported string literal (max 5 chars): {token}")
        if token == '"hello"':
            return _pill_from_template("str-hello", label=token)
        return _pill_from_template("str-custom", label=token)

    if not is_valid_custom_variable_name(token):
        raise ExampleParseError(f"Unsupported token for pill vocabulary: {token}")

    if token == "item":
        return _pill_from_template("var-item", label=token)
    if token == "x":
        return _pill_from_template("var-x", label=token)
    return _pill_from_template("var-custom", label=token)


def _pill_from_template(pill_id: str, *, label: str) -> dict:
    template = _PILL_BY_ID.get(pill_id)
    if template is None:
        raise ExampleParseError(f"Unknown pill id mapping: {pill_id}")
    return {
        "id": str(template.get("id") or ""),
        "label": str(label),
        "category": str(template.get("category") or ""),
    }


def _looks_like_number(token: str) -> bool:
    return bool(re.fullmatch(r"-?\d+(?:\.\d+)?", token))


def _parse_attrs(raw_attrs: str) -> dict[str, str]:
    attrs: dict[str, str] = {}
    for key, value_dq, value_sq in re.findall(
        r"([A-Za-z_:][A-Za-z0-9_.:-]*)\s*=\s*(?:\"([^\"]*)\"|'([^']*)')",
        raw_attrs or "",
    ):
        attrs[str(key).strip().lower()] = value_dq if value_dq != "" else value_sq
    return attrs


def _resolve_version(attrs: dict[str, str]) -> str | None:
    value = str(attrs.get("v") or attrs.get("version") or "").strip()
    return value or None
