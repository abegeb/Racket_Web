"""RacketList package exports.

Purpose:
- Provide stable imports for pure helper functions used by UI and tests.

Dependencies:
- Re-exports from `racket_list.core` only.

Traceability:
- REQ-CORE-FUNC-001 / REQ-CORE-FUNC-002: code generation and check output helpers.
"""

# Compile-time project version used by the UI release badge.
__version__ = "3.5.1"

from .core import (
    generate_racket_code_for_line,
    generate_racket_code,
    extract_error_line_index,
    beautify_stdout,
    simplify_error_output,
    format_onecompiler_for_display,
    env_truthy,
)

__all__ = [
    "__version__",
    "generate_racket_code_for_line",
    "generate_racket_code",
    "extract_error_line_index",
    "beautify_stdout",
    "simplify_error_output",
    "format_onecompiler_for_display",
    "env_truthy",
]