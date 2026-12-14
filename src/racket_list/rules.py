from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

"""Builder validation rulebook.

Purpose:
- Define the authoritative grammar/policy for builder line validation,
  insertion checks, movement checks, and allowed-next-category hints.

Dependencies:
- Standard library only (`dataclasses`, `typing`).

Linked usage:
- Called by `src/main.py` during click-add, drag/drop, move, and code-view refresh.
- Used by tests in `tests/test_rules*.py`, `tests/test_list_constraints.py`,
  and variable-scoping tests.

Traceability:
- REQ-UI-FUNC-001..006 and REQ-UI-FUNC-028.
- REQ-CORE-POL-001/003/004 and REQ-CORE-FUNC-004/005/008.
"""


Category = str


_RANGE_PROGRESSIONS: dict[str, dict[int, set[Category]]] = {
    "first_rest": {
        2: {"number", "variable"},
        3: {"number", "variable"},
        4: {"number", "variable"},
    },
    "take": {
        2: {"number", "variable"},
        3: {"number", "variable"},
        4: {"number", "variable"},
        5: {"number", "variable"},
    },
    "sort": {
        2: {"number", "variable"},
        3: {"number", "variable"},
        4: {"number", "variable", "operator"},
        5: {"operator"},
    },
    "filter_map": {
        3: {"number", "variable"},
        4: {"number", "variable"},
        5: {"number", "variable"},
    },
    "fold": {
        4: {"number", "variable"},
        5: {"number", "variable"},
        6: {"number", "variable"},
    },
    "empty_predicate": {
        2: {"number", "variable"},
        3: {"number", "variable"},
        4: {"number", "variable"},
    },
    "cons": {
        3: {"number", "variable"},
        4: {"number", "variable"},
        5: {"number", "variable"},
    },
}


# Beginner-mode flag (UI can toggle this at runtime).
# - False: Racket behavior (lists may mix element types)
# - True: Beginner constraint (lists must be homogeneous by kind)
_BEGINNER_MODE_HOMOGENEOUS_LISTS: bool = False


def set_beginner_mode(enabled: bool) -> None:
    """Toggle homogeneous-list beginner mode for list validation checks.

    Traceability: REQ-CORE-POL-003/004.
    """

    global _BEGINNER_MODE_HOMOGENEOUS_LISTS
    _BEGINNER_MODE_HOMOGENEOUS_LISTS = bool(enabled)


def set_teaching_mode(enabled: bool) -> None:
    """Backward-compatible alias for beginner mode toggle."""

    set_beginner_mode(enabled)


@dataclass(frozen=True)
class ValidationResult:
    ok: bool
    expected_categories: set[Category]
    message: str = ""


# Categories that can commonly act as atomic values.
_ATOMIC_VALUE_CATEGORIES: set[Category] = {
    "variable",
    "number",
    "string",
    "bool_null",  # e.g. #t/#f and '()
}


def _value_kind_for_pill(pill: dict) -> str | None:
    """Return the normalized value-kind bucket for homogeneous-list checks."""

    if pill.get("category") == "number":
        return "number"
    if pill.get("category") == "string":
        return "string"
    if pill.get("category") == "bool_null":
        return "bool_null"
    if pill.get("category") == "variable":
        return "variable"
    if pill.get("category") == "keyword" and pill.get("label") == "list":
        return "list"
    return None


def _enforce_list_constraints(line: list[dict]) -> ValidationResult:
    """Enforce list max length and homogeneous element types.

    Applies to any (list ...) occurrence, including nested lists.
    """

    labels = [p.get("label") for p in line]
    if "list" not in labels:
        return ValidationResult(ok=True, expected_categories=set())

    # Only enforce the *last* list in the line; this matches how the UI/codegen
    # treats nested list: once a `list` appears after the head, following pills
    # belong to that nested list.
    list_idx = max(i for i, lbl in enumerate(labels) if lbl == "list")
    elements = line[list_idx + 1 :]

    # Special-case sort nested list tail: after comparator is chosen, it must be
    # the final token and should not count as a list element.
    if line and str(line[0].get("label") or "") == "sort":
        first_comparator_idx = next(
            (i for i, p in enumerate(elements) if str(p.get("category") or "") == "operator"),
            None,
        )
        if first_comparator_idx is not None:
            trailing_after_comparator = elements[first_comparator_idx + 1 :]
            if trailing_after_comparator:
                return ValidationResult(
                    ok=False,
                    expected_categories=set(),
                    message="Sort comparator must be the final token.",
                )
            elements = elements[:first_comparator_idx]

    if len(elements) > 7:
        return ValidationResult(ok=False, expected_categories=set(), message="Lists can contain up to 7 elements.")

    if _BEGINNER_MODE_HOMOGENEOUS_LISTS:
        kinds = [_value_kind_for_pill(p) for p in elements]
        kinds = [k for k in kinds if k is not None]
        if kinds and len(set(kinds)) > 1:
            return ValidationResult(ok=False, expected_categories=set(), message="Beginner mode: lists cannot mix element types.")

    return ValidationResult(ok=True, expected_categories=set())


