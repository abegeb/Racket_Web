# Testing Status Log

Title: Testing Status Log
Version: 2.6.0
Status: Baseline
Owner: Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models).
Last updated: 2026-04-03
Summary:
Chronological log of testing capability milestones and coverage expansion.

 2025-09-28: Phase 0 implemented
  - Extracted pure helpers into `src/racket_list/core.py`.
  - Updated `src/main.py` to use these helpers.
  - Added testing documentation (TEST_PLAN.md, GETTING_STARTED.md).

 2025-12-03: Phase 1 - initial expansion
  - Added unit test for `(define x (list 0 1))` and `(map even? x)` code generation.

 2025-12-03: Live OneCompiler integration
    - Added `tests/test_onecompiler_live.py` to exercise the real OneCompiler API over the network (with connectivity-based skipping).
    - Registered `onecompiler` pytest marker in `pyproject.toml` and documented live tests in `GETTING_STARTED.md` and Tech Test Plan.

 2025-12-21: Phase 1 - list functions expansion
    - Added unit codegen tests for `foldr`, `cons`, `first`, `rest` in `tests/test_core.py`.
    - Expanded live OneCompiler tests to include optional stdout assertions for `map`, plus new output assertions for `filter`, `foldr`, `cons/first/rest` in `tests/test_onecompiler_live.py`.

2025-12-21: Phase 2 - grammar enforcement (UI)
   - Added a pure rules engine in `src/racket_list/rules.py` to define allowed next-pill categories.
   - Updated `src/main.py` to:
      - enforce grammar rules on drop (with SnackBar feedback)
      - show stacked colored hint dots based on allowed categories
   - Added `tests/test_rules.py` for non-UI regression coverage of the rules engine.


