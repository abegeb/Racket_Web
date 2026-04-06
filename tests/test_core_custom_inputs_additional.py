from racket_list.core import format_onecompiler_for_display, parse_onecompiler_response_data
from racket_list.custom_inputs import (
    parse_custom_number_list_text,
    sanitize_custom_number_builder_input,
    sanitize_custom_number_list_palette_input,
)


def test_parse_onecompiler_response_data_serializes_non_string_exception_payload():
    out = parse_onecompiler_response_data(
        {
            "stderr": "",
            "exception": {"type": "ValueError", "detail": "oops"},
            "stdout": None,
        }
    )
    assert out["isValid"] is False
    assert out["message"] == "OneCompiler Error"
    assert '"type": "ValueError"' in (out["simulatedEvaluation"] or "")


def test_format_onecompiler_for_display_error_path_uses_message_fallback():
    status, details, color = format_onecompiler_for_display({"isValid": False, "message": "boom"})
    assert status.startswith("There is an issue")
    assert "boom" in details
    assert color == "red"


def test_parse_custom_number_list_text_honors_custom_max_items_argument():
    assert parse_custom_number_list_text("1 2 3", max_items=3) == ["1", "2", "3"]
    assert parse_custom_number_list_text("1 2 3 4", max_items=3) is None


def test_sanitize_palette_removes_invalid_chars_and_clamps_digits():
    # Invalid chars are stripped; digit count per token is clamped to max 3.
    assert sanitize_custom_number_list_palette_input("12a4") == "124"
    assert sanitize_custom_number_list_palette_input("1234") == "123"


def test_sanitize_palette_normalizes_dots_and_rejects_leading_dot_shape():
    assert sanitize_custom_number_list_palette_input("1..2") == "1.2"
    assert sanitize_custom_number_list_palette_input(".5") == "5"


def test_builder_sanitizer_strips_all_spaces_only():
    assert sanitize_custom_number_builder_input(" -1 2 . 3 ") == "-12.3"