def _is_atomic_value(pill: dict) -> bool:
    """Return True if the pill is a scalar value accepted in simple value slots."""

    cat = pill.get("category")
    if cat in {"variable", "number", "string", "bool_null"}:
        return True
    return False


def _parse_int_literal(text: str) -> int | None:
    """Parse strict integer literals used by beginner-mode range checks."""

    s = str(text or "").strip()
    if s in {"", "+", "-"}:
        return None
    if s[0] in {"+", "-"}:
        digits = s[1:]
    else:
        digits = s
    if not digits.isdigit():
        return None
    try:
        return int(s)
    except ValueError:
        return None


def _range_arg_count_with_int_literals(line: list[dict], range_idx: int) -> int:
    """Return number of contiguous integer literals following a range token."""

    count = 0
    for pill in line[range_idx + 1 :]:
        if str(pill.get("category") or "") != "number":
            break
        if _parse_int_literal(str(pill.get("label") or "")) is None:
            break
        count += 1
        if count >= 3:
            break
    return count


def _range_literal_args(line: list[dict], range_idx: int) -> list[int] | None:
    """Return contiguous literal range args (up to 3), or None if non-literal."""

    args: list[int] = []
    for pill in line[range_idx + 1 :]:
        if str(pill.get("category") or "") != "number":
            break
        parsed = _parse_int_literal(str(pill.get("label") or ""))
        if parsed is None:
            return None
        args.append(parsed)
        if len(args) >= 3:
            break
    return args


def _estimated_range_output_count_if_literal(line: list[dict], range_idx: int) -> int | None:
    """Estimate output count for a fully literal range call, otherwise None."""

    args = _range_literal_args(line, range_idx)
    if args is None:
        return None

    if not args:
        return None

    if len(args) == 1:
        start, end, step = 0, args[0], 1
    elif len(args) == 2:
        start, end, step = args[0], args[1], 1
    else:
        start, end, step = args[0], args[1], args[2]

    if step == 0:
        return -1

    try:
        return len(range(start, end, step))
    except ValueError:
        return None


def _enforce_beginner_mode_constraints(line: list[dict]) -> ValidationResult:
    """Apply beginner-mode-only constraints outside generic grammar checks."""

    if not _BEGINNER_MODE_HOMOGENEOUS_LISTS:
        return ValidationResult(ok=True, expected_categories=set())

    labels = [str(p.get("label") or "") for p in line]
    list_positions = [i for i, lbl in enumerate(labels) if lbl == "list"]
    if list_positions:
        first_list_idx = list_positions[0]
        if _is_beginner_nested_list_position(line, first_list_idx):
            return ValidationResult(
                ok=False,
                expected_categories=set(),
                message="Beginner mode: nested lists are not allowed.",
            )
        # A second list token means a list nested inside another list expression.
        if len(list_positions) > 1:
            return ValidationResult(
                ok=False,
                expected_categories=set(),
                message="Beginner mode: nested lists are not allowed.",
            )

    for idx, pill in enumerate(line):
        if str(pill.get("label") or "") != "range":
            continue

        arg_count = _range_arg_count_with_int_literals(line, idx)
        # Incomplete range arguments are handled by normal grammar flow.
        if arg_count == 0:
            continue

        literal_args = _range_literal_args(line, idx)
        if literal_args is not None and any(v < 0 for v in literal_args):
            return ValidationResult(
                ok=False,
                expected_categories=set(),
                message="Beginner mode: range does not allow negative start/end/step values.",
            )

        # For beginner-mode length enforcement, wait for explicit step input.
        # This avoids rejecting a temporary (range start end) prefix that may be
        # immediately completed as (range start end step) in a single bulk insert.
        if arg_count < 3:
            continue

        produced = _estimated_range_output_count_if_literal(line, idx)
        if produced == -1:
            return ValidationResult(
                ok=False,
                expected_categories=set(),
                message="Beginner mode: range step cannot be 0.",
            )
        if produced is not None and produced > 7:
            return ValidationResult(
                ok=False,
                expected_categories=set(),
                message="Beginner mode: range can generate up to 7 values.",
            )

    return ValidationResult(ok=True, expected_categories=set())


def _is_beginner_nested_list_position(line: list[dict], list_idx: int) -> bool:
    """Return True when a list token is used as a nested list in beginner mode.

    Beginner mode still allows list as a direct value expression starter
    (for example after `define <var>`). It rejects list when used as:
    - a list-source argument of another head form
    - a nested value inside an already-open list tail
    """

    if list_idx <= 0:
        return False

    prefix = line[:list_idx]
    prefix_labels = [str(p.get("label") or "") for p in prefix]
    if "list" in prefix_labels[1:]:
        return True

    return _expects_list_expression_next(prefix)


