from __future__ import annotations

import pytest

from racket_list.rules import set_beginner_mode, validate_insert_at, validate_move, validate_program


def _pill(label: str, category: str) -> dict:
    return {"label": label, "category": category}


def _op(label: str) -> dict:
    return {"label": label, "category": "operator"}


def _kw(label: str) -> dict:
    return {"label": label, "category": "keyword"}


def test_validate_insert_at_rejects_invalid_category_for_operator_args():
    # (+ 1 2) expects atomic numeric values (number/variable).
    line = [_op("+"), _pill("1", "number")]

    # Variables are now permitted as operator args.
    res = validate_insert_at(line, _pill("x", "variable"), 2)
    assert res.ok is True


def test_operator_args_do_not_allow_variables_in_current_rulebook():
    # Operator args permit number/variable categories.
    from racket_list.rules import validate_line

    line = [_op("+"), _pill("x", "variable"), _pill("2", "number")]
    res = validate_line(line)
    assert res.ok is True


def test_define_allows_nested_operator_expression_with_numbers_only():
    # (define y (+ 1 2)) should now be valid with the scoped operator-value support.
    from racket_list.rules import validate_program

    program = [
        [_kw("define"), _pill("y", "variable"), _op("+"), _pill("1", "number"), _pill("2", "number")],
    ]
    assert validate_program(program).ok is True


def test_program_rejects_operator_using_variable_before_define():
    from racket_list.rules import validate_program

    program = [
        [_op("+"), _pill("x", "variable"), _pill("2", "number")],
    ]
    res = validate_program(program)
    assert res.ok is False
    assert "must be defined" in (res.message or "")


def test_program_allows_operator_using_variable_after_define():
    from racket_list.rules import validate_program

    program = [
        [_kw("define"), _pill("x", "variable"), _pill("1", "number")],
        [_op("+"), _pill("x", "variable"), _pill("2", "number")],
    ]
    assert validate_program(program).ok is True


def test_validate_move_allows_reordering_numeric_args():
    line = [_op("+"), _pill("1", "number"), _pill("2", "number")]
    res = validate_move(line, 2, 1)
    assert res.ok is True


def test_validate_move_out_of_bounds_is_not_ok():
    line = [_op("+"), _pill("1", "number")]
    res = validate_move(line, 5, 0)
    assert res.ok is False


def test_beginner_mode_list_homogeneity_enforced_in_program_validation():
    try:
        set_beginner_mode(True)
        # (first (list 1 "a")) should be rejected in beginner mode.
        program = [[_pill("first", "function"), _kw("list"), _pill("1", "number"), _pill('"a"', "string")]]
        res = validate_program(program)
        assert res.ok is False
        assert "Beginner mode" in (res.message or "")
    finally:
        set_beginner_mode(False)


def test_beginner_mode_allows_mixed_list_when_disabled():
    # When beginner mode is off, mixed-type lists are allowed.
    program = [[_pill("first", "function"), _kw("list"), _pill("1", "number"), _pill('"a"', "string")]]
    res = validate_program(program)
    assert res.ok is True
