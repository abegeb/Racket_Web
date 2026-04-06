# AI Troubleshooting

Title: AI Troubleshooting
Version: 2.6.1
Status: Baseline
Owner: GitHub Copilot (co-owned/reviewed by Suharda Silva & Gebrekidan Berhe) - a mix of GPT, Claude, and Gemini models.
Last updated: 2026-04-05
Summary:
Quick triage for common issues across runtime and builds.

## Version/source mismatch (first triage step)
- Symptom: generated code uses unsupported or outdated Flet API parameters.
- Checks:
  - Confirm Python/Flet/Playwright versions in `pyproject.toml`.
  - Confirm intended Racket-list semantics in `userdocs/reference/racket_list_reference/README.md` and `userdocs/reference/racket_list_reference/Racket_List_Compatibility_Report.md`.
  - Validate UI API signatures against official Flet docs for the pinned project version.
- Fix:
  - Regenerate/update changes using the pinned versions.
  - Replace deprecated/removed Flet syntax with the version-correct API.
  - Add doc note if project constraints intentionally diverge from upstream defaults.

## Drag-and-drop issues
- Symptom: pills not highlighting or inserting.
- Checks: instance_id generation, `active_drag_target_*` refs, `render_expression_lines_ui()` refresh.
- Fix: ensure `on_will_accept` and `on_leave` reset highlight and re-render.

## Code view not updating
- Symptom: no changes in code pane.
- Checks: `update_code_view()` called after state changes; `page.code_view_text` exists.
- Fix: call `_refresh_builder_ui()` after mutations (centralizes `render_expression_lines_ui()`, `update_code_view()`, and `page.update()`).

## Syntax check confusion
- Parentheses imbalance: use `check_syntax_action_local`.
- OneCompiler: this is a real network call; failures can be connectivity, timeout, or API-side.

## UV/Flet gotchas
- Build tools missing: run `uv sync` to bring dev extras.
- Web base-url incorrect: ensure `--base-url "/<repo-name>/"` for GitHub Pages (e.g., "/Racket-List/").
- Stale artifacts: clean `build/` if needed; rebuild.

## When stuck
- Re-run using:
```cmd
uv run flet run
```
- Capture error prints and update this doc with findings.

Related docs:
- [Tech Troubleshooting](../technical/Tech_Troubleshooting.md)
- [AI Understanding](AI_understand.md)
- [Document Registry](../Document_Registry.md)

Changelog:
- 2.6.1 (2026-04-05): Add first-step triage for version/source mismatches and explicit Flet API verification against pinned project versions.
- 1.0.2 (2026-01-04): Prefer `_refresh_builder_ui()` for consistent refresh behavior.
- 1.0.1 (2025-12-21): Clarified OneCompiler failures as real network/API issues (not a simulation).
- 1.0.0 (2025-09-27): Baseline after review.
- 0.1.1 (2025-09-27): Added Related docs and Changelog sections.
- 0.1.0 (2025-09-27): Initial draft.