def _allowed_value_start_categories() -> set[Category]:
    """Categories that can start a value/expression.

    This is conservative and based on what pills exist in the UI today.
    """

    return {
        "variable",
        "number",
        "string",
        "bool_null",
        "keyword",  # list keyword (nested list expression)
        "function",
        "operator",
        "condition",
    }


def _allowed_list_expression_start_categories() -> set[Category]:
    """Categories that can begin a list expression in supported list-consuming slots."""

    return {
        "variable",  # list-valued variable
        "keyword",  # list
        "function",  # range
        "bool_null",  # '()
    }


def _is_supported_list_expression_start_pill(current_line: list[dict], pill: dict) -> bool:
    """Return True when a pill is a supported list-source starter.

    Supported starters are deliberately label-aware to avoid admitting any
    arbitrary function/bool-null pill in list-consuming slots.
    """

    cat = str(pill.get("category") or "")
    lbl = str(pill.get("label") or "")
    pill_id = str(pill.get("id") or "")
    lbl_l = lbl.lower()
    pill_id_l = pill_id.lower()
    if cat == "variable":
        return True
    if cat == "keyword":
        return lbl == "list" or pill_id == "kw-list"
    if cat == "function":
        if current_line:
            head_lbl = str(current_line[0].get("label") or "")
            head_id = str(current_line[0].get("id") or "")
            # Backward-compatible fold builder path: allow function starters
            # (e.g., map) in the fold list-source slot.
            if (
                (head_lbl in {"foldl", "foldr"} or head_lbl.startswith("func-fold") or head_id.startswith("func-fold"))
                and len(current_line) == 3
            ):
                return True

        if lbl_l == "range" or "range" in pill_id_l:
            return True
        # Keep existing nested-fold learning path valid:
        # (foldr/foldl ... (map fn (list ...)))
        if (lbl_l == "map" or "map" in lbl_l or "map" in pill_id_l) and current_line:
            if (
                head_lbl in {"foldl", "foldr"}
                or head_lbl.startswith("func-fold")
                or head_id.startswith("func-fold")
            ) and len(current_line) == 3:
                return True
        return False
    if cat == "bool_null":
        return lbl == "'()" or pill_id == "list-empty"
    return False


def _expects_list_expression_next(current_line: list[dict]) -> bool:
    """Return True when the next appended pill must start a list expression."""

    if not current_line:
        return False

    head = current_line[0]
    head_label = head.get("label")
    head_cat = head.get("category")
    head_id = str(head.get("id") or "")

    if head_label in {"first", "rest", "take", "sort"} and len(current_line) == 1:
        return True
    if head_label == "filter" and len(current_line) == 2:
        return True
    if head_label == "map" and len(current_line) == 2:
        return True
    if head_label == "cons" and len(current_line) == 2:
        return True
    if (head_label in {"foldl", "foldr"} or head_id.startswith("func-fold")) and len(current_line) == 3:
        return True
    if head_cat == "condition" and head_label == "empty?" and len(current_line) == 1:
        return True

    return False


def _is_fold_list_source_slot(current_line: list[dict]) -> bool:
    """Return True when the current builder position is fold list-source input.

    This keeps fold list-source behavior compatible with existing UI hooks.
    """

    if len(current_line) < 2:
        return False
    head_lbl = str(current_line[0].get("label") or "").lower()
    head_id = str(current_line[0].get("id") or "").lower()
    if head_lbl in {"foldl", "foldr"} or "fold" in head_lbl or head_id.startswith("func-fold"):
        return True
    # Structural fallback for hook-generated fold variants.
    if len(current_line) >= 3:
        second_cat = str(current_line[1].get("category") or "")
        third_cat = str(current_line[2].get("category") or "")
        return second_cat == "operator" and third_cat in {"number", "variable", "bool_null", "string"}
    return False


def _is_simple_operator_form(line: list[dict]) -> bool:
    """Return True if the tail of a line represents a simple 2-arg operator form.

    Supported shape: <op> <arg1> <arg2>
    Where args are atomic values (number/variable).

    This is a scoped teaching feature: we do not implement full expression nesting.
    """

    if len(line) != 3:
        return False
    head = line[0]
    if head.get("category") != "operator":
        return False
    return line[1].get("category") in {"number", "variable"} and line[2].get("category") in {"number", "variable"}


def _range_progression_allowed(current_len: int, transitions: dict[int, set[Category]]) -> set[Category]:
    """Return allowed categories for a range-backed progression by line length."""

    return transitions.get(current_len, set())


def _range_progression_by_key(key: str, current_len: int) -> set[Category]:
    """Lookup named range progression transitions by key."""

    return _range_progression_allowed(current_len, _RANGE_PROGRESSIONS[key])


def _nested_list_tail_allowed(
    current_line: list[dict],
    *,
    when_full: set[Category] | None = None,
    when_not_full: set[Category],
) -> set[Category]:
    """Return allowed categories for lines that already entered a nested list tail."""

    labels = [p.get("label") for p in current_line]
    if "list" not in labels[1:]:
        return set()
    list_idx = max(i for i, lbl in enumerate(labels) if lbl == "list")
    if len(current_line[list_idx + 1 :]) >= 7:
        return set() if when_full is None else set(when_full)
    return set(when_not_full)


