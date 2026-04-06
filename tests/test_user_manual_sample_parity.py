from __future__ import annotations

import re
from pathlib import Path

from racket_list.rules import validate_program


_MANUAL_PATH = Path(__file__).resolve().parents[1] / "userdocs" / "business" / "BA_UserManual.md"
_EXPECTED_RACKET_BLOCK_COUNT = 22

_KEYWORD_LABELS = {"define", "list", "display"}
_FUNCTION_LABELS = {"first", "rest", "empty?", "map", "filter", "foldl", "foldr", "sort", "take", "cons", "range"}
_CONDITION_LABELS = {"even?", "odd?", "number?", "integer?", "positive?", "negative?", "string?"}
_OPERATOR_LABELS = {"+", "-", "*", "/", "<", ">", "<=", ">=", "="}


def _b(text: str) -> str:
    lines = [ln.rstrip() for ln in text.splitlines()]
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return "\n".join(lines)


_BLOCK_CASES: dict[str, dict] = {
    _b("""
(list 1 2 3)
"""): {"mode": "validate"},
    _b("""
(range 0 6)
(range 0 10 2)
"""): {"mode": "validate"},
    _b("""
'()
"""): {"mode": "validate"},
    _b("""
(define xs (list 3 1 2))
(sort xs <)
"""): {"mode": "validate"},
    _b("""
(first (list 9 8 7))
(rest (list 9 8 7))
(empty? '())
"""): {"mode": "structure"},
    _b("""
(cons 1 (list 2 3))
(cons 1 (range 0 8 2))
(take (range 0 10) 4)
"""): {"mode": "validate"},
    _b("""
(sort (list 3 1 2) <)
(sort (list 3 1 2) >)
"""): {"mode": "validate"},
    _b("""
(map positive? (range -2 4))
(filter number? (list 0 1 2 3 4))
"""): {"mode": "validate"},
    _b("""
(foldl + 0 (list 1 2 3))
(foldr + 0 (list 1 2 3))
"""): {"mode": "validate"},
    _b("""
(display (list 1 2 3))
(display (filter positive? (range -2 7)))
"""): {"mode": "structure"},
    _b("""
(foldr + 0 (map integer? (range 0 6)))
"""): {"mode": "validate"},
    _b("""
(foldl + 0 (filter positive? (list -2 -1 0 1 2 3)))
"""): {"mode": "validate"},
    _b("""
(take (sort (list 9 3 7 1) <) 2)
(take (sort (range 0 10) >) 3)
"""): {"mode": "structure"},
    _b("""
(empty? (list))
(empty? (range 0 0))
"""): {"mode": "structure"},
    _b("""
(define xs (range 0 8 2))
(filter number? xs)
(take xs 2)
"""): {"mode": "validate"},
    _b("""
(define start 1)
(define stop 6)
(map integer? (range start stop))
"""): {"mode": "validate"},
    _b("""
(sort (map number? (list 5 2 9 1)) <)
(sort (filter positive? (range -3 10)) >)
"""): {"mode": "structure"},
    _b("""
(define n 3)
(take (filter positive? (range -2 10)) n)
"""): {"mode": "structure"},
    _b("""
(define (square x) (* x x))
(map square (list 1 2 3))
(foldl + 0 (map square (list 1 2 3)))
"""): {"mode": "validate"},
    _b("""
(foldl - 0 (list 1 2 3))
(foldr - 0 (list 1 2 3))
"""): {"mode": "validate"},
    _b("""
(define (item x) (* x x))
(foldr + 0 (map item (range 1 6)))

(define (item x) (* x x))
(foldr + 0 (map item (list 1 6)))

(define (item x) (* x x))
(foldl + 0 (map item (list 1 6)))
"""): {"mode": "validate"},
    _b("""
(first (range 1 5))
(rest '())
(map even? xs)
(filter odd? '())
(foldl + 0 (range 0 4))
(sort xs >)
(take '() 2)
(cons 0 xs)
"""): {"mode": "validate", "prelude": ["(define xs (list 1 2 3))"]},
}


