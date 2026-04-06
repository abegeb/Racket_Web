from racket_list.pills import PILLS


_ALLOWED_CATEGORIES = {
    "keyword",
    "bool_null",
    "function",
    "operator",
    "logic",
    "condition",
    "variable",
    "number",
    "string",
}


def test_pills_catalog_has_unique_ids_and_required_fields():
    ids = []
    for pill in PILLS:
        assert "id" in pill
        assert "label" in pill
        assert "category" in pill
        assert "isTerminal" in pill
        ids.append(str(pill["id"]))

    assert len(ids) == len(set(ids))


def test_pills_catalog_categories_are_from_known_set():
    for pill in PILLS:
        assert str(pill.get("category")) in _ALLOWED_CATEGORIES


def test_variable_templates_have_consistent_non_terminal_behavior():
    by_id = {str(p["id"]): p for p in PILLS}

    for var_id in ("var-item", "var-x", "var-custom"):
        assert var_id in by_id
        assert by_id[var_id].get("category") == "variable"
        assert by_id[var_id].get("isTerminal") is False


def test_list_and_range_templates_are_expression_starters():
    by_id = {str(p["id"]): p for p in PILLS}

    assert by_id["kw-list"].get("label") == "list"
    assert by_id["kw-list"].get("isTerminal") is False

    assert by_id["func-range"].get("label") == "range"
    assert by_id["func-range"].get("isTerminal") is False


def test_condition_predicate_dropdown_matches_supported_set():
    by_id = {str(p["id"]): p for p in PILLS}

    assert by_id["cond-even"].get("label") == "even?"
    assert by_id["cond-even"].get("dropdown_options") == [
        "even?",
        "odd?",
    ]

    assert by_id["cond-type"].get("label") == "number?"
    assert by_id["cond-type"].get("dropdown_options") == [
        "number?",
        "integer?",
        "positive?",
        "negative?",
        "string?",
    ]
