# Tech Messages (UI Copy Reference)

Title: Tech Messages (UI Copy Reference)
Version: 2.7.0
Status: Draft
Owner: Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models).
Last updated: 2026-04-03
Summary:
Reference for user-facing strings and sentinel values used by the app UI.

Source of truth:
- `src/racket_list/messages.py`

## Evaluation/Status

### `EVAL_STATUS_EMPTY_BUILDER`
- Value: `Nothing to evaluate yet. Add some pills, then try again.`
- Used for: Showing a friendly warning/info when a user triggers evaluation with an empty builder.

### `RUN_MODE_NEEDS_RESULT_AND_LIST`
- Value: `Run mode requires a successful evaluation (look for 'Result:') and an expression with supported list animation output (for example range, map/filter/fold, sort/take, cons, first/rest, or empty?).`
- Used for: Explaining why clicking Run did not enter Run mode.

## OneCompiler integration

### `ONECOMPILER_NO_OUTPUT_SENTINEL`
- Value: `// OneCompiler: No output`
- Used for: A sentinel string passed through evaluation formatting so `format_onecompiler_for_display(...)` can render the multi-line "no output" guidance without duplicating `Result:` or success status.

## Notes
- Keep this document aligned with `src/racket_list/messages.py`.
- If you add new constants, update this page and bump its version.

## How to update
1. Add/update constants in `src/racket_list/messages.py`.
2. Update this document with the new/changed entries.
3. Bump this document version and add a Changelog entry.
4. Update `userdocs/Document_Registry.md` (version + the row for this doc if its version changed).
5. If the change impacts behavior/acceptance criteria, update the relevant story in `userdocs/business/BA_UserStories.md`.

- 2.6.0 (2026-03-31): Update Run-mode warning copy to capability-based animation eligibility wording.
- 2.5.0 (2026-03-28): Baseline release alignment. Unified project package and userdocs to v2.5.0.
- 1.0.1 (2026-01-11): Add update checklist and per-doc changelog section.



