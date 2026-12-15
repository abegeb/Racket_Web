# Tech Architecture

Title: Tech Architecture
Version: 2.8.2
Status: Baseline
Owner: Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models).
Last updated: 2026-04-06
Summary:
Overview of the app architecture, state, and primary flows.

## Overview
- Flet app entry point: `src/main.py`.
- Core rulebook: `src/racket_list/rules.py` (grammar + program-level validation).
- Pill catalog: `src/racket_list/pills.py`.
- Examples catalog/parser: `src/racket_list/examples_loader.py` (code-text examples to builder-pill lines).
- Runtime configuration: `src/racket_list/config.py`.
- Shared constants: `src/racket_list/constants.py`.
- State: `expression_lines` (list of lines, each a list of pill specs), `page_mode`, highlight refs.
- Rendering: `render_expression_lines_ui()` builds line UIs and highlights.
- Expression bracket overlays: computed from generated code-view parentheses and rendered as a separate non-interactive top overlay layer so drag/drop/select hitboxes remain unchanged.
- Actions: add/remove lines, remove pill, drag/drop handlers, syntax check, clear, mode switch.

## Rulebook (grammar enforcement)
- `src/racket_list/rules.py` is the single source of truth for allowed next-pill categories.
- `src/main.py` uses `validate_append()` for drop acceptance and `allowed_next_categories()` to render hint dots.
- Program-level variable checks in `validate_program()` enforce function-reference slots for higher-order callables, including nested `(map ...)` callable positions used inside `filter`/`map`/`fold` flows.
- Nested list: when a `list` keyword appears after the head symbol, it is treated as starting a nested `(list ...)` form;
	subsequent pills are interpreted as list arguments until the line ends.
- Mode-gated `sort` comparator after nested list:
	- Beginer mode OFF: after nested list arguments in a `sort` flow, operator category is allowed so comparator pills (for example `<`) can be appended.
	- Beginer mode ON: that comparator position remains disallowed to preserve beginner constraints.

## Data model
- Pill spec: `{ id, label, category, expects?, isTerminal?, dropdown_options?, instance_id? }`.
- Categories drive colors and next-expected hints.

Pill templates vs instances:
- `racket_list.pills.PILLS` contains template dictionaries used by the palette.
- Builder instances are created by copying templates and assigning `instance_id`.

## Flows
- Drag to line: `on_accept_pill_to_line()` appends; builder-source removes from origin.
- Drag to pill: `on_accept_pill_onto_pill()` inserts at index.
- Palette double-click: palette pill click handler detects a double-click and attempts to append to the end of the last builder line, gated by the same program validation.
- Examples loader UI: Edit mode exposes a bottom-right launcher with a floating two-column popup (grouped flat list on the left + preview panel on the right) and import action.
- Examples import policy: import replaces builder content, auto-switches beginner mode OFF, validates mapped lines via `validate_program`, and refreshes builder+Code View.
- Examples authoring/validation: source files under `src/examples/*.xml` contain doc metadata + example code text lines; parser supports one paired doc block OR one self-closing doc declaration per file, enforces single-doc cardinality, requires paired `<example>...</example>` tags, and requires paired doc mode to fully wrap examples through `</doc>`.
- Post-mutation refresh: use `_refresh_builder_ui()` to ensure builder UI + code view update immediately.
- E2E action dispatch: test-only `POST /e2e/apply` uses a handler registry and shared mutation transaction helper to restore prior `expression_lines` on validation failures.
- E2E examples contract: `POST /e2e/apply` action `import_example` imports by key or group/example reference for deterministic automation.
- Code gen: `generate_racket_code_for_line()` and `generate_racket_code()`.
- Define single-literal path includes `bool_null` literals, so empty-list define forms preserve `(define x '())` instead of wrapping into a quoted list.
- Mode switching: `set_mode()` rebuilds the page content, then re-syncs Code View from `expression_lines` so Code View never resets/stales across Edit/Run toggles.
- Evaluation/Status persistence: `eval_display_state` stores the latest message/level so Evaluation/Status is restored after Edit/Run UI rebuilds.
- Toolbar branding: appbar renders a top-left logo from assets (`icon_web.png` -> `icon.png` -> `favicon.png`) with runtime-compatible image-fit fallbacks.
- Presentation zoom control: appbar includes a one-click zoom control (left of Beginner toggle) on native desktop runs only; web builds hide the in-app zoom control and rely on browser-native zoom controls.
- Release badge: the current project version is displayed at the bottom-right of the Evaluation/Status panel and resolved from package constant `racket_list.__version__` (kept in sync with `pyproject.toml` by test).
- Startup zoom policy: startup checks `RACKETLIST_STARTUP_ZOOM` first; otherwise best-effort external-display detection can default to `125%` (when `RACKETLIST_AUTO_ZOOM_PROJECTOR` is enabled), falling back safely to `100%`; in-app zoom behavior is runtime-scoped:
	- Desktop/native runtime uses in-app native-style fit zoom.
	- Web runtimes do not expose in-app zoom and rely on browser-native zoom controls.