def _allowed_map_callable_categories() -> set[Category]:
    """Allowed callable categories in map's function slot.

    In beginner mode, narrow this slot to safer categories that align with the
    student palette and common unary usage.
    """

    if _BEGINNER_MODE_HOMOGENEOUS_LISTS:
        return {"condition", "operator", "variable"}
    return {"function", "condition", "operator", "variable"}


def _allowed_fold_callable_categories() -> set[Category]:
    """Allowed callable categories in foldl/foldr combiner slot.

    In beginner mode, keep this stricter to avoid function-category pills that
    are frequently arity-incompatible at runtime.
    """

    if _BEGINNER_MODE_HOMOGENEOUS_LISTS:
        return {"operator", "variable"}
    return {"function", "operator", "variable"}


def _looks_like_function_define_prefix(line: list[dict]) -> bool:
    """Return True if the line is in the function-define shape after the initial `define`.

    Supported full shape (teaching scope):
      define <fname:variable> <param:variable> <body...>

    This is a pill-level approximation of Racket's (define (fname param) body).
    """

    if not line or line[0].get("label") != "define":
        return False
    if len(line) < 3:
        return False
    # Ambiguity: (define x y) could be a value define (x defined as y) or
    # a function define prefix (define (x y) ...).
    # To keep the builder usable, we treat `define + 2 variables` as a function
    # define prefix unless the 3rd pill is a terminal variable (e.g. preset `var-x`)
    # which is intended for value expressions.
    if line[1].get("category") != "variable" or line[2].get("category") != "variable":
        return False
    if bool(line[2].get("isTerminal")):
        return False
    return True


