from __future__ import annotations

import pytest

from racket_list.rules import allowed_next_categories, validate_append, validate_program


def _p(label: str, category: str, **extra) -> dict:
    pill = {"label": label, "category": category}
    pill.update(extra)
    return pill


@pytest.mark.parametrize(
    "head",
    [
        _p("first", "function"),
        _p("rest", "function"),
        _p("take", "function"),
        _p("sort", "function"),
        _p("empty?", "condition"),
    ],
)
def test_list_source_slots_reject_non_supported_function_starters(head: dict):
    res = validate_append([head], _p("filter", "function", id="func-filter"))
    assert res.ok is False
    assert "Expected a list source" in (res.message or "")


@pytest.mark.parametrize(
    "source",
    [
        _p("xs", "variable"),
        _p("list", "keyword", id="kw-list"),
        _p("range", "function", id="func-range"),
        _p("'()", "bool_null", id="list-empty"),
    ],
)
def test_list_source_slots_accept_supported_source_starters(source: dict):
    res = validate_append([_p("first", "function")], source)
    assert res.ok is True


def test_sort_range_progression_keeps_comparator_branch_available():
    line = [
        _p("sort", "function"),
        _p("range", "function"),
        _p("0", "number"),
        _p("10", "number"),
    ]
    allowed = allowed_next_categories(line)
    assert "operator" in allowed
    assert "number" in allowed
    assert "variable" in allowed


def test_take_range_progression_requires_count_then_completes():
    line = [
        _p("take", "function"),
        _p("range", "function"),
        _p("0", "number"),
        _p("10", "number"),
    ]
    assert allowed_next_categories(line) == {"number", "variable"}

    with_step = line + [_p("2", "number")]
    assert allowed_next_categories(with_step) == {"number", "variable"}

    complete_line = with_step + [_p("3", "number")]
    assert allowed_next_categories(complete_line) == set()


def test_fold_allows_nested_map_function_reference_when_function_is_defined():
    program = [
        [
            _p("define", "keyword"),
            _p("square", "variable", isTerminal=False),
            _p("item", "variable", isTerminal=False),
            _p("*", "operator"),
            _p("item", "variable"),
            _p("item", "variable"),
        ],
        [
            _p("foldr", "function"),
            _p("+", "operator"),
            _p("0", "number"),
            _p("map", "function"),
            _p("square", "variable"),
            _p("list", "keyword"),
            _p("1", "number"),
            _p("2", "number"),
        ],
    ]
    assert validate_program(program).ok is True


def test_fold_rejects_nested_map_function_reference_when_not_defined():
    program = [
        [
            _p("foldr", "function"),
            _p("+", "operator"),
            _p("0", "number"),
            _p("map", "function"),
            _p("unknown_fn", "variable"),
            _p("list", "keyword"),
            _p("1", "number"),
        ],
    ]
    res = validate_program(program)
    assert res.ok is False
    assert "Function 'unknown_fn' must be defined before use." in (res.message or "")


def test_user_defined_function_head_requires_function_definition_not_variable_definition():
    program = [
        [_p("define", "keyword"), _p("x", "variable"), _p("1", "number")],
        [_p("x", "variable"), _p("2", "number")],
    ]
    res = validate_program(program)
    assert res.ok is False
    assert "Function 'x' must be defined before use." in (res.message or "")


def test_user_defined_function_head_allowed_after_function_definition():
    program = [
        [
            _p("define", "keyword"),
            _p("inc", "variable", isTerminal=False),
            _p("n", "variable", isTerminal=False),
            _p("+", "operator"),
            _p("n", "variable"),
            _p("1", "number"),
        ],
        [_p("inc", "variable"), _p("2", "number")],
    ]
    assert validate_program(program).ok is True
