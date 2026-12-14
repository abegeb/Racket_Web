from __future__ import annotations

import pytest

from racket_list.rules import allowed_next_categories, validate_append, validate_program


def _p(label: str, category: str, **extra) -> dict:
    pill = {"label": label, "category": category}
    pill.update(extra)
    return pill


@pytest.mark.parametrize(
    "line, expected",
    [
        ([_p("range", "function")], {"number", "variable"}),
        ([_p("range", "function"), _p("0", "number")], {"number", "variable"}),
        (
            [_p("range", "function"), _p("0", "number"), _p("10", "number")],
            {"number", "variable"},
        ),
        (
            [_p("range", "function"), _p("0", "number"), _p("10", "number"), _p("2", "number")],
            set(),
        ),
    ],
)
def test_range_head_transition_contract(line: list[dict], expected: set[str]):
    assert allowed_next_categories(line) == expected


@pytest.mark.parametrize(
    "line, expected",
    [
        ([_p("empty?", "condition")], {"bool_null", "variable", "keyword", "function"}),
        ([_p("empty?", "condition"), _p("range", "function")], {"number", "variable"}),
        (
            [_p("empty?", "condition"), _p("range", "function"), _p("0", "number")],
            {"number", "variable"},
        ),
        (
            [_p("empty?", "condition"), _p("range", "function"), _p("0", "number"), _p("5", "number")],
            {"number", "variable"},
        ),
        (
            [
                _p("empty?", "condition"),
                _p("range", "function"),
                _p("0", "number"),
                _p("5", "number"),
                _p("1", "number"),
            ],
            set(),
        ),
    ],
)
def test_empty_predicate_range_transition_contract(line: list[dict], expected: set[str]):
    assert allowed_next_categories(line) == expected


@pytest.mark.parametrize(
    "line, expected",
    [
        (
            [_p("foldr", "function"), _p("+", "operator"), _p("0", "number")],
            {"variable", "keyword", "function", "bool_null"},
        ),
        (
            [_p("foldr", "function"), _p("+", "operator"), _p("0", "number"), _p("range", "function")],
            {"number", "variable"},
        ),
        (
            [
                _p("foldr", "function"),
                _p("+", "operator"),
                _p("0", "number"),
                _p("range", "function"),
                _p("0", "number"),
            ],
            {"number", "variable"},
        ),
        (
            [
                _p("foldr", "function"),
                _p("+", "operator"),
                _p("0", "number"),
                _p("range", "function"),
                _p("0", "number"),
                _p("6", "number"),
            ],
            {"number", "variable"},
        ),
        (
            [
                _p("foldr", "function"),
                _p("+", "operator"),
                _p("0", "number"),
                _p("range", "function"),
                _p("0", "number"),
                _p("6", "number"),
                _p("2", "number"),
            ],
            set(),
        ),
    ],
)
def test_fold_range_transition_contract(line: list[dict], expected: set[str]):
    assert allowed_next_categories(line) == expected


def test_keyword_validation_contract_for_non_list_keyword_in_slot():
    line = [_p("map", "function"), _p("x", "variable")]
    # category is allowed here, but only list keyword is accepted for keyword pills.
    res = validate_append(line, _p("define", "keyword"))
    assert res.ok is False
    # List-source-slot validation fires first for this branch.
    assert "Expected a list source" in (res.message or "")


def test_start_of_line_keyword_contract_accepts_define_display_list_only():
    for lbl in ("define", "display", "list"):
        res = validate_append([], _p(lbl, "keyword"))
        assert res.ok is True

    bad = validate_append([], _p("if", "keyword"))
    assert bad.ok is False


def test_define_ambiguous_prefix_contract_allows_both_paths_until_body_decides():
    # Ambiguous prefix should remain valid while still buildable as either value-define or function-define.
    line = [_p("define", "keyword"), _p("x", "variable"), _p("y", "variable", isTerminal=False)]
    allowed = allowed_next_categories(line)
    assert "number" in allowed
    assert "operator" in allowed

    # Value-define ambiguity is currently accepted in program validation.
    program_value = [
        [_p("define", "keyword"), _p("x", "variable"), _p("y", "variable")],
        [_p("define", "keyword"), _p("y", "variable"), _p("1", "number")],
    ]
    assert validate_program(program_value).ok is True

    # Function-define path with body remains valid.
    program_func = [
        [
            _p("define", "keyword"),
            _p("inc", "variable", isTerminal=False),
            _p("n", "variable", isTerminal=False),
            _p("+", "operator"),
            _p("n", "variable"),
            _p("1", "number"),
        ]
    ]
    assert validate_program(program_func).ok is True


def test_filter_map_transition_contract_callable_slot():
    line = [
        _p("filter", "function"),
        _p("even?", "condition"),
        _p("map", "function", id="func-map"),
    ]
    expected = {"condition", "function", "operator", "variable"}
    assert allowed_next_categories(line) == expected


def test_filter_map_transition_contract_list_source_slot():
    line = [
        _p("filter", "function"),
        _p("even?", "condition"),
        _p("map", "function", id="func-map"),
        _p("y", "variable"),
    ]
    expected = {"variable", "keyword", "function", "bool_null"}
    assert allowed_next_categories(line) == expected


def test_filter_map_validate_append_supports_range_list_and_variable_sources():
    # Source: range
    built_range: list[dict] = []
    for pill in [
        _p("filter", "function"),
        _p("even?", "condition"),
        _p("map", "function", id="func-map"),
        _p("y", "variable"),
        _p("range", "function"),
        _p("0", "number"),
        _p("20", "number"),
        _p("3", "number"),
    ]:
        res = validate_append(built_range, pill)
        assert res.ok is True
        built_range.append(pill)

    # Source: list
    built_list: list[dict] = []
    for pill in [
        _p("filter", "function"),
        _p("even?", "condition"),
        _p("map", "function", id="func-map"),
        _p("y", "variable"),
        _p("list", "keyword"),
        _p("1", "number"),
        _p("2", "number"),
    ]:
        res = validate_append(built_list, pill)
        assert res.ok is True
        built_list.append(pill)

    # Source: variable
    built_var: list[dict] = []
    for pill in [
        _p("filter", "function"),
        _p("even?", "condition"),
        _p("map", "function", id="func-map"),
        _p("y", "variable"),
        _p("xs", "variable"),
    ]:
        res = validate_append(built_var, pill)
        assert res.ok is True
        built_var.append(pill)


def test_filter_range_transition_contract_regression_unchanged():
    line = [
        _p("filter", "function"),
        _p("even?", "condition"),
        _p("range", "function"),
    ]
    assert allowed_next_categories(line) == {"number", "variable"}


def test_validate_program_allows_filter_nested_map_callable_when_function_defined():
    program = [
        [
            _p("define", "keyword"),
            _p("item", "variable"),
            _p("x", "variable", isTerminal=False),
            _p("+", "operator"),
            _p("x", "variable"),
            _p("x", "variable"),
        ],
        [
            _p("filter", "function"),
            _p("even?", "condition"),
            _p("map", "function", id="func-map"),
            _p("item", "variable"),
            _p("range", "function"),
            _p("0", "number"),
            _p("20", "number"),
            _p("3", "number"),
        ],
    ]

    assert validate_program(program).ok is True