def allowed_next_categories(current_line: list[dict]) -> set[Category]:
    """Return the set of allowed next pill categories for the current line.

    This is the single source of truth used by:
    - drag/drop acceptance
    - click-to-add acceptance
    - the UI dot/stacked-dot hint system

    Notes:
    - This is a *category-level* grammar, not a full AST.
    - Enforces the generalized rulebook only for pills present in the UI.
    """

    if not current_line:
        # Start-of-line: allow starting a form/expression.
        # In practice, only some keyword pills are valid starters (e.g., define/list/display).
        # We keep this category-level API but treat keyword validation as label-aware in validate_append.
        # Variables are permitted at start-of-line, but are only valid once defined,
        # which is enforced at the program level (see validate_program).
        return {"keyword", "function", "operator", "condition", "number", "string", "bool_null", "variable"}

    head = current_line[0]
    head_label = head.get("label")
    head_id = str(head.get("id") or "")
    is_fold_head = head_label in {"foldr", "foldl"} or head_id == "func-fold"

    # ---- Nested list expression ----
    # The UI treats a `list` keyword that appears after the head symbol as
    # starting a nested `(list ...)` form (see codegen in `core.py`).
    # In that scenario, pills that follow belong to the nested list, even if
    # the outer head form would otherwise be "complete".
    labels = [p.get("label") for p in current_line]

    # Keep nested map construction inside foldl/foldr buildable step-by-step:
    # (foldr + 0 map <fn> list ...)
    if (
        len(current_line) == 4
        and (labels[0] in {"foldr", "foldl"} or str(current_line[0].get("id") or "") == "func-fold")
        and labels[3] == "map"
    ):
        return {"function", "condition", "operator", "variable"}

    if "list" in labels[1:]:
        # Enforce the list max-length at the hint level too: once the nested list
        # already has 7 elements, don't suggest adding more.
        list_idx = max(i for i, lbl in enumerate(labels) if lbl == "list")
        tail = current_line[list_idx + 1 :]

        # sort nested-list has a required trailing comparator in non-beginner mode.
        if head_label == "sort":
            first_comparator_idx = next(
                (i for i, p in enumerate(tail) if str(p.get("category") or "") == "operator"),
                None,
            )
            if first_comparator_idx is not None:
                # Comparator chosen; line is complete and should accept no more.
                return set()

            elements_count = len(tail)
            if elements_count >= 7:
                return {"operator"} if (not _BEGINNER_MODE_HOMOGENEOUS_LISTS) else set()

            allowed_in_list = {
                "variable",
                "number",
                "string",
                "bool_null",
                "keyword",  # allow nested list-in-list
            }
            if not _BEGINNER_MODE_HOMOGENEOUS_LISTS:
                allowed_in_list.add("operator")
            return allowed_in_list

        elements_count = len(tail)
        if elements_count >= 7:
            return set()
        allowed_in_list = {
            "variable",
            "number",
            "string",
            "bool_null",
            "keyword",  # allow nested list-in-list
        }
        return allowed_in_list

    # ---- Special forms ----
    if head_label == "define":
        # define -> variable -> value
        # define -> <fname:variable> -> <param:variable> -> <body>
        if len(current_line) == 1:
            return {"variable"}
        if len(current_line) == 2:
            # Ambiguity point: after `define <name>` this could be either
            # - a value definition: (define x <value...>)
            # - a simple function definition: (define (f a) <body...>)
            # Support both by allowing either a parameter (variable) or the
            # start of a value/expression.
            return _allowed_value_start_categories() | {"variable"}

        # If this looks like a function-define prefix, allow a body.
        # We keep body scope small: allow starting a value/expression, and
        # allow completing a simple operator form.
        if _looks_like_function_define_prefix(current_line):
            # After define fname param: require a body, but keep it scoped.
            if len(current_line) == 3:
                return _allowed_value_start_categories()
            started_body = current_line[3:]
            if started_body and started_body[0].get("category") == "operator":
                if len(started_body) == 1:
                    return {"number", "variable"}
                if len(started_body) == 2:
                    return {"number", "variable"}
            return set()

        # Otherwise this is a value-define; after a value begins we generally
        # consider the line complete. Exception: allow completing a simple
        # operator form as the value.
        started_value = current_line[2:]
        if started_value and started_value[0].get("category") == "operator":
            if len(started_value) == 1:
                return {"number", "variable"}
            if len(started_value) == 2:
                return {"number", "variable"}
        if started_value and started_value[0].get("label") == "range":
            # Allow value defines such as (define xs (range 0 10 2)) to be
            # built incrementally. Racket range supports 1..3 arguments.
            if len(started_value) in {1, 2, 3}:
                return {"number", "variable"}
        return set()

    if head_label == "display":
        if len(current_line) == 1:
            return _allowed_value_start_categories()
        # Allow (display (+ x 2)) as a simple operator form.
        started_value = current_line[1:]
        if started_value and started_value[0].get("category") == "operator":
            if len(started_value) == 1:
                return {"number", "variable"}
            if len(started_value) == 2:
                return {"number", "variable"}
        return set()

    # ---- list (variadic) ----
    if head_label == "list":
        # list can take 0..n arguments.
        # Suppress hint dots once the list reaches its max length.
        if len(current_line[1:]) >= 7:
            return set()
        return {
            "variable",
            "number",
            "string",
            "bool_null",
            "keyword",  # allow nested list expressions
        }

    # ---- function-like pills based on their label ----
    # (We use label-based rules because category alone is too coarse.)
    if head_label == "cons":
        # cons element list
        if len(current_line) == 1:
            return _allowed_value_start_categories()
        if len(current_line) == 2:
            return _allowed_list_expression_start_categories()
        if len(current_line) >= 3 and current_line[2].get("label") == "range":
            return _range_progression_by_key("cons", len(current_line))
        labels = [p.get("label") for p in current_line]
        if "list" in labels[1:]:
            list_idx = max(i for i, lbl in enumerate(labels) if lbl == "list")
            if len(current_line[list_idx + 1 :]) >= 7:
                return set()
            return {"variable", "number", "string", "bool_null", "keyword"}
        return set()

    if head_label in {"first", "rest"}:
        # first/rest require a list
        if len(current_line) == 1:
            return _allowed_list_expression_start_categories()
        if len(current_line) >= 2 and current_line[1].get("label") == "range":
            return _range_progression_by_key("first_rest", len(current_line))
        nested = _nested_list_tail_allowed(
            current_line,
            when_not_full=_allowed_list_expression_start_categories(),
        )
        if nested:
            return nested
        return set()

    if head_label == "range":
        if len(current_line) == 1:
            return {"number", "variable"}
        if len(current_line) == 2:
            return {"number", "variable"}
        if len(current_line) == 3:
            return {"number", "variable"}
        return set()

    if head_label == "take":
        if len(current_line) == 1:
            return _allowed_list_expression_start_categories()
        if len(current_line) >= 2 and current_line[1].get("label") == "range":
            return _range_progression_by_key("take", len(current_line))
        nested = _nested_list_tail_allowed(
            current_line,
            when_full={"number", "variable"},
            when_not_full={"variable", "number", "string", "bool_null", "keyword"},
        )
        if nested:
            return nested
        if len(current_line) == 2:
            return {"number", "variable"}
        return set()

    if head_label == "sort":
        if len(current_line) == 1:
            return _allowed_list_expression_start_categories()
        if len(current_line) >= 2 and current_line[1].get("label") == "range":
            return _range_progression_by_key("sort", len(current_line))
        if len(current_line) >= 2 and current_line[1].get("label") == "list":
            return {"number", "variable", "string", "bool_null", "keyword", "operator"}
        if len(current_line) == 2:
            return {"operator"}
        return set()

    if head_label == "filter":
        if len(current_line) == 1:
            return {"condition"}
        if len(current_line) == 2:
            return _allowed_list_expression_start_categories()
        if len(current_line) >= 3 and current_line[2].get("label") == "range":
            return _range_progression_by_key("filter_map", len(current_line))
        if len(current_line) >= 3 and current_line[2].get("label") == "map":
            if len(current_line) == 3:
                return _allowed_map_callable_categories()
            if len(current_line) == 4:
                return _allowed_list_expression_start_categories()
            if len(current_line) >= 5 and current_line[4].get("label") == "range":
                # Normalize to the same progression indices as a direct filter+range path.
                # Example: [filter pred map fn range] (len=5) corresponds to len=3 in filter_map.
                return _range_progression_by_key("filter_map", len(current_line) - 2)
            nested_map_source = _nested_list_tail_allowed(
                current_line[2:],
                when_not_full={"variable", "number", "string", "bool_null", "keyword"},
            )
            if nested_map_source:
                return nested_map_source
            return set()
        nested = _nested_list_tail_allowed(
            current_line,
            when_not_full=_allowed_list_expression_start_categories(),
        )
        if nested:
            return nested
        return set()

    if head_label == "map":
        if len(current_line) == 1:
            return _allowed_map_callable_categories()
        if len(current_line) == 2:
            return _allowed_list_expression_start_categories()
        if len(current_line) >= 3 and current_line[2].get("label") == "range":
            return _range_progression_by_key("filter_map", len(current_line))
        nested = _nested_list_tail_allowed(
            current_line,
            when_not_full={"variable", "number", "string", "bool_null", "keyword"},
        )
        if nested:
            return nested
        return set()

    # ---- user-defined function call (teaching scope) ----
    # Treat a variable at head position as a callable form with one argument.
    # Whether it is actually a function name is enforced at program-level.
    if head.get("category") == "variable":
        # Allow one argument (atomic value or list keyword for nested list).
        if len(current_line) == 1:
            return {
                "variable",
                "number",
                "string",
                "bool_null",
                "keyword",  # list
            }
        return set()

    if head.get("category") == "logic":
        if head_label in {"and", "or"}:
            if len(current_line) == 1:
                return _allowed_value_start_categories()
            if len(current_line) == 2:
                return _allowed_value_start_categories()
            return set()
        if head_label == "not":
            if len(current_line) == 1:
                return _allowed_value_start_categories()
            return set()

    if is_fold_head:
        # foldr/foldl function base list
        if len(current_line) == 1:
            return _allowed_fold_callable_categories()
        if len(current_line) == 2:
            return _allowed_value_start_categories()
        if len(current_line) == 3:
            return _allowed_list_expression_start_categories()
        if len(current_line) >= 4 and current_line[3].get("label") == "range":
            return _range_progression_by_key("fold", len(current_line))
        nested = _nested_list_tail_allowed(
            current_line,
            when_not_full={"variable", "number", "string", "bool_null", "keyword", "function", "operator", "condition"},
        )
        if nested:
            return nested
        return _allowed_value_start_categories()

    # ---- operators / predicates ----
    if head.get("category") == "operator":
        # arithmetic operator expects 2 atomic numeric values.
        # Scope: allow numbers and previously-defined variables.
        if len(current_line) == 1:
            return {"number", "variable"}
        if len(current_line) == 2:
            return {"number", "variable"}
        return set()

    if head.get("category") == "condition":
        # even?/odd? expect number; empty? expects list; logic ops support boolean/value args.
        if head_label in {"and", "or"}:
            if len(current_line) == 1:
                return _allowed_value_start_categories()
            if len(current_line) == 2:
                return _allowed_value_start_categories()
            return set()
        if head_label == "not":
            if len(current_line) == 1:
                return _allowed_value_start_categories()
            return set()
        if len(current_line) == 1:
            if head_label == "empty?":
                return {"bool_null", "variable", "keyword", "function"}
            return {"number", "variable", "string", "bool_null"}
        if head_label == "empty?" and len(current_line) >= 2 and current_line[1].get("label") == "range":
            return _range_progression_by_key("empty_predicate", len(current_line))
        return set()

    # Otherwise: default to no enforcement (conservative in UI).
    return set()


