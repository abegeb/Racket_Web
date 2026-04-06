# AI Code Map

Title: AI Code Map
Version: 2.6.0
Status: Baseline
Owner: GitHub Copilot (co-owned/reviewed by Suharda Silva & Gebrekidan Berhe) - a mix of GPT, Claude, and Gemini models.
Last updated: 2026-04-03
Summary:
Orientation for key files and flows to accelerate safe changes.

## Key files
- `src/main.py` - app entry + UI glue
  - Colors (`PILL_COLORS`)
  - Drag-and-drop handlers: `on_accept_pill_to_line`, `on_accept_pill_onto_pill`, `on_will_accept_*`, `on_leave_*`
  - Palette double-click append: `_on_palette_pill_click` -> `_try_append_palette_pill_to_last_line`
  - Code generation: `generate_racket_code_for_line`, `generate_racket_code`
  - Syntax checks: `check_syntax_action_local`, `check_syntax_action_onecompiler`
  - Layout/render: `render_expression_lines_ui`, `build_main_content`, `set_mode` (rebuilds UI; re-syncs Code View from `expression_lines` after mode change)
- `src/racket_list/pills.py` - pill catalog templates (`PILLS`)
- `src/racket_list/rules.py` - grammar + program validation (single source of truth)
- `src/racket_list/config.py` - centralized config (OneCompiler URL/ID/timeout via env vars)
- `pyproject.toml` - dependencies and Flet config

## Extension points
- Add new pills to `racket_list.pills.PILLS` with `expects`, `category`, `isTerminal`, optional `dropdown_options`.
- Add more local syntax rules in `check_syntax_action_local`.
- Wire real API in `check_syntax_action_onecompiler` if needed (respecting policy on network calls).
- Update colors in `PILL_COLORS`.

## Known constraints
- Current OneCompiler integration is simulated.
- Code generation assumes simple linear expressions; nested structures are partially handled.

## Safety checklist for edits
- Run locally via UV before committing.
- Keep UV-only commands in docs.
- Update relevant docs and bump versions.

Related docs:
- [AI Understanding](AI_understand.md)
- [Tech Code Structure](../technical/Tech_CodeStructure.md)
- [Document Registry](../Document_Registry.md)

Changelog:
- 1.1.2 (2026-01-11): Document palette double-click append entry point.
- 1.1.1 (2026-01-11): Note Code View persistence across mode switches.
- 1.1.0 (2025-12-21): Update module map after milestone refactor (`pills.py`, `rules.py`, `config.py`).
- 1.0.0 (2025-09-27): Baseline after review.
- 0.1.1 (2025-09-27): Added Related docs and Changelog sections.
- 0.1.0 (2025-09-27): Initial draft.



