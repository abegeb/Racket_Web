import pytest

from racket_list.rules import (
    allowed_next_categories,
    set_beginner_mode,
    validate_append,
    validate_insert_at,
    validate_line,
    validate_move,
)


def test_rules_start_of_line_allows_forms():
    """At start of line, you can start with keyword/function/operator/condition."""
    assert allowed_next_categories([]) == {"keyword", "function", "operator", "condition", "number", "string", "bool_null", "variable"}


def test_rules_start_of_line_allows_define_keyword_by_label():
    res = validate_append([], {"label": "define", "category": "keyword"})
    assert res.ok is True

def test_rules_allows_args_after_nested_list_keyword():
    # When `list` appears after the head symbol, we treat it as starting
    # a nested `(list ...)` form, so additional args should be allowed.
    line = [
        {"label": "first", "category": "function"},
        {"label": "list", "category": "keyword"},
    ]

    res = validate_append(line, {"label": "1", "category": "number"})
    assert res.ok is True

    line2 = line + [{"label": "1", "category": "number"}]
    res2 = validate_append(line2, {"label": "2", "category": "number"})
    assert res2.ok is True


def test_rules_sort_nested_list_allows_operator_when_beginner_mode_off():
    try:
        set_beginner_mode(False)
        line = [
            {"label": "sort", "category": "function"},
            {"label": "list", "category": "keyword"},
            {"label": "3", "category": "number"},
            {"label": "1", "category": "number"},
        ]
        allowed = allowed_next_categories(line)
        assert "operator" in allowed
    finally:
        set_beginner_mode(False)


def test_rules_sort_nested_list_keeps_current_behavior_when_beginner_mode_on():
    try:
        set_beginner_mode(True)
        line = [
            {"label": "sort", "category": "function"},
            {"label": "list", "category": "keyword"},
            {"label": "3", "category": "number"},
            {"label": "1", "category": "number"},
        ]
        allowed = allowed_next_categories(line)
        assert "operator" not in allowed
    finally:
        set_beginner_mode(False)


def test_rules_sort_nested_list_accepts_single_final_comparator_only():
    try:
        set_beginner_mode(False)
        line = [
            {"label": "sort", "category": "function"},
            {"label": "list", "category": "keyword"},
            {"label": "0", "category": "number"},
            {"label": "20", "category": "number"},
            {"label": "3", "category": "number"},
        ]

        # Comparator is allowed once to complete the sort expression.
        res_ok = validate_append(line, {"label": "<", "category": "operator"})
        assert res_ok.ok is True

        completed = line + [{"label": "<", "category": "operator"}]
        # Once comparator is present, no extra tokens are allowed.
        res_extra_op = validate_append(completed, {"label": "<", "category": "operator"})
        assert res_extra_op.ok is False
        res_extra_num = validate_append(completed, {"label": "9", "category": "number"})
        assert res_extra_num.ok is False

        # Fully malformed tails with multiple comparators are invalid line forms.
        malformed = [
            {"label": "sort", "category": "function"},
            {"label": "list", "category": "keyword"},
            {"label": "0", "category": "number"},
            {"label": "20", "category": "number"},
            {"label": "3", "category": "number"},
            {"label": "<", "category": "operator"},
            {"label": "<", "category": "operator"},
        ]
        assert validate_line(malformed).ok is False
    finally:
        set_beginner_mode(False)


def test_rules_define_requires_variable_then_value():
    """define must be followed by a variable, then a value/expression."""

    line = [{"label": "define", "category": "keyword"}]
    assert allowed_next_categories(line) == {"variable"}

    line2 = [
        {"label": "define", "category": "keyword"},
        {"label": "x", "category": "variable"},
    ]
    allowed = allowed_next_categories(line2)
    # Value define path.
    assert "number" in allowed
    assert "function" in allowed
    assert "keyword" in allowed  # booleans/list
    # Function define path.
    assert "variable" in allowed


def test_rules_define_allows_simple_function_definition_builder_shape():
    """Builder shape for (define (sqr x) (* x x)) is constructible."""

    built: list[dict] = []
    for pill in [
        {"label": "define", "category": "keyword"},
        {"label": "sqr", "category": "variable"},
        {"label": "x", "category": "variable"},
        {"label": "*", "category": "operator"},
        {"label": "x", "category": "variable"},
        {"label": "x", "category": "variable"},
    ]:
        res = validate_append(built, pill)
        assert res.ok is True
        built.append(pill)


def test_rules_define_treats_item_variable_like_other_variable_params():
    """Regression: var-item should not prematurely terminate define prefix."""

    built = [
        {"label": "define", "category": "keyword"},
        {"label": "square", "category": "variable", "isTerminal": False},
        {"label": "item", "category": "variable", "isTerminal": False},
    ]

    # Function body should be allowed after define fname param.
    res = validate_append(built, {"label": "*", "category": "operator"})
    assert res.ok is True


def test_rules_filter_requires_condition_then_list():
    """filter expects condition then list."""

    line = [{"label": "filter", "category": "function"}]
    assert allowed_next_categories(line) == {"condition"}

    line2 = [
        {"label": "filter", "category": "function"},
        {"label": "even?", "category": "condition"},
    ]
    assert allowed_next_categories(line2) == {"variable", "keyword", "function", "bool_null"}