def _normalize_block(block: str) -> str:
    lines = [ln.rstrip() for ln in block.splitlines()]
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return "\n".join(lines)


def _extract_unique_racket_blocks(md_text: str) -> list[str]:
    blocks: list[str] = []
    in_block = False
    current: list[str] = []

    for raw_line in md_text.splitlines():
        line = raw_line.rstrip("\n")
        stripped = line.strip()

        if not in_block and stripped == "```racket":
            in_block = True
            current = []
            continue

        if in_block and stripped == "```":
            normalized = _normalize_block("\n".join(current))
            if normalized:
                blocks.append(normalized)
            in_block = False
            current = []
            continue

        if in_block:
            current.append(line)

    if in_block:
        raise AssertionError("Unterminated ```racket fence in BA_UserManual.md")

    unique: list[str] = []
    seen: set[str] = set()
    for block in blocks:
        if block not in seen:
            unique.append(block)
            seen.add(block)
    return unique


def _tokenize_expr_line(expr_line: str) -> list[str]:
    return re.findall(r"'\(\)|[^\s()]+", expr_line)


def _pill_for_token(tok: str) -> dict:
    if tok in _KEYWORD_LABELS:
        category = "keyword"
    elif tok in _FUNCTION_LABELS:
        category = "function"
    elif tok in _CONDITION_LABELS:
        category = "condition"
    elif tok in _OPERATOR_LABELS:
        category = "operator"
    elif tok in {"#t", "#f", "'()"}:
        category = "bool_null"
    elif re.fullmatch(r"-?\d+(?:\.\d+)?", tok):
        category = "number"
    else:
        category = "variable"
    return {"label": tok, "category": category}


def _line_to_pills(expr_line: str) -> list[dict]:
    tokens = _tokenize_expr_line(expr_line)
    return [_pill_for_token(t) for t in tokens]


def _split_program_lines(block: str) -> list[str]:
    return [ln.strip() for ln in block.splitlines() if ln.strip()]


def _context_prelude_for_block(block: str) -> list[str]:
    case = _BLOCK_CASES.get(block, {})
    return list(case.get("prelude", []))


def _manual_blocks() -> list[str]:
    text = _MANUAL_PATH.read_text(encoding="utf-8")
    return _extract_unique_racket_blocks(text)


def test_user_manual_racket_block_count_guard():
    blocks = _manual_blocks()
    assert len(blocks) == _EXPECTED_RACKET_BLOCK_COUNT


def test_user_manual_every_racket_block_has_a_parity_mapping_case():
    blocks = _manual_blocks()
    assert set(blocks) == set(_BLOCK_CASES.keys())


def _assert_block_structure(block: str) -> None:
    for line in _split_program_lines(block):
        opens = line.count("(")
        closes = line.count(")")
        assert opens == closes, f"Unbalanced parentheses in sample line: {line}"

        tokens = _tokenize_expr_line(line)
        assert tokens, f"Empty or unparsable sample line: {line}"

        head = tokens[0]
        allowed_heads = _KEYWORD_LABELS | _FUNCTION_LABELS | _CONDITION_LABELS | _OPERATOR_LABELS | {"'()"}
        assert head in allowed_heads, f"Unsupported head token in sample line: {line}"


def test_user_manual_parity_cases_execute_without_redundant_per_sample_test_files():
    failures: list[str] = []

    for idx, block in enumerate(_manual_blocks(), start=1):
        case = _BLOCK_CASES[block]
        mode = case.get("mode", "validate")

        try:
            _assert_block_structure(block)
            if mode == "validate":
                prelude_lines = _context_prelude_for_block(block)
                code_lines = _split_program_lines(block)
                all_lines = prelude_lines + code_lines
                program = [_line_to_pills(ln) for ln in all_lines]
                result = validate_program(program)
                assert result.ok, result.message
        except AssertionError as ex:
            head = _split_program_lines(block)[0] if _split_program_lines(block) else "<empty>"
            failures.append(f"block #{idx}: {head} -> {ex}")

    assert not failures, "\n".join(["User manual parity failures:"] + failures)
