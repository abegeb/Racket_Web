"""Centralized user-facing UI strings.

Purpose:
- Keep UX copy in one place for consistency, traceability, and future localization.

Linked usage:
- Imported by `src/main.py` and `racket_list.core` formatting adapters.

Traceability:
- REQ-UI-FUNC-016..019: readable, consistent, high-contrast status copy.
- REQ-UI-FUNC-027: persistent Evaluation/Status messaging across mode switches.
"""

# Evaluation/Status strings
EVAL_STATUS_EMPTY_BUILDER = "Nothing to evaluate yet. Add some pills, then try again."

RUN_MODE_NEEDS_RESULT_AND_LIST = (
    "Run mode requires a successful evaluation (look for 'Result:') "
    "and an expression with supported list animation output (for example range, map/filter/fold, sort/take, cons, first/rest, or empty?)."
)

# OneCompiler no-output sentinel.
# This must match the sentinel check used by `format_onecompiler_for_display(...)`.
ONECOMPILER_NO_OUTPUT_SENTINEL = "// OneCompiler: No output"
