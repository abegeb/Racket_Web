from __future__ import annotations

import pytest

from racket_list.rules import set_beginner_mode, validate_append


def _p(label: str, category: str) -> dict:
    return {"label": label, "category": category}


def _source(kind: str) -> list[dict]:
    if kind == "list":
        return [_p("list", "keyword"), _p("1", "number"), _p("2", "number")]
    if kind == "range":
        return [_p("range", "function"), _p("0", "number"), _p("5", "number")]
    if kind == "empty":
        return [_p("'()", "bool_null")]
    if kind == "var":
        return [_p("xs", "variable")]
    raise ValueError(f"unknown source kind: {kind}")


def _line_for(op: str, source_kind: str) -> list[dict]:
    src = _source(source_kind)
    if op == "first":
        return [_p("first", "function")] + src
    if op == "rest":
        return [_p("rest", "function")] + src
    if op == "empty?":
        return [_p("empty?", "condition")] + src
    if op == "map":
        return [_p("map", "function"), _p("even?", "condition")] + src
    if op == "filter":
        return [_p("filter", "function"), _p("even?", "condition")] + src
    if op == "foldl":
        return [_p("foldl", "function"), _p("+", "operator"), _p("0", "number")] + src
    if op == "foldr":
        return [_p("foldr", "function"), _p("+", "operator"), _p("0", "number")] + src
    if op == "sort":
        return [_p("sort", "function")] + src + [_p("<", "operator")]
    if op == "take":
        return [_p("take", "function")] + src + [_p("2", "number")]
    if op == "cons":
        return [_p("cons", "function"), _p("0", "number")] + src
    raise ValueError(f"unknown op: {op}")


def _assert_builder_accepts(line: list[dict]) -> None:
    built: list[dict] = []
    for pill in line:
        res = validate_append(built, pill)
        assert res.ok, f"Failed to append {pill} after {built}: {res.message}"
        built.append(pill)


@pytest.mark.parametrize(
    "op",
    ["first", "rest", "empty?", "map", "filter", "foldl", "foldr", "sort", "take", "cons"],
)
@pytest.mark.parametrize("source_kind", ["list", "range", "empty", "var"])
def test_builder_accepts_all_documented_source_operation_paths(op: str, source_kind: str):
    try:
        set_beginner_mode(False)
        _assert_builder_accepts(_line_for(op, source_kind))
    finally:
        set_beginner_mode(False)


@pytest.mark.parametrize(
    "prefix",
    [
        [_p("first", "function")],
        [_p("rest", "function")],
        [_p("empty?", "condition")],
        [_p("take", "function")],
        [_p("sort", "function")],
        [_p("filter", "function"), _p("even?", "condition")],
        [_p("map", "function"), _p("even?", "condition")],
        [_p("cons", "function"), _p("0", "number")],
    ],
)
def test_builder_rejects_non_list_producing_function_in_list_source_slot(prefix: list[dict]):
    # map is not a supported direct list-source starter in list-consuming slots.
    # The supported starters are variable, list, range, and '().
    res = validate_append(prefix, _p("map", "function"))
    assert res.ok is False
    assert "Expected a list source" in (res.message or "")


@pytest.mark.parametrize(
    "prefix",
    [
        [_p("foldl", "function"), _p("+", "operator"), _p("0", "number")],
        [_p("foldr", "function"), _p("+", "operator"), _p("0", "number")],
    ],
)
def test_builder_allows_nested_map_as_fold_list_source(prefix: list[dict]):
    res = validate_append(prefix, _p("map", "function"))
    assert res.ok is True


def test_builder_rejects_bool_true_as_list_source_for_empty_predicate():
    res = validate_append([_p("empty?", "condition")], _p("#t", "bool_null"))
    assert res.ok is False
    assert "Expected a list source" in (res.message or "")
