from __future__ import annotations

import re

"""Custom input normalization and validation helpers.

Purpose:
- Provide single-source validation/sanitization rules for custom number,
  string, and variable pills across palette and builder edit flows.

Dependencies:
- Standard library `re` only.

Linked usage:
- Imported and used by `src/main.py` for input on_change/on_blur behavior,
  drag/drop payload normalization, and double-click append semantics.

Traceability:
- REQ-CORE-FUNC-003: consistent custom-input rules across UI paths.
- REQ-UI-FUNC-010..015 and REQ-UI-POL-001/002: bulk-number input policy,
  strict tokenization, and palette-vs-builder behavior.
"""


def normalize_custom_number_text(s: str) -> str:
    """Normalize custom-number text by trimming surrounding whitespace."""
    return str(s or "").strip()


def is_valid_custom_number_text(s: str) -> bool:
    """Validate 1–3 digit int, or float with one '.' where '.' isn't a digit.

    Rules:
    - Allow only digits and at most one '.'
    - Must contain at least 1 digit total
    - Total digits (excluding '.') <= 3
    - If '.' is present, total length <= 4
    - Disallow trailing '.', e.g. '123.'
    - Allow optional leading '-'
    - Disallow leading '.', e.g. '.5'
    """

    if s is None:
        return False
    s = str(s).strip()
    if not s:
        return False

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
    if s_body.startswith("."):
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

    return True


def parse_custom_number_list_text(s: str, *, max_items: int = 7) -> list[str] | None:
    """Parse a strict space-separated list of custom numbers.

    Constraints (by user story):
    - Space separated only (no commas/newlines/tabs)
    - Exactly one space between numbers (no multiple spaces)
    - Up to `max_items` numbers
    - Each token must pass `is_valid_custom_number_text`

    Returns normalized tokens on success, otherwise None.
    """

    if s is None:
        return None

    raw = str(s)
    if raw.strip() == "":
        return None

    if raw.startswith(" ") or raw.endswith(" "):
        return None

    if "\n" in raw or "\r" in raw or "\t" in raw:
        return None

    if "  " in raw:
        return None

    parts = raw.split(" ")
    if any(p == "" for p in parts):
        return None

    if len(parts) > max_items:
        return None

    normalized: list[str] = []
    for part in parts:
        token = normalize_custom_number_text(part)
        if not is_valid_custom_number_text(token):
            return None
        normalized.append(token)

    return normalized


