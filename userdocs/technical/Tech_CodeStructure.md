# Tech Code Structure

Title: Tech Code Structure
Version: 2.8.2
Status: Baseline
Owner: Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models).
Last updated: 2026-04-06
Summary:
Repo layout and key modules, with responsibilities and extension guidance.

## Layout (selected)
- `pyproject.toml` - deps, Flet config, UV settings
- `src/main.py` - Flet app logic
- `src/racket_list/rules.py` - grammar + program validation (single source of truth)
- `src/racket_list/pills.py` - pill catalog (`PILLS`) templates
- `src/racket_list/constants.py` - shared category/label constants reused by pills and code generation
- `src/racket_list/config.py` - centralized runtime configuration (e.g., OneCompiler settings)
- `src/racket_list/custom_inputs.py` - normalization/validation helpers for custom number/string/variable pills
- `src/racket_list/examples_loader.py` - examples catalog parsing, code-text-to-pills mapping, and catalog validation helpers
- `src/racket_list/bracket_overlay.py` - code-view-driven bracket pair/span extraction and overlay color conflict resolution for expression-line top bars
- `src/racket_list/visual_engine.py` - run animation renderer with cooperative async execution (`run_visual_simulation_async`) and sync compatibility wrapper (`run_visual_simulation`)
- `src/examples/` - teacher-authored examples files (`*.xml`) used by the in-app loader and CI/build validation
- `src/examples/README.md` - examples authoring/editing guide (doc/example tag constraints, validation workflow, and release checks)
- `docs/` - web build output
- `build/` - platform build scaffolding
- `userdocs/` - documentation hub

## main.py structure highlights
- Constants: `PILL_COLORS`
- Imports:
	- `PILLS` from `racket_list.pills`
	- OneCompiler settings from `racket_list.config`
	- Rulebook functions from `racket_list.rules`
- State: `expression_lines`, refs for highlights, `page_mode`
- UI builders: `build_palette()`, `build_main_content()`, appbar
- Rendering: `render_expression_lines_ui()`
- Bracket overlays: `render_expression_lines_ui()` consumes `compute_line_bracket_bars(...)` from `racket_list.bracket_overlay` to render non-interactive top-line overlays aligned to generated code parentheses
- UI refresh helper: `_refresh_builder_ui()` (preferred way to refresh builder + code view)
- Actions: add/remove lines/pills, drag/drop handlers
- Test-only E2E hook: deterministic HTTP actions (`/e2e/state`, `/e2e/apply`) with action-dispatch handlers
- Code gen: `generate_racket_code_for_line()`, `generate_racket_code()`
- Syntax: `check_syntax_action_local()`, `check_syntax_action_onecompiler()`
- Run-sequence controller orchestration: media-control handlers (`play/pause`, `back`, `next`, `replay`) coordinate shared render entry points (`_render_sequence_event`, `_render_sequence_preview`) and cooperative invalidation via render epoch.
- Run controller state contract: `animation_controls` tracks playback/render flags and selected index semantics; this state shape is treated as a deterministic control contract.

## List-expression interoperability touchpoints
- `src/racket_list/rules.py`
	- Owns grammar decisions for list-consuming forms.
	- Must treat `list`, `range`, and `'()` as valid list-expression sources where applicable.
	- Must keep max-7 list constraints scoped to explicit inline `(list ...)` construction.
- `src/racket_list/core.py`
	- Owns expression serialization and nested-form emission.
	- Uses helper formatter strategy functions for nested `list`/`range`/`map`/`take`/`sort` emission.
	- Must preserve nested list-producing expressions (not only nested `list` token patterns).
- `src/racket_list/run_mode.py`
	- Owns run eligibility and trace-step preparation.
	- Provides sequence-state helpers (`create_sequence_state`, `reset_sequence_playback_flags`) used by UI orchestration.
	- Provides play-start index policy helper (`resolve_play_start_index`) used to enforce event-end advance/wrap semantics.
	- Provides animation preparation helpers (`build_animation_steps`, `bundle_animation_steps`) consumed by run rendering paths.
	- Run gate list-definition checks must recognize define values from `list`, `range`, and `'()`.
- `src/main.py`
	- Hosts UI run button flow and mode transitions.
	- Should rely on run-mode helpers for list-expression eligibility checks instead of local duplicated logic.

## Conventions
- Add new pills by extending `racket_list.pills.PILLS` with consistent categories and colors.
- Keep code generation simple and readable; add unit-like checks where feasible.

Related docs:
- [Tech Architecture](Tech_Architecture.md)
- [AI Code Map](../ai/AI_Code_Map.md)
- [Document Registry](../Document_Registry.md)

Changelog:
- 2.8.2 (2026-04-06): Add `visual_engine.py` async renderer ownership notes and sync-wrapper compatibility contract.
- 2.8.1 (2026-04-06): Add `bracket_overlay.py` module ownership and document expression-line overlay integration path in `main.py` rendering highlights.
- 2.8.0 (2026-04-05): Add run-sequence controller ownership notes in `main.py` highlights and expand `run_mode.py` responsibility mapping for playback policy and animation preparation helpers.
- 2.7.2 (2026-04-05): Add `src/examples/README.md` to module/folder responsibilities for examples authoring/editing and validation workflow guidance.
- 2.7.1 (2026-04-05): Add examples catalog module/folder responsibilities (`examples_loader.py`, `src/examples/*.xml`) and note code-text-to-pills validation flow.
- 2.6.2 (2026-04-04): Add shared constants module, E2E action-dispatch hook notes, core formatter-strategy responsibility, and run-sequence state helper ownership.
- 2.6.0 (2026-03-31): Add list-expression interoperability module responsibilities and run-gate/codegen/validation touchpoint guidance.
- 1.1.2 (2026-01-04): Document `_refresh_builder_ui()` as the preferred refresh helper.
- 1.1.1 (2025-12-22): Add `custom_inputs.py` to module map.
- 1.1.0 (2025-12-21): Update module map for milestone refactor: move `PILLS` and OneCompiler config out of `main.py`.
- 1.0.0 (2025-09-27): Baseline after review.
- 0.1.1 (2025-09-27): Added Related docs and Changelog sections.
- 0.1.0 (2025-09-27): Initial draft.



