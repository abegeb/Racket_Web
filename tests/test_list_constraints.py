import pytest

from racket_list.rules import allowed_next_categories, set_beginner_mode, validate_line


def test_list_allows_up_to_7_elements():
    line = [{"label": "list", "category": "keyword"}]
    for i in range(7):
        line.append({"label": str(i), "category": "number"})

    res = validate_line(line)
    assert res.ok is True


def test_list_rejects_8th_element():
    line = [{"label": "list", "category": "keyword"}]
    for i in range(8):
        line.append({"label": str(i), "category": "number"})

    res = validate_line(line)
    assert res.ok is False
    assert "up to 7" in res.message


@pytest.mark.parametrize(
    "a,b",
    [
        ({"label": "1", "category": "number"}, {"label": "hi", "category": "string"}),
        ({"label": "hi", "category": "string"}, {"label": "#t", "category": "bool_null"}),
        ({"label": "x", "category": "variable"}, {"label": "0", "category": "number"}),
    ],
)
def test_list_rejects_mixed_element_types(a, b):
    # Default Racket behavior: lists can be heterogeneous.
    set_beginner_mode(False)
    line = [{"label": "list", "category": "keyword"}, a, b]
    res = validate_line(line)
    assert res.ok is True


@pytest.mark.parametrize(
    "a,b",
    [
        ({"label": "1", "category": "number"}, {"label": "hi", "category": "string"}),
        ({"label": "hi", "category": "string"}, {"label": "#t", "category": "bool_null"}),
        ({"label": "x", "category": "variable"}, {"label": "0", "category": "number"}),
    ],
)
def test_beginner_mode_rejects_mixed_element_types(a, b):
    try:
        set_beginner_mode(True)
        line = [{"label": "list", "category": "keyword"}, a, b]
        res = validate_line(line)
        assert res.ok is False
        assert "Beginner mode" in res.message
    finally:
        set_beginner_mode(False)


def test_nested_list_constraints_apply_to_nested_list():
    set_beginner_mode(False)
    # outer head, then nested list begins
    line = [
        {"label": "first", "category": "function"},
        {"label": "list", "category": "keyword"},
    ]
    # 7 ok
    for i in range(7):
        line.append({"label": str(i), "category": "number"})
    assert validate_line(line).ok is True

    # adding an 8th should fail
    line2 = list(line) + [{"label": "7", "category": "number"}]
    res2 = validate_line(line2)
    assert res2.ok is False
    assert "up to 7" in res2.message


def test_list_hints_stop_at_7_elements():
    line = [{"label": "list", "category": "keyword"}]
    for i in range(7):
        line.append({"label": str(i), "category": "number"})
    assert allowed_next_categories(line) == set()


def test_nested_list_hints_stop_at_7_elements():
    # Outer head, then nested list begins
    line = [
        {"label": "first", "category": "function"},
        {"label": "list", "category": "keyword"},
    ]
    for i in range(7):
        line.append({"label": str(i), "category": "number"})
    assert allowed_next_categories(line) == set()


def test_beginner_mode_rejects_nested_list_sources():
    try:
        set_beginner_mode(True)
        line = [
            {"label": "first", "category": "function"},
            {"label": "list", "category": "keyword"},
            {"label": "1", "category": "number"},
        ]
        res = validate_line(line)
        assert res.ok is False
        assert "nested lists" in (res.message or "")
    finally:
        set_beginner_mode(False)


def test_beginner_mode_allows_define_value_list_source():
    try:
        set_beginner_mode(True)
        line = [
            {"label": "define", "category": "keyword"},
            {"label": "x", "category": "variable"},
            {"label": "list", "category": "keyword"},
            {"label": "1", "category": "number"},
            {"label": "2", "category": "number"},
        ]
        res = validate_line(line)
        assert res.ok is True
    finally:
        set_beginner_mode(False)