def validate_append(current_line: list[dict], pill_to_add: dict) -> ValidationResult:
    """Validate appending one pill to the current line under grammar constraints.

    Traceability: REQ-UI-FUNC-001..006 and REQ-CORE-FUNC-004/005/008.
    """

    # Enforce list constraints first so max-length errors are reported correctly
    # even when the grammar would otherwise consider the expression complete.
    constraints = _enforce_list_constraints(list(current_line) + [pill_to_add])
    if not constraints.ok:
        return constraints

    beginner_constraints = _enforce_beginner_mode_constraints(list(current_line) + [pill_to_add])
    if not beginner_constraints.ok:
        return beginner_constraints

    candidate_cat = pill_to_add.get("category")
    allowed = allowed_next_categories(current_line)

    # Special-case: allow logic pill at start-of-line even though hints exclude it.
    if not current_line and candidate_cat == "logic":
        return ValidationResult(ok=True, expected_categories=allowed | {"logic"})
    if not allowed:
        return ValidationResult(
            ok=False,
            expected_categories=set(),
            message="This expression is complete; start a new line for more.",
        )
    if candidate_cat in allowed:
        if _expects_list_expression_next(current_line):
            # Preserve fold builder compatibility where nested function sources
            # (notably map) are valid and already used by PR-safe E2E hooks.
            pill_id = str(pill_to_add.get("id") or "")
            if pill_id != "func-map" and not _is_fold_list_source_slot(current_line) and not _is_supported_list_expression_start_pill(current_line, pill_to_add):
                return ValidationResult(
                    ok=False,
                    expected_categories=allowed,
                    message="Expected a list source: variable, list, range, or '().",
                )

        # Extra refinement for keyword: only allow booleans or the list keyword when keyword is allowed.
        if candidate_cat == "keyword":
            lbl = pill_to_add.get("label")
            # Start-of-line keywords can include special forms like define/display/list.
            if not current_line and lbl in {"define", "display", "list"}:
                return ValidationResult(ok=True, expected_categories=allowed)
            # Allow nested `list` anywhere keyword is permitted (e.g., after a head form).
            if lbl == "list":
                return ValidationResult(ok=True, expected_categories=allowed)
            return ValidationResult(
                ok=False,
                expected_categories=allowed,
                message="Only 'list' is allowed here.",
            )
        return ValidationResult(ok=True, expected_categories=allowed)

    return ValidationResult(
        ok=False,
        expected_categories=allowed,
        message=f"Expected one of: {', '.join(sorted(allowed))}.",
    )