- Run visual pipeline: trace events are transformed by `build_animation_steps(...)`, grouped via `bundle_animation_steps(...)`, then normalized by `bundles_to_legacy_steps(...)` before rendering in `racket_list.visual_engine`.
- Map renderer unification: `map` now renders through a single scan-and-transform path for all callable types; predicate outputs are shown as `#t`/`#f` in-place instead of using a separate predicate-only layout.
- Trace list token normalization: adapter parsing reconstructs fragmented Racket list tokens (for example `"'(0" ... `"6)"`) into clean list values for animation fidelity.
- Edge-case animation unification: when a valid run yields no mapped legacy steps, the run handler synthesizes a `display` step from evaluation output so direct list evaluation uses the same animation path as `display` while preserving raw quote style.
- Run-sequence control state machine: `animation_controls` tracks `playing`, `rendering`, `paused`, `paused_at_event_end`, `render_epoch`, and `resize_epoch` for deterministic media-control behavior.
- Run-sequence state initialization/reset is centralized through `racket_list.run_mode` helpers (`create_sequence_state`, `reset_sequence_playback_flags`) to avoid local state-shape drift.
- Render-entry unification: run entry, autoplay, back/next, replay, and resize rerenders all flow through a shared event renderer (`_render_sequence_event`) so event-end auto-pause signaling (including glow) is consistent across paths.
- Event-end playback policy: pressing Play after event-end advances to the next event and wraps to index `0` from the last event; mid-event pause resumes the same event.
- Skip-preview policy: Back/Next while paused cancels any in-flight render, updates event index, then renders a preview-only first frame/heading for the selected event (`animation_controls["preview_only"]`) without autoplay.
- Replay/resize safety: replay and resize rerenders invalidate in-flight renders via epoch bump and wait for rendering to become idle before rerendering.
- Async render path: run-sequence event rendering now awaits cooperative async animation execution in `racket_list.visual_engine` (`run_visual_simulation_async(...)`) instead of thread handoff, improving pause responsiveness under deployed web runtimes.
- Web fallback gating: deployed web preview-only fallback is now gated by renderer capability and not forced when async cooperative rendering is available.

### Run Sequence Controller Contract

- State ownership and shape:
	- `animation_controls` is initialized via `racket_list.run_mode` helpers and orchestrated by `src/main.py` handlers.
	- Core flags are intentional and must be treated as a contract: `playing`, `rendering`, `paused`, `paused_at_event_end`, `current_idx`, `render_epoch`, and `resize_epoch`.
	- Supporting fields (`steps`, `preview_only`, `play_task`, `result_text`, viewport caches) exist to coordinate deterministic rendering and responsive controls.
- Event-boundary semantics:
	- One normalized legacy animation step equals one event boundary.
	- End-of-event auto-pause sets boundary state, allowing Play to advance/wrap deterministically.
	- Mid-event pause preserves current event context and resumes same event unless user chooses Back/Next/Replay.
- Render-entry flow (single render contract):
	- Run entry initializes steps and routes through `_render_sequence_event`.
	- Autoplay loops through `_render_sequence_event` for full event rendering.
	- Back/Next use `_render_sequence_preview` for preview-only start frame/heading without autoplay.
	- Replay invalidates in-flight render and rerenders selected event once idle.
	- Resize invalidates stale renders and rerenders against current viewport assumptions.
- Cooperative cancellation logic:
	- New render intent bumps `render_epoch`; renderer checks epoch consistency while sleeping/animating.
	- Epoch mismatch triggers a controlled sentinel cancel path so stale render loops stop before further mutations.
	- Why: avoids stale-frame artifacts and race-induced visual drift during rapid control interactions.
- Syntax: `check_syntax_action_local()` + real `check_syntax_action_onecompiler()`.
	- Desktop/native OneCompiler call uses stdlib `urllib` in `_call_onecompiler_sync()` and is invoked non-blockingly via `asyncio.to_thread`.
	- Web/Pyodide OneCompiler call uses browser fetch via `pyodide.http.pyfetch` in `_post_onecompiler_payload_web(...)`.
	- OneCompiler URL/timeout/id settings are resolved from environment at call time in `src/main.py` so local `.env` overrides apply after startup.
	- Web target selection is host-aware via `select_onecompiler_web_target(...)`:
		- Local origins (`localhost`, `127.*`) route directly to `ONECOMPILER_API_URL`.
		- Non-local origins (for example deployed/static web) route to `ONECOMPILER_WEB_PROXY_URL` (with config default fallback currently set to `https://racket-compiler.abegeb07.workers.dev`).
	- Payload mirrors OneCompiler exec API: language=racket, file main.rkt prefixed with `#lang racket/base`.
	- UI shows a spinner row and disables the "Check Syntax" button during the call.
	- Web errors include actionable guidance for route-specific `Failed to fetch` handling and HTTP 403 (Cloudflare/WAF or missing proxy/CORS setup).
	- Errors attempt heuristic line mapping (e.g., `main.rkt:3:` or `line 3`) and highlight that line in the builder.

## UI hints
- Next-step hints are rendered as compact, overlapping colored dots (one per allowed category).
- Logic pill color in `PILL_COLORS` is `#7986cb`.

## Platforms
- Desktop and web via Flet. Builds triggered via UV.

## Dependencies
- flet==0.84.0 (runtime), flet[all]==0.84.0 (dev/build extras).
- Network dependency: OneCompiler exec API at https://onecompiler.com/api/code/exec (no auth).

Configuration:

- Environment variables control runtime settings; see `.env.example` for suggested keys.
	 - Note: Python itself does not auto-load `.env`; this app includes a minimal `.env` loader in `src/main.py` for local runs. `.env.example` is a template and is not read at runtime.
	 - OneCompiler settings can be overridden via env vars: `ONECOMPILER_API_URL`, `ONECOMPILER_WEB_PROXY_URL`, `ONECOMPILER_STATIC_ID`, `ONECOMPILER_TIMEOUT_SEC`.
	 - Current default web proxy endpoint in config: `https://racket-compiler.abegeb07.workers.dev`.
	 - `LOG_ONECOMPILER` (0/1) toggles logging of OneCompiler responses.

Related docs:
- [Tech Code Structure](Tech_CodeStructure.md)
- [AI Code Map](../ai/AI_Code_Map.md)
- [Document Registry](../Document_Registry.md)

Changelog:
- 2.8.2 (2026-04-06): Document cooperative async run-animation renderer integration and web fallback gating updates for deployed pause/play responsiveness.
- 2.8.1 (2026-04-06): Add code-view-driven bracket overlay architecture notes (separate top overlay layer) and document nested map callable function-reference validation in `validate_program()`.
- 2.8.0 (2026-04-05): Expand run-sequence controller architecture with explicit state-shape contract, event-boundary semantics, unified render-entry flow, and cooperative render-cancellation rationale.
- 2.7.9 (2026-04-05): Update Examples Loader architecture notes for grouped flat-list navigation, import-success feedback parity, and strict XML wrapper/tag validation rules.
- 2.7.8 (2026-04-05): Add examples loader architecture notes (launcher/popup flow, code-text parsing, import semantics, single-doc tag policy, and E2E import action).
- 2.7.7 (2026-04-05): Scope in-app zoom to native runtime only and align web behavior to browser-native zoom controls (matching pre-zoom web layout behavior).
- 2.7.6 (2026-04-05): Clarify Pyodide web zoom fallback behavior when browser document zoom is unavailable (normalized to native-style fit path).
- 2.7.5 (2026-04-05): Clarify runtime-aware zoom behavior (Pyodide browser zoom vs non-Pyodide native-style fallback) and update release-badge version source to static `racket_list.__version__`.
- 2.7.4 (2026-04-05): Refine zoom architecture to browser-zoom behavior and document dedicated toolbar zoom icon source.
- 2.7.3 (2026-04-05): Document toolbar zoom cycle behavior and startup projector-aware zoom precedence/env controls.
- 2.7.2 (2026-04-05): Document top-left appbar branding logo flow and Evaluation/Status bottom-right release-version badge behavior.
- 2.7.1 (2026-04-05): Refresh dependency section to the current Flet 0.84.0 runtime/dev versions.
- 2.5.6 (2026-04-04): Rename mode-gating references to beginer mode for consistency with runtime toggle naming.
- 2.5.5 (2026-04-04): Add constants module to architecture overview and document E2E handler-dispatch transaction rollback plus centralized run-sequence state helpers.
- 2.5.3 (2026-04-03): Document unified `map` animation rendering path and in-place `#t`/`#f` predicate output formatting.
- 2.5.2 (2026-04-01): Document skip-preview media-control behavior and preview-only render path used by Back/Next during paused navigation.
- 2.5.1 (2026-04-01): Document run-sequence control state machine, unified event render signaling, event-end play/wrap semantics, and replay/resize render-idle coordination.
- 2.4.3 (2026-03-28): Document no-step edge-case display-step synthesis and quoted-list output preservation for direct list evaluation.
- 2.4.2 (2026-03-28): Document Evaluation/Status persistence state, run visual pipeline mapping, and trace list-token normalization for run animations.
- 2.4.1 (2026-03-18): Document host-aware web target selection and define empty-list literal preservation in code generation flow notes.
- 2.0.4 (2026-03-17): Clarify current default web proxy fallback in architecture and configuration notes.
- 2.0.3 (2026-03-17): Document call-time OneCompiler env resolution and clarify `.env` runtime loader behavior.
- 2.0.2 (2026-03-17): Document web proxy URL routing, web `pyfetch` call path, and updated web error handling guidance.
- 2.0.1 (2026-03-16): Document mode-gated `sort` nested-list comparator behavior and logic pill color update.
- 1.3.4 (2026-01-11): Document palette double-click append flow.
- 1.3.3 (2026-01-11): Document Code View persistence across Edit/Run mode switching.
- 1.3.2 (2026-01-04): Document `_refresh_builder_ui()` as the standard post-mutation refresh path.
- 1.3.1 (2025-12-21): Clarify `.env` is not auto-loaded; document env-var setup expectations.
- 1.3.0 (2025-12-21): Update for build milestone: document `rules.py`, `pills.py`, `config.py` modules and template-vs-instance behavior.
- 1.2.0 (2025-12-21): Document rulebook grammar enforcement, nested `list` behavior, and overlapping hint dots.
- 1.1.0 (2025-09-28): Document `LOG_ONECOMPILER` response logging toggle.
- 1.0.1 (2025-09-27): Documented OneCompiler integration, async execution, and error line mapping.
- 1.0.0 (2025-09-27): Baseline after review.
- 0.1.1 (2025-09-27): Added Related docs and Changelog sections.
- 0.1.0 (2025-09-27): Initial draft.