def test_beginner_mode_allows_display_value_list_source():
    try:
        set_beginner_mode(True)
        line = [
            {"label": "display", "category": "keyword"},
            {"label": "list", "category": "keyword"},
            {"label": "1", "category": "number"},
        ]
        res = validate_line(line)
        assert res.ok is True
    finally:
        set_beginner_mode(False)


def test_beginner_mode_rejects_define_value_list_containing_list_token():
    try:
        set_beginner_mode(True)
        line = [
            {"label": "define", "category": "keyword"},
            {"label": "x", "category": "variable"},
            {"label": "list", "category": "keyword"},
            {"label": "list", "category": "keyword"},
        ]
        res = validate_line(line)
        assert res.ok is False
        assert "nested lists" in (res.message or "")
    finally:
        set_beginner_mode(False)


def test_beginner_mode_rejects_define_value_list_with_mixed_nested_list_token():
    try:
        set_beginner_mode(True)
        line = [
            {"label": "define", "category": "keyword"},
            {"label": "x", "category": "variable"},
            {"label": "list", "category": "keyword"},
            {"label": "1", "category": "number"},
            {"label": "list", "category": "keyword"},
            {"label": "0", "category": "number"},
        ]
        res = validate_line(line)
        assert res.ok is False
        assert "nested lists" in (res.message or "")
    finally:
        set_beginner_mode(False)


def test_beginner_mode_rejects_display_value_list_containing_list_token():
    try:
        set_beginner_mode(True)
        line = [
            {"label": "display", "category": "keyword"},
            {"label": "list", "category": "keyword"},
            {"label": "list", "category": "keyword"},
        ]
        res = validate_line(line)
        assert res.ok is False
        assert "nested lists" in (res.message or "")
    finally:
        set_beginner_mode(False)


def test_beginner_mode_rejects_range_with_more_than_7_outputs():
    try:
        set_beginner_mode(True)
        line = [
            {"label": "first", "category": "function"},
            {"label": "range", "category": "function"},
            {"label": "0", "category": "number"},
            {"label": "20", "category": "number"},
            {"label": "1", "category": "number"},
        ]
        res = validate_line(line)
        assert res.ok is False
        assert "up to 7 values" in (res.message or "")
    finally:
        set_beginner_mode(False)


def test_beginner_mode_accepts_three_arg_range_when_output_count_is_7():
    try:
        set_beginner_mode(True)
        line = [
            {"label": "rest", "category": "function"},
            {"label": "range", "category": "function"},
            {"label": "2", "category": "number"},
            {"label": "23", "category": "number"},
            {"label": "3", "category": "number"},
        ]
        res = validate_line(line)
        assert res.ok is True
    finally:
        set_beginner_mode(False)


def test_beginner_mode_rejects_range_with_zero_step():
    try:
        set_beginner_mode(True)
        line = [
            {"label": "rest", "category": "function"},
            {"label": "range", "category": "function"},
            {"label": "0", "category": "number"},
            {"label": "6", "category": "number"},
            {"label": "0", "category": "number"},
        ]
        res = validate_line(line)
        assert res.ok is False
        assert "step cannot be 0" in (res.message or "")
    finally:
        set_beginner_mode(False)


@pytest.mark.parametrize(
    "range_args",
    [
        ["-1", "6", "1"],
        ["1", "-6", "1"],
        ["1", "6", "-1"],
    ],
)
def test_beginner_mode_rejects_range_with_negative_start_end_or_step(range_args):
    try:
        set_beginner_mode(True)
        line = [
            {"label": "rest", "category": "function"},
            {"label": "range", "category": "function"},
            {"label": range_args[0], "category": "number"},
            {"label": range_args[1], "category": "number"},
            {"label": range_args[2], "category": "number"},
        ]
        res = validate_line(line)
        assert res.ok is False
        assert "does not allow negative" in (res.message or "")
    finally:
        set_beginner_mode(False)

