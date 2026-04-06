import pytest


def _is_valid_custom_number_text(s: str) -> bool:
    """Mirror of UI validation rules for custom number pill.

    Rules:
    - Allow only digits and at most one '.'
    - Must contain at least 1 digit total
    - Total digits (excluding '.') <= 3
    - Total characters max is 4 when '.' is present
    - If no '.', max 3 digits
    - Disallow trailing '.', e.g. '123.'
    - Disallow leading '.', e.g. '.5'
    """
    if s is None:
        return False
    s = str(s).strip()
    if not s:
        return False

    # Optional leading '-'
    if s.startswith("-"):
        s_body = s[1:]
        if not s_body:
            return False
    else:
        s_body = s

    if any(ch not in "0123456789." for ch in s_body):
        return False
    if s_body.count(".") > 1:
        return False
    if s_body.endswith("."):
        return False

    digits = [ch for ch in s_body if ch.isdigit()]
    if len(digits) < 1:
        return False
    if len(digits) > 3:
        return False

    if "." in s_body:
        if len(s_body) > 4:
            return False
    else:
        if len(s_body) > 3:
            return False

    if s_body.startswith("."):
        return False

    return True


@pytest.mark.parametrize(
    "val",
    [
        "0",
        "7",
        "42",
        "999",
        "0.5",
        "1.2",
        "12.3",
        "99.9",
        "-0",
        "-7",
        "-42",
        "-999",
        "-0.2",
        "-12.3",
    ],
)
def test_custom_number_valid(val: str):
    assert _is_valid_custom_number_text(val)


@pytest.mark.parametrize(
    "val",
    [
        "",
        " ",
        ".",
        ".5",
        "-.5",
        "123.",
        "-123.",
        "1234",
        "1000",
        "12.34",
        "1..2",
        "1.2.3",
        "--1",
        "1-",
        "1,2",
        "abc",
    ],
)
def test_custom_number_invalid(val: str):
    assert not _is_valid_custom_number_text(val)