def validate_line(line: list[dict]) -> ValidationResult:
    """Validate a full line by walking it left-to-right.

    Returns ok=True if the entire sequence can be legally constructed via
    repeated append operations.
    """

    built: list[dict] = []
    for pill in line:
        res = validate_append(built, pill)
        if not res.ok:
            return res
        built.append(pill)

        # Enforce list constraints incrementally so that list-length violations
        # surface as list-specific errors (rather than the generic "expression complete").
        constraints = _enforce_list_constraints(built)
        if not constraints.ok:
            return constraints

        beginner_constraints = _enforce_beginner_mode_constraints(built)
        if not beginner_constraints.ok:
            return beginner_constraints

    enforced = _enforce_define_minimums(line)
    if not enforced.ok:
        return enforced

    return ValidationResult(ok=True, expected_categories=set())


def _enforce_define_minimums(line: list[dict]) -> ValidationResult:
    """Apply post-parse define-form minimum checks for complete-line validation."""

    if not line:
        return ValidationResult(ok=True, expected_categories=set())
    if line[0].get("label") != "define":
        return ValidationResult(ok=True, expected_categories=set())

    # If a function definition is started (define fname param ...), it must
    # include at least one body pill.
    if _looks_like_function_define_prefix(line) and len(line) == 3:
        # Ambiguous with (define x y) value-define; allow completion at 3.
        return ValidationResult(ok=True, expected_categories=set())

    return ValidationResult(ok=True, expected_categories=set())


