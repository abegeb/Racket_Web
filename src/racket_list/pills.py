"""Pill catalog.

This keeps the JSON-like pill definitions out of `src/main.py`.

IMPORTANT: Treat these as *templates*.
- Palette rendering must not mutate these dictionaries directly.
- Builder instances should copy and add `instance_id`.

Dependencies:
- Pure data module (no runtime dependencies).

Linked usage:
- Imported by `src/main.py` for palette rendering and builder insertion templates.
- Interpreted by `racket_list.rules` and `racket_list.core` through labels/categories.

Traceability:
- REQ-UI-FUNC-002/003: category model and option pills.
- REQ-UI-FUNC-001/006/007: drag/drop and click-add entry points rely on this catalog.
"""

from __future__ import annotations

from racket_list.constants import (
    CAT_BOOL_NULL,
    CAT_CONDITION,
    CAT_FUNCTION,
    CAT_KEYWORD,
    CAT_LOGIC,
    CAT_NUMBER,
    CAT_OPERATOR,
    CAT_STRING,
    CAT_VARIABLE,
)

PILLS: list[dict] = [
    # Keywords
    {"id": "kw-define", "label": "define", "category": CAT_KEYWORD, "expects": [CAT_VARIABLE, None], "isTerminal": False},
    {"id": "kw-list", "label": "list", "category": CAT_KEYWORD, "expects": None, "isTerminal": False},  # Accepts variable number of args
    {"id": "kw-display", "label": "display", "category": CAT_KEYWORD, "expects": [None], "isTerminal": True},

    # Boolean & Null
    {"id": "bool-true", "label": "#t", "category": CAT_BOOL_NULL, "isTerminal": True},
    {"id": "bool-false", "label": "#f", "category": CAT_BOOL_NULL, "isTerminal": True},

    # Functions (list ops + transforms)
    {"id": "func-range", "label": "range", "category": CAT_FUNCTION, "expects": [CAT_NUMBER, CAT_NUMBER], "isTerminal": False},
    {"id": "func-take", "label": "take", "category": CAT_FUNCTION, "expects": [None, CAT_NUMBER], "isTerminal": False},
    {"id": "func-sort", "label": "sort", "category": CAT_FUNCTION, "expects": [None, CAT_OPERATOR], "isTerminal": False},
    {"id": "func-cons", "label": "cons", "category": CAT_FUNCTION, "expects": [None, None], "isTerminal": False},
    {"id": "func-rest", "label": "rest", "category": CAT_FUNCTION, "expects": [None], "isTerminal": False},
    {"id": "func-first", "label": "first", "category": CAT_FUNCTION, "expects": [None], "isTerminal": False},
    {"id": "func-filter", "label": "filter", "category": CAT_FUNCTION, "expects": [CAT_CONDITION, None], "isTerminal": False},
    {"id": "func-map", "label": "map", "category": CAT_FUNCTION, "expects": [None, None], "isTerminal": False},
    {"id": "func-fold", "label": "foldl", "category": CAT_FUNCTION, "expects": [None, None, None], "isTerminal": False, "dropdown_options": ["foldl", "foldr"]},

    # Operators
    {
        "id": "op-plus",
        "label": "+",
        "category": CAT_OPERATOR,
        "expects": [None, None],
        "isTerminal": False,
        "dropdown_options": ["+", "-", "*", "/", "mod"],
    },
    {
        "id": "op-eq",
        "label": "=",
        "category": CAT_OPERATOR,
        "expects": [None, None],
        "isTerminal": True,
        "dropdown_options": ["=", "<", ">", "<=", ">="],
    },

    # Conditions / Predicates
    {
        "id": "logic-bool",
        "label": "Logic",
        "category": CAT_LOGIC,
        "expects": [None, None],
        "isTerminal": True,
        "dropdown_options": ["and", "or", "not"],
    },
    {
        "id": "cond-even",
        "label": "even?",
        "category": CAT_CONDITION,
        "expects": [None],
        "isTerminal": True,
        "dropdown_options": ["even?", "odd?"],
    },
    {"id": "cond-empty", "label": "empty?", "category": CAT_CONDITION, "expects": [None], "isTerminal": True},
    {
        "id": "cond-type",
        "label": "number?",
        "category": CAT_CONDITION,
        "expects": [None],
        "isTerminal": True,
        "dropdown_options": ["number?", "integer?", "positive?", "negative?", "string?"],
    },

    # Variables
    {"id": "var-item", "label": "item", "category": CAT_VARIABLE, "isTerminal": False},
    {"id": "var-x", "label": "x", "category": CAT_VARIABLE, "isTerminal": False},
    {"id": "var-custom", "label": "var", "category": CAT_VARIABLE, "isTerminal": False},

    # Literals
    {"id": "num-0", "label": "0", "category": CAT_NUMBER, "isTerminal": True},
    {"id": "num-1", "label": "1", "category": CAT_NUMBER, "isTerminal": True},
    {"id": "num-custom", "label": "num", "category": CAT_NUMBER, "isTerminal": True},
    {"id": "str-hello", "label": '"hello"', "category": CAT_STRING, "isTerminal": True},
    {"id": "str-custom", "label": "text", "category": CAT_STRING, "isTerminal": True},
    {"id": "list-empty", "label": "'()", "category": CAT_BOOL_NULL, "isTerminal": True},

]