def sanitize_custom_number_list_palette_input(s: str, *, max_items: int = 7) -> str:
    """Actively prevent invalid custom-number list typing in the palette.

    This is NOT a validator; it is an auto-corrector used while the student types.

        Enforced rules:
        - No double spaces (collapse to single spaces).
        - At most `max_items` tokens; if the user attempts to begin token `max_items + 1`,
            the extra input is removed.
        - Allow *in-progress* token states while typing (e.g. '-', '0.', '-1.') so that
            learners can complete valid negatives/decimals without the UI fighting them.
        - Prevent invalid placements:
            - '-' is only allowed at the start of a token.
            - '.' is only allowed after at least one digit and cannot be the final character
                if there are already digits in the token (prevents '333.').

    The returned string is safe to put back into the TextField immediately.
    """

    if s is None:
        return ""

    raw = str(s)

    # Collapse double spaces.
    while "  " in raw:
        raw = raw.replace("  ", " ")

    def _sanitize_token(token: str, *, is_last_token: bool) -> str:
        if token == "":
            return ""

        t = str(token)

        # Keep only digits, '.', and optional leading '-'.
        is_negative = t.startswith("-")
        if is_negative:
            t_body = t[1:]
        else:
            t_body = t

        t_body = "".join(ch for ch in t_body if ch.isdigit() or ch == ".")

        # Collapse multiple '.' to a single '.' (keep first).
        if t_body.count(".") > 1:
            first = t_body.find(".")
            t_body = t_body[: first + 1] + t_body[first + 1 :].replace(".", "")

        digits_only = "".join(ch for ch in t_body if ch.isdigit())
        has_digits = len(digits_only) > 0

        # Disallow leading '.' (e.g. '.5') by removing it (student should type '0.5').
        if t_body.startswith("."):
            t_body = t_body[1:]

        # Prevent trailing '.' when the token is *not* currently being edited.
        # This avoids allowing completed '333.' tokens while still allowing in-progress '1.' typing.
        if (not is_last_token) and t_body.endswith("."):
            t_body = t_body[:-1]

        # If token is only '-' and it's the last token, allow as in-progress.
        if is_negative and t_body == "" and is_last_token:
            return "-"

        # If token ends with '.' and has digits, allow only as in-progress for last token.
        if t_body.endswith(".") and has_digits and is_last_token:
            return ("-" if is_negative else "") + t_body

        # Enforce number length constraints to reduce impossible states while typing.
        # This mirrors is_valid_custom_number_text limits but allows in-progress values.
        # - max 3 digits total
        if len(digits_only) > 3:
            # Keep leftmost 3 digits; preserve '.' position if present and still meaningful.
            kept_digits = digits_only[:3]
            if "." in t_body:
                # Rebuild as <first_digit(s)>.<rest> based on original dot position
                before_dot = "".join(ch for ch in t_body.split(".", 1)[0] if ch.isdigit())
                after_dot = "".join(ch for ch in t_body.split(".", 1)[1] if ch.isdigit())
                merged = (before_dot + after_dot)[:3]
                # Keep at least one digit before dot.
                rebuilt = merged[: len(before_dot) or 1]
                remainder = merged[len(rebuilt) :]
                t_body = rebuilt + ("." + remainder if remainder else "")
            else:
                t_body = kept_digits

        # Remove '.' if it exists but there are no digits at all.
        if not has_digits:
            t_body = "".join(ch for ch in t_body if ch.isdigit())

        # Final token result.
        return ("-" if is_negative else "") + t_body

    # Split preserving spaces via raw.split, but sanitize tokens.
    raw_parts = raw.split(" ")
    tokens = [p for p in raw_parts if p != ""]

    # Enforce max tokens.
    if len(tokens) > max_items:
        tokens = tokens[:max_items]

    sanitized_tokens: list[str] = []
    for idx, tok in enumerate(tokens):
        sanitized_tokens.append(_sanitize_token(tok, is_last_token=(idx == len(tokens) - 1)))

    # If at max tokens, do not allow starting an 8th token or trailing spaces.
    joined = " ".join(sanitized_tokens)
    if len(tokens) >= max_items:
        return joined

    # Preserve a trailing space only if the user is between tokens (starting a new one).
    # But never allow double spaces (already collapsed).
    if raw.endswith(" "):
        return joined + " "

    return joined


def sanitize_custom_number_builder_input(s: str) -> str:
    """Sanitize custom-number input while editing inside the builder.

    Builder editing is strictly single-value. Spaces are not allowed (bulk/list mode is palette-only).
    """

    if s is None:
        return ""
    return str(s).replace(" ", "")


def normalize_custom_string_text(s: str) -> str:
    """Normalize custom-string text while preserving inner content."""
    return str(s or "")


def is_valid_custom_string_text(s: str) -> bool:
    """Allow up to 5 characters (not counting surrounding quotes)."""

    s = normalize_custom_string_text(s)
    if s == "":
        return True
    return len(s) <= 5


def quote_racket_string(s: str) -> str:
    """Quote and minimally escape a string for Racket source."""

    s = normalize_custom_string_text(s)
    s = s.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{s}"'


def unquote_racket_string(label: str) -> str:
    """Remove surrounding quotes from a Racket string label when present."""
    label = str(label or "")
    if len(label) >= 2 and label.startswith('"') and label.endswith('"'):
        inner = label[1:-1]
        return inner.replace('\\"', '"').replace("\\\\", "\\")
    return label


def normalize_custom_variable_name(s: str) -> str:
    """Normalize custom-variable text by trimming surrounding whitespace."""
    return str(s or "").strip()


_CUSTOM_VAR_RE = re.compile(r"[A-Za-z][A-Za-z0-9-]{0,4}$")


def is_valid_custom_variable_name(name: str) -> bool:
    """Validate a user-defined variable name.

    Conservative rules for this project:
    - 1..5 characters
    - start with a letter
    - then letters/digits/hyphen only
    - empty is allowed in the UI as 'unset'
    """

    name = normalize_custom_variable_name(name)
    if name == "":
        return True
    if len(name) > 5:
        return False
    return _CUSTOM_VAR_RE.fullmatch(name) is not None
