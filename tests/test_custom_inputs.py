import pytest

from racket_list.custom_inputs import (
    is_valid_custom_number_text,
    is_valid_custom_string_text,
    is_valid_custom_variable_name,
    normalize_custom_number_text,
    normalize_custom_string_text,
    normalize_custom_variable_name,
    quote_racket_string,
    unquote_racket_string,
)


@pytest.mark.parametrize(
    "raw, expected",
    [
        (None, ""),
        ("", ""),
        ("  12 ", "12"),
        (" -3 ", "-3"),
    ],
)
def test_normalize_custom_number_text_strips(raw, expected):
    assert normalize_custom_number_text(raw) == expected


@pytest.mark.parametrize(
    "s, expected",
    [
        ("0", True),
        ("9", True),
        ("10", True),
        ("123", True),
        ("1.2", True),
        ("12.3", True),
        ("-1", True),
        ("-12", True),
        ("-1.2", True),
        ("", False),
        (" ", False),
        (".", False),
        (".5", False),
        ("5.", False),
        ("1..2", False),
        ("1234", False),
        ("1.23", True),
        ("-", False),
        ("--1", False),
        ("1-", False),
        ("1e3", False),
        ("abc", False),
    ],
)
def test_is_valid_custom_number_text(s, expected):
    assert is_valid_custom_number_text(s) is expected


@pytest.mark.parametrize(
    "raw, expected",
    [
        (None, ""),
        ("", ""),
        ("abc", "abc"),
        ("  spaced  ", "  spaced  "),
    ],
)
def test_normalize_custom_string_text_preserves(raw, expected):
    assert normalize_custom_string_text(raw) == expected


@pytest.mark.parametrize(
    "s, expected",
    [
        ("", True),
        ("a", True),
        ("abcde", True),
        ("abcdef", False),
    ],
)
def test_is_valid_custom_string_text_max_len_5(s, expected):
    assert is_valid_custom_string_text(s) is expected


def test_quote_unquote_roundtrip_with_escapes():
    raw = 'a"b\\c'
    quoted = quote_racket_string(raw)
    assert quoted.startswith('"') and quoted.endswith('"')
    assert unquote_racket_string(quoted) == raw


@pytest.mark.parametrize(
    "raw, expected",
    [
        (None, ""),
        ("", ""),
        ("  x ", "x"),
        ("a-b", "a-b"),
    ],
)
def test_normalize_custom_variable_name_strips(raw, expected):
    assert normalize_custom_variable_name(raw) == expected


@pytest.mark.parametrize(
    "name, expected",
    [
        ("", True),
        ("a", True),
        ("abcde", True),
        ("a1b", True),
        ("a-b", True),
        ("1a", False),
        ("-a", False),
        ("a_", False),
        ("abcdef", False),
        ("a--", True),
    ],
)
def test_is_valid_custom_variable_name_rules(name, expected):
    assert is_valid_custom_variable_name(name) is expected
