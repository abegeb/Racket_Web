import pytest


from racket_list.custom_inputs import (
    parse_custom_number_list_text,
    sanitize_custom_number_list_palette_input,
    sanitize_custom_number_builder_input,
)


@pytest.mark.parametrize(
    "s, expected",
    [
        ("1 2", ["1", "2"]),
        ("-1 2.3 0", ["-1", "2.3", "0"]),
        ("999", ["999"]),
    ],
)
def test_parse_custom_number_list_valid(s: str, expected: list[str]):
    assert parse_custom_number_list_text(s) == expected


@pytest.mark.parametrize(
    "s",
    [
        "",
        " ",
        "1  2",  # multiple spaces
        " 1 2",
        "1 2 ",
        "1\n2",
        "1\t2",
        "1,2",
        "1 a",
        "1234 1",  # invalid token
    ],
)
def test_parse_custom_number_list_invalid_spacing_or_token(s: str):
    assert parse_custom_number_list_text(s) is None


def test_parse_custom_number_list_max_items_enforced():
    assert parse_custom_number_list_text("1 2 3 4 5 6 7") == ["1", "2", "3", "4", "5", "6", "7"]
    assert parse_custom_number_list_text("1 2 3 4 5 6 7 8") is None


def test_sanitize_palette_prevents_double_spaces():
    assert sanitize_custom_number_list_palette_input("1  2") == "1 2"


def test_sanitize_palette_prevents_starting_8th_token():
    # Attempting to add an 8th number is removed.
    assert sanitize_custom_number_list_palette_input("1 2 3 4 5 6 7 8") == "1 2 3 4 5 6 7"
    # Attempting to type a trailing space after 7 tokens is removed.
    assert sanitize_custom_number_list_palette_input("1 2 3 4 5 6 7 ") == "1 2 3 4 5 6 7"


@pytest.mark.parametrize(
    "typed, expected",
    [
        ("-", "-"),
        ("-1", "-1"),
        ("-1.", "-1."),
        ("-1.3", "-1.3"),
        ("0.", "0."),
        ("0.77", "0.77"),
        ("1 0.77", "1 0.77"),
        ("-1.3 0.77", "-1.3 0.77"),
        # Completed token cannot end with '.' once user moves on to next token.
        ("333. 1", "333 1"),
        # '-' after digits is removed.
        ("1-", "1"),
    ],
)
def test_sanitize_palette_allows_in_progress_decimal_and_negative(typed: str, expected: str):
    assert sanitize_custom_number_list_palette_input(typed) == expected


def test_sanitize_builder_disallows_spaces():
    assert sanitize_custom_number_builder_input("1 2") == "12"


@pytest.mark.parametrize(
    "s",
    [
        "-",
        "1.",
        "-1.",
        "0.",
        "-0.",
        "1 2.",
        "1 -",
        "1 -1.",
    ],
)
def test_palette_partial_states_are_preserved_by_sanitizer(s: str):
    # Sanitizer should not delete '-' or trailing '.' while user is mid-token.
    assert sanitize_custom_number_list_palette_input(s) == s