def validate_program(all_lines: list[list[dict]]) -> ValidationResult:
    """Validate a full multi-line program.

    This enforces *line-level* rules via validate_line, and also enforces
    *cross-line* constraints such as "variables must be defined before use".

    Definition rule (MVP): a variable becomes defined when it appears as the
    second pill of a (define <var> <value...>) line.
    """

    defined_vars: set[str] = set()
    defined_funcs: set[str] = set()

    for line in all_lines:
        if not line:
            continue

        res = validate_line(line)
        if not res.ok:
            return res

        head = line[0]
        head_label = head.get("label")

        # Determine which symbols become defined by this line.
        defined_var_by_line: str | None = None
        defined_func_by_line: str | None = None
        func_param_by_line: str | None = None
        if head_label == "define" and len(line) >= 2 and line[1].get("category") == "variable":
            # Disambiguation rule:
            # - While the user is constructing a function definition pill-by-pill,
            #   `define <fname> <param>` should treat the 3rd pill as a *parameter
            #   being introduced* (not a variable-use), even before a body exists.
            # - Once there is a body (len >= 4), the line is a function definition.
            # - For value defines, `define <name> <value...>` remains valid.
            if _looks_like_function_define_prefix(line):
                # Always treat the 3rd pill as a parameter being introduced on
                # this line so the UI can build `(define (f x) ...)` incrementally
                # without triggering defined-before-use.
                func_param_by_line = str(line[2].get("label"))
                if len(line) >= 4:
                    defined_func_by_line = str(line[1].get("label"))
                else:
                    # Still ambiguous at this point; allow completion as either
                    # a value-define or a function-define.
                    defined_var_by_line = str(line[1].get("label"))
            else:
                defined_var_by_line = str(line[1].get("label"))

        # Higher-order built-ins: some arguments are function references.
        # - map/filter: 2nd argument is a function reference: (map f lst)
        # - foldr: 2nd argument is a function reference: (foldr f base lst)
        hof_func_arg_index: int | None = None
        if head.get("category") == "function" and head_label in {"map", "filter", "foldr", "foldl"}:
            hof_func_arg_index = 1

        hof_func_arg_name: str | None = None
        if hof_func_arg_index is not None and len(line) > hof_func_arg_index:
            hof_pill = line[hof_func_arg_index]
            # Allow built-in operators (e.g. '+') as foldr/map function args.
            if hof_pill.get("category") == "operator":
                hof_func_arg_name = None
            elif hof_pill.get("category") == "variable":
                hof_func_arg_name = str(hof_pill.get("label"))

        allowed_scoped_vars: set[str] = set(defined_vars)
        if func_param_by_line:
            allowed_scoped_vars.add(func_param_by_line)

        # Minimal nesting support: if this line contains a (map ...) form,
        # the callable slot immediately after `map` is a function reference
        # and must resolve against previously defined functions.
        nested_map_func_arg_indices: set[int] = set()
        for i, p in enumerate(line):
            if p.get("category") == "function" and p.get("label") == "map":
                arg_idx = i + 1
                if arg_idx < len(line) and line[arg_idx].get("category") == "variable":
                    nested_map_func_arg_indices.add(arg_idx)

        # Enforce defined-before-use for variables and user-defined function calls.
        for idx, pill in enumerate(line):
            if pill.get("category") != "variable":
                continue
            name = str(pill.get("label"))

            # Function name being defined on this line.
            if defined_func_by_line is not None and idx == 1:
                continue
            # Function parameter being defined on this line.
            if func_param_by_line is not None and idx == 2:
                continue
            # Variable being defined on this line.
            if defined_var_by_line is not None and idx == 1:
                continue

            # Special-case: higher-order built-ins refer to a function name.
            if hof_func_arg_name is not None and hof_func_arg_index is not None and idx == hof_func_arg_index and name == hof_func_arg_name:
                # If this line is itself defining that function (rare, but possible
                # in ambiguous in-progress states), allow it. Otherwise require it.
                if defined_func_by_line is not None and name == defined_func_by_line:
                    continue
                if name not in defined_funcs:
                    return ValidationResult(
                        ok=False,
                        expected_categories=set(),
                        message=f"Function '{name}' must be defined before use.",
                    )
                continue

            is_head_position = idx == 0
            if is_head_position and len(line) > 1:
                # Built-in function pills (e.g., map/filter/foldr) accept variable
                # arguments that may refer to user-defined functions.
                if head.get("category") in {"function", "condition", "operator"}:
                    # Otherwise treat this as a normal variable reference.
                    if name not in allowed_scoped_vars:
                        return ValidationResult(
                            ok=False,
                            expected_categories=set(),
                            message=f"Variable '{name}' must be defined before use.",
                        )
                    continue

                # A head variable is treated as a user-defined function call.
                # It must have been previously defined as a function.
                if name not in defined_funcs:
                    return ValidationResult(
                        ok=False,
                        expected_categories=set(),
                        message=f"Function '{name}' must be defined before use.",
                    )
                continue

            # Non-head variables must be defined (or be the function param in scope).
            if idx in nested_map_func_arg_indices:
                if name not in defined_funcs:
                    return ValidationResult(
                        ok=False,
                        expected_categories=set(),
                        message=f"Function '{name}' must be defined before use.",
                    )
                continue

            if name not in allowed_scoped_vars:
                return ValidationResult(
                    ok=False,
                    expected_categories=set(),
                    message=f"Variable '{name}' must be defined before use.",
                )

        if defined_var_by_line:
            defined_vars.add(defined_var_by_line)
        if defined_func_by_line:
            defined_funcs.add(defined_func_by_line)

    return ValidationResult(ok=True, expected_categories=set())


def validate_insert_at(current_line: list[dict], pill_to_insert: dict, index: int) -> ValidationResult:
    """Validate inserting a pill at a given index within a line.

    This is used for mid-line drops and also enables safe drag-to-reorder
    (remove + insert).
    """

    if index < 0 or index > len(current_line):
        return ValidationResult(ok=False, expected_categories=set(), message="Invalid insertion position.")

    candidate = list(current_line)
    candidate.insert(index, pill_to_insert)
    return validate_line(candidate)


def validate_move(current_line: list[dict], from_index: int, to_index: int) -> ValidationResult:
    """Validate moving a pill within the same line."""

    if from_index < 0 or from_index >= len(current_line):
        return ValidationResult(ok=False, expected_categories=set(), message="Invalid move source.")
    if to_index < 0 or to_index > len(current_line):
        return ValidationResult(ok=False, expected_categories=set(), message="Invalid move destination.")

    candidate = list(current_line)
    pill = candidate.pop(from_index)
    # When removing an earlier element, the target index shifts left.
    adjusted_to = to_index - 1 if to_index > from_index else to_index
    candidate.insert(adjusted_to, pill)
    return validate_line(candidate)


# ---- Optional future rules (commented out) ----
# def allowed_next_categories_for_foldl(...):
#     pass