def test_rules_map_allows_variable_function_name_then_list():
    line = [{"label": "map", "category": "function"}]
    allowed = allowed_next_categories(line)
    assert "variable" in allowed

    # map square (list 1)
    assert validate_append(line, {"label": "square", "category": "variable"}).ok is True

    built = []
    for pill in [
        {"label": "map", "category": "function"},
        {"label": "square", "category": "variable"},
        {"label": "list", "category": "keyword"},
        {"label": "1", "category": "number"},
    ]:
        res = validate_append(built, pill)
        assert res.ok is True
        built.append(pill)


def test_rules_map_beginner_mode_disallows_function_category_callable():
    try:
        set_beginner_mode(True)
        line = [{"label": "map", "category": "function"}]
        allowed = allowed_next_categories(line)
        assert "function" not in allowed
        assert "variable" in allowed
        assert "condition" in allowed
        assert "operator" in allowed
    finally:
        set_beginner_mode(False)


def test_rules_map_non_beginner_mode_allows_function_category_callable():
    try:
        set_beginner_mode(False)
        line = [{"label": "map", "category": "function"}]
        allowed = allowed_next_categories(line)
        assert "function" in allowed
    finally:
        set_beginner_mode(False)


def test_rules_foldr_beginner_mode_disallows_function_category_callable():
    try:
        set_beginner_mode(True)
        line = [{"label": "foldr", "category": "function"}]
        allowed = allowed_next_categories(line)
        assert "function" not in allowed
        assert "variable" in allowed
        assert "operator" in allowed
    finally:
        set_beginner_mode(False)


def test_rules_first_rest_require_list():
    """first/rest should only accept a list-ish next token."""

    for head in ("first", "rest"):
        line = [{"label": head, "category": "function"}]
        assert allowed_next_categories(line) == {"variable", "keyword", "function", "bool_null"}


def test_rules_first_accepts_range_as_list_source():
    built: list[dict] = []
    for pill in [
        {"label": "first", "category": "function"},
        {"label": "range", "category": "function"},
        {"label": "1", "category": "number"},
        {"label": "5", "category": "number"},
    ]:
        res = validate_append(built, pill)
        assert res.ok is True
        built.append(pill)


def test_rules_empty_predicate_accepts_range_and_empty_literal_sources():
    built_range: list[dict] = []
    for pill in [
        {"label": "empty?", "category": "condition"},
        {"label": "range", "category": "function"},
        {"label": "1", "category": "number"},
        {"label": "3", "category": "number"},
        {"label": "1", "category": "number"},
    ]:
        res = validate_append(built_range, pill)
        assert res.ok is True
        built_range.append(pill)

    built_empty: list[dict] = []
    for pill in [
        {"label": "empty?", "category": "condition"},
        {"label": "'()", "category": "bool_null"},
    ]:
        res = validate_append(built_empty, pill)
        assert res.ok is True
        built_empty.append(pill)


def test_rules_filter_accepts_range_source():
    built: list[dict] = []
    for pill in [
        {"label": "filter", "category": "function"},
        {"label": "even?", "category": "condition"},
        {"label": "range", "category": "function"},
        {"label": "0", "category": "number"},
        {"label": "6", "category": "number"},
        {"label": "2", "category": "number"},
    ]:
        res = validate_append(built, pill)
        assert res.ok is True
        built.append(pill)


def test_rules_define_value_allows_range_progression_up_to_three_args():
    built: list[dict] = []
    for pill in [
        {"label": "define", "category": "keyword"},
        {"label": "xs", "category": "variable"},
        {"label": "range", "category": "function"},
        {"label": "0", "category": "number"},
        {"label": "10", "category": "number"},
        {"label": "2", "category": "number"},
    ]:
        res = validate_append(built, pill)
        assert res.ok is True
        built.append(pill)


def test_rules_range_head_allows_optional_third_argument():
    built: list[dict] = []
    for pill in [
        {"label": "range", "category": "function"},
        {"label": "0", "category": "number"},
        {"label": "10", "category": "number"},
        {"label": "2", "category": "number"},
    ]:
        res = validate_append(built, pill)
        assert res.ok is True
        built.append(pill)


def test_validate_append_rejects_wrong_category_with_message():
    """validate_append returns a helpful message and expected categories."""

    line = [{"label": "define", "category": "keyword"}]
    res = validate_append(line, {"label": "1", "category": "number"})
    assert res.ok is False
    assert "variable" in res.expected_categories
    assert res.message


def test_validate_insert_at_rejects_invalid_mid_insert_and_accepts_valid():
    # define x 1 is valid; inserting another number before x is invalid.
    line = [
        {"label": "define", "category": "keyword"},
        {"label": "x", "category": "variable"},
        {"label": "#t", "category": "bool_null"},
    ]
    bad = validate_insert_at(line, {"label": "2", "category": "number"}, 1)
    assert bad.ok is False
    assert bad.message

    # Inserting a variable right after define keeps the prefix valid,
    # and now may represent a function parameter for a function definition.
    ok = validate_insert_at(line, {"label": "y", "category": "variable"}, 1)
    assert ok.ok is True


def test_validate_move_rejects_and_accepts_expected_reorders():
    # foldr function base list
    line = [
        {"label": "foldr", "category": "function"},
        {"label": "+", "category": "operator"},
        {"label": "0", "category": "number"},
        {"label": "list", "category": "keyword"},
    ]
    # Moving base (0) to position of function should be invalid.
    bad = validate_move(line, from_index=2, to_index=1)
    assert bad.ok is False

    # Moving list keyword to the end (no-op here) should remain valid.
    ok = validate_move(line, from_index=3, to_index=4)
    assert ok.ok is True
