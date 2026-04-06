# BA Requirements

Title: BA Requirements
Status: Baseline
Owner: Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models).
Version: 2.10.4
Last updated: 2026-04-06
Summary:
Functional and non-functional requirements for the RacketList app.

## Requirement IDs (standard)

All requirements should have a stable ID so they can be referenced from user stories, tests, commits, and issue trackers.

Format:
`REQ-<DOMAIN>-<TYPE>-<NNN>`

Decoding guide:
- `REQ`: requirement artifact
- `<DOMAIN>`: where it primarily impacts
	- `UI` = user interface / UX behavior
	- `CORE` = core logic / rulebook / program generation
	- `E2E` = end-to-end harness / automation hook
	- `DOC` = documentation/process requirement
	- `BUILD` = build/run packaging
- `<TYPE>`: requirement nature
	- `FUNC` = functional behavior
	- `NFR` = non-functional requirement
	- `POL` = policy/constraints (e.g., gated modes)
- `<NNN>`: 3-digit sequence number within the domain+type (e.g., `001`, `002`)

Rules:
- IDs never change once created; text may evolve.
- If a requirement is split, keep the original ID and create new IDs for new slices.
- Prefer one ID per testable requirement.

## Functional requirements
### Builder and palette
- REQ-UI-FUNC-001: Multi-line expression builder with drag-and-drop pills
- REQ-UI-FUNC-002: Categories: keyword, function, operator, condition, variable, number, string, list_value
- REQ-UI-FUNC-003: Option pills support choosing among valid labels (for example predicate variants and operator variants) using a pill-styled popup menu.
- REQ-UI-FUNC-004: Visual hints for next expected category
	- REQ-UI-FUNC-005: When list max length (7) is reached, list-related "next category" hints must be suppressed.
- REQ-UI-FUNC-006: Reorder and remove pills/lines

### Beginner mode behavior
- REQ-CORE-POL-003: Comparator operator insertion after a nested list in `sort` is mode-gated: allowed only when beginner mode is OFF, and disallowed when beginner mode is ON. Comparator is terminal-only; once appended, the sort expression is complete and additional pills must be rejected.

### Palette double-click insertion
- REQ-UI-FUNC-007: Double-clicking a palette pill appends it to the end of the last builder line.
- REQ-UI-FUNC-008: The same validation rules as drag-and-drop insertion apply; if invalid, nothing happens.
- REQ-UI-FUNC-009: Custom input pills (number/string/variable) insert using placeholder/default values and are editable afterwards.

### Code view and syntax
- REQ-CORE-FUNC-001: Code view auto-generates Racket from builder
- REQ-CORE-FUNC-002: Syntax check: local parentheses balance; optional OneCompiler feedback (network)

### Evaluation / Status readability
- REQ-UI-FUNC-016: OneCompiler success/error output must be as readable as warnings.
- REQ-UI-FUNC-017: The Evaluation/Status panel must show an icon beside the text (info/warn/error/success).
- REQ-UI-FUNC-018: Use consistent font size across warning and OneCompiler output.
- REQ-UI-FUNC-019: Use higher-contrast colors for success and error states.
- REQ-UI-FUNC-027: Evaluation/Status content must persist across Edit/Run mode switches until explicitly replaced by a new evaluation event.

### Presentation zoom (teaching mode support)
- REQ-UI-FUNC-031: Native desktop runs must provide a one-click in-app Zoom control positioned to the left of the Beginner toggle.
- REQ-UI-FUNC-032: Each in-app Zoom click (native runtime) must cycle in this exact loop: `100% -> 125% -> 150% -> 100%`.
- REQ-UI-FUNC-033: Native in-app zoom must apply to both Edit and Run layouts and remain active across mode switches; web builds must not expose in-app zoom and instead rely on browser-native zoom controls.
- REQ-UI-POL-005: Startup zoom defaults must follow this precedence:
	- Explicit environment override (`RACKETLIST_STARTUP_ZOOM`) when provided.
	- Otherwise, when projector/external-display auto-zoom is enabled and an external display is detected, start at `125%`.
	- Otherwise, start at `100%`.
- REQ-UI-NFR-001: Projector detection must be best-effort and must never block startup or crash the app when detection is unavailable.

### Examples loader (teacher-authored)
- REQ-UI-FUNC-034: Edit mode must expose an Examples launcher control at the bottom-right of the Expression Builder area.
- REQ-UI-FUNC-035: Clicking the launcher opens a floating Examples Loader panel with rounded corners, translucent/frosted styling, close control, two-column layout (group/example selection on the left and preview on the right), and an Import action button.
- REQ-CORE-FUNC-011: Example files are authored as Code View style Racket text lines under `src/examples/*.xml`, and each line in an example body maps to exactly one builder line after parsing.
- REQ-CORE-FUNC-012: Before import/build acceptance, example code must pass a two-stage validation gate: (1) vocabulary mapping to supported pill-builder elements and (2) rulebook validation via `validate_program` in normal mode semantics.
- REQ-CORE-POL-005: Each examples file must contain exactly one doc declaration: either one paired `<doc ...>...</doc>` block or one self-closing `<doc .../>` declaration (never multiple doc tags). If using paired `<doc ...>`, the file must end with `</doc>` and all examples must be inside this wrapper.
- REQ-CORE-POL-006: Example declarations must use explicit paired tags (`<example ...>...</example>`). Self-closing or unpaired `<example>` tags are invalid.
- REQ-UI-POL-006: Importing an example replaces current builder content and auto-switches beginner mode OFF before applying the imported lines.
- REQ-UI-FUNC-036: Example version display in preview follows precedence: no version shown if absent, doc-level version when only doc has one, and example-level `v`/`version` overrides doc-level.
- REQ-E2E-FUNC-004: The test-only E2E hook must support deterministic example import via `POST /e2e/apply` action `import_example` using either a unique key or group/example reference.

### Run mode gating and Run panel
- REQ-UI-POL-003: Clicking Run must execute Check Syntax (evaluation).
- REQ-UI-POL-004: The app must only enter Run mode if BOTH:
	- Evaluation Status contains the substring `Result:`
	- The evaluated program is animatable by supported run visuals (directly via supported operations or via list-like evaluation output fallback).
- REQ-UI-FUNC-020: When criteria pass, the edit panels are replaced by a new blank Run panel (AppBar unchanged; same outer border constraints/colours).
- REQ-UI-FUNC-021: Run is idempotent if already in Run mode.
- REQ-UI-FUNC-022: Clicking Edit returns to the previous builder state (no builder/code modifications from mode switching).
- REQ-CORE-POL-002: Code View must always mirror the builder, including after mode switching (Edit/Run) and UI refresh/rebuild.
- REQ-UI-FUNC-029: Run-sequence playback controls must be event-scoped and deterministic.
	- Event boundary means completion of exactly one normalized animation event/step; index navigation and autoplay progression must use these boundaries.
	- Play after an auto-pause at event-end advances to the next event.
	- Play at event-end on the last event wraps to the first event.
	- Mid-event pause/resume continues the current event.
	- Back/Next navigate by event index and Replay reruns the current event.
	- Back/Next pressed during a mid-event pause must cancel the in-flight event render and target the previous/next event boundary.
	- After Back/Next selection, the UI must show the selected event start frame/heading (preview-only) and remain paused (no autoplay).
- REQ-UI-FUNC-030: Run-sequence control affordances must reflect runtime state.
	- Event-end auto-pause triggers a temporary play-button glow indicator (three subtle pulses to confirm boundary pause).
	- At event completion (including completion after a mid-event pause/resume), the play button/icon must return to the idle Play state unless active rendering is still in progress.
	- Back/Next are enabled when paused (including paused mid-event) and disabled while actively rendering/playing and when total events <= 1.
	- Replay is disabled when there are no events; otherwise it can invalidate in-flight rendering and rerun once rendering is idle.
- REQ-CORE-FUNC-013: Run-sequence state semantics must remain explicit and stable across handlers: `playing` (autoplay active), `rendering` (render in-flight), `paused` (mid-event pause), `paused_at_event_end` (boundary pause), and `current_idx` (selected event index).
- REQ-CORE-FUNC-014: Render invalidation must be cooperative and deterministic: each new render request increments an epoch token, and stale renders must stop before further UI mutations when epoch mismatch is detected.
	- Why: this policy prevents stale-frame artifacts and race conditions during rapid Back/Next/Replay/resize interactions.

### List-expression interoperability
- REQ-UI-FUNC-028: List-consuming forms (`first`, `rest`, `empty?`, `map`, `filter`, `foldl`, `foldr`, `take`, `sort`, `cons` second-argument slot) must accept any supported list-expression source: inline `list`, inline `range`, inline `'()`, or a variable bound to a list expression.
- REQ-CORE-FUNC-008: Validation logic must use a unified list-expression concept instead of hard-coding only `list`-label detection.
- REQ-CORE-FUNC-009: Code generation must preserve nested list-producing expressions without requiring a literal `list` token as the only nesting delimiter.
	- For `sort`, a comparator is emitted only when an explicit trailing comparator token exists; otherwise tail values remain part of the nested list/range source expression.
- REQ-CORE-FUNC-010: Run-mode eligibility checks must be capability-based (trace-derived animatable operations and list-like result fallback), not limited to `define`-bound list detection.
- REQ-CORE-POL-004: Teaching max-length constraints (7 elements) apply to explicit inline `(list ...)` construction in the builder.
- REQ-CORE-POL-007: Beginner mode adds guarded teaching constraints: nested lists are rejected; literal `range` rejects negative start/end/step values and step `0`; and range output must stay within 7 values. During interactive builder insertion, range end values may be auto-normalized to preserve the 7-value teaching cap.

### Run mode visualisation (animations)
- REQ-UI-FUNC-023: Run mode must animate list-building and element-wise transforms for `range`, `map`, `filter`, `sort`, and `take`, using the product visual language. Map must use one consistent scan-and-transform animation path for all callables (including predicate callables), and predicate map outputs must be rendered as `#t`/`#f` in that same path. Map transformation hint text must be trace/value-driven (not hardcoded by function name), and when structure is ambiguous the UI must use contextual fallback text `x -> f(x)` rather than an assumed operator expression. During map playback, per-item transformation text is shown on the top yellow scan label (for example `sqr -> 6 + 6`) rather than inside value boxes. Filter retains keep/drop styling. Partially built outputs stay visible. Steps are trace-derived and preserve call/return/output order. Visual state must reset on rerun/reset. Animated results must match the evaluated result shown in Evaluation/Code View.
- REQ-UI-FUNC-024: Run mode must animate list accessors/constructors: `cons` (new element joins existing list respecting max 7), `first`/`rest` (highlight head/tail), and `empty?` (visual empty vs non-empty). `empty?` must keep all values visible inside the scanner boundary using dynamic sizing, and labels must not overlap or hide values. Visual state must reset on rerun/reset.
- REQ-UI-FUNC-025: Run mode must animate folds (`foldl`, `foldr`) showing element order, current accumulator, and final result; operator/predicate labels are visible during combination and predicate/operation booleans are not flashed to the learner. Supports built-in operators and traceable simple lambdas; when not traceable, uses derived deterministic steps that match the evaluated result. Visual state must reset on rerun/reset.
- REQ-UI-FUNC-026: Run mode must animate `display`, rendering emitted values in order using our typography/colors; strings show without surrounding quotes visually while Code View keeps quotes. For quoted list output, `display` animations show `(...)` while non-display list evaluation output preserves quote style `'(...)`. Multiple displays respect output order; no-output states are shown without errors.

### Trace-to-visual data integrity
- REQ-CORE-FUNC-007: Trace adapter parsing must normalize fragmented Racket list tokens (for example, `"'(0" ... `"6)"`) into clean list values before visualization so animations reflect actual evaluated values.

### Custom inputs
- REQ-CORE-FUNC-003: Custom input rules are implemented consistently across palette and builder via a dedicated helper module.

### Arithmetic expressions (teaching scope)
- REQ-CORE-FUNC-004: The builder must support simple arithmetic expressions using the operator pill with atomic numeric values.
	- Supported form: `(<op> <arg1> <arg2>)` where `<op>` is one of `+`, `-`, `*`, `/`, `mod`.
	- `<arg1>` and `<arg2>` may be a number literal or a previously-defined variable.
	- The same validation rules apply when the arithmetic form appears as the value of `define` (e.g., `(define y (+ x 2))`).

- REQ-CORE-FUNC-005: The builder must support defining derived numeric values from existing variables using arithmetic, so computed values can be used in list programs.
	- Example: `(define x 3)` then `(define y (* x x))` then `(list x y)`.

- REQ-CORE-FUNC-006: The builder must support defining and using simple single-argument functions using real Racket syntax, so students can map named functions over lists.
	- Supported function definition: `(define (<name> <param>) (<op> <arg1> <arg2>))`.
	- `<name>` and `<param>` are variables (identifiers).
	- `<op>` is one of `+`, `-`, `*`, `/`, `mod`.
	- `<arg1>` and `<arg2>` may be a number literal, a previously-defined variable, or the function parameter.
	- Supported usage: `(map <name> (list ...))`.

### Custom numbers (single + bulk)
- REQ-UI-FUNC-010: Custom number pill supports bulk entry for list building
	- REQ-UI-POL-001: Bulk entry is supported only in the palette input (not when editing a number pill inside the builder).
	- REQ-UI-POL-002: In-builder num-custom editing must be single-value only; spaces/bulk formats must be rejected.
	- REQ-UI-FUNC-011: Users may enter multiple numbers separated by spaces.
	- REQ-UI-FUNC-012: Exactly one space between numbers; no commas/newlines.
	- REQ-UI-FUNC-013: Max 7 numbers per input.
	- REQ-UI-FUNC-014: Active prevention (palette typing):
		- Double spaces must be automatically prevented (extra space removed).
		- Attempts to start an 8th number must be automatically prevented (extra space/number removed).
		- Intermediate typing states for negatives/decimals must be allowed without deletion/red border (e.g., `-`, `1.`, `-1.`).
	- REQ-UI-FUNC-015: When dropped/inserted, the bulk input spawns multiple number pills.
	- REQ-CORE-POL-001: When in a `list` context, spawned pills must be trimmed to keep total list elements <= 7.

### Test-only E2E hook
- REQ-E2E-FUNC-001: A test-only automation hook is available only when `E2E_TEST_MODE=1`.
- REQ-E2E-POL-001: The hook must bind only to `127.0.0.1` (local machine).
- REQ-E2E-FUNC-002: The hook supports reading state (`code_view`, `status`, `lines`) for assertions.
- REQ-E2E-FUNC-003: The hook supports applying deterministic actions via `POST /e2e/apply`.
- REQ-E2E-POL-002: When `E2E_STUB_ONECOMPILER=1`, the E2E syntax-check action must not call OneCompiler.

## Non-functional requirements
- REQ-BUILD-NFR-001: UV-only build/run commands
- REQ-BUILD-NFR-002: Cross-platform builds via Flet
- REQ-DOC-NFR-001: Clear versioned documentation in userdocs/
- REQ-DOC-POL-001: Testing documentation and contributor workflows must use the canonical `uv run run-tests` entrypoint with lane presets (`pr`, `core`, `e2e`, `live`, `all`) instead of ad-hoc marker commands.

## Traceability

This matrix links requirements to user stories and tests.

Conventions:
- If a requirement is covered by multiple tests, list the best "smoke" representative.
- Tests should be referenced by `TEST-...` and (optionally) the pytest node id.

| Requirement ID | Story IDs | TEST IDs | Pytest node id(s) |
|---|---|---|---|
| REQ-UI-FUNC-001 | US-UI-BLD-001 | TEST-UNIT-BLD-003 | `tests/test_rules_move_and_insert.py` |
| REQ-UI-FUNC-002 | US-UI-BLD-005, US-UI-BLD-007 | TEST-UNIT-BLD-004 | `tests/test_rules.py` |
| REQ-UI-FUNC-003 | US-UI-BLD-006 | TEST-UNIT-BLD-005 | `tests/test_pills_catalog_contract.py` |
| REQ-UI-FUNC-004 | US-UI-FBK-002 | TEST-UNIT-BLD-006 | `tests/test_list_constraints.py::test_list_hints_stop_at_7_elements` |
| REQ-UI-FUNC-005 | US-UI-LST-001 | TEST-UNIT-LST-001 | `tests/test_list_constraints.py::test_list_hints_stop_at_7_elements` |
| REQ-UI-FUNC-006 | US-UI-BLD-002 | TEST-UNIT-BLD-007 | `tests/test_rules_move_and_insert.py` |
| REQ-UI-FUNC-007 | US-UI-BLD-003, US-UI-BLD-004 | TEST-E2E-BLD-001 | `tests/test_e2e_palette_double_click.py::test_e2e_palette_double_click_appends_when_valid` |
| REQ-UI-FUNC-008 | US-UI-BLD-003 | TEST-E2E-BLD-002 | `tests/test_e2e_palette_double_click.py::test_e2e_palette_double_click_is_noop_when_invalid` |
| REQ-UI-FUNC-009 | US-UI-BLD-003 | TEST-E2E-BLD-001 | `tests/test_e2e_palette_double_click.py::test_e2e_palette_double_click_appends_when_valid` |
| REQ-UI-POL-001 | US-UI-NUM-002 | TEST-E2E-NUM-003 | `tests/test_e2e_custom_number_bulk_spawn.py::test_inline_edit_num_custom_bulk_is_rejected_on_blur` |
| REQ-UI-POL-002 | US-UI-NUM-001, US-UI-NUM-002 | TEST-UNIT-NUM-001 | `tests/test_custom_number_validation.py` |
| REQ-UI-FUNC-014 | US-UI-NUM-002 | TEST-UNIT-NUM-002 | `tests/test_custom_number_list_parsing.py` |
| REQ-UI-FUNC-015 | US-UI-NUM-002 | TEST-E2E-NUM-001 | `tests/test_e2e_custom_number_bulk_spawn.py::test_bulk_custom_number_spawns_multiple_number_pills_in_list_context` |
| REQ-CORE-POL-001 | US-UI-NUM-002, US-UI-LST-001 | TEST-E2E-NUM-002 | `tests/test_e2e_custom_number_bulk_spawn.py::test_bulk_custom_number_trims_to_remaining_list_capacity` |
| REQ-CORE-POL-003 | US-UI-LST-002, US-UI-FBK-002 | TEST-UNIT-LST-002 | `tests/test_rules.py::test_rules_sort_nested_list_allows_operator_when_beginner_mode_off`, `tests/test_rules.py::test_rules_sort_nested_list_keeps_current_behavior_when_beginner_mode_on`, `tests/test_rules.py::test_rules_sort_nested_list_accepts_single_final_comparator_only` |
| REQ-DOC-POL-001 | US-TEST-E2E-003 | TEST-INT-DOC-001 | `tests/README.md` |
| REQ-CORE-FUNC-001 | US-UI-BLD-001 | TEST-UNIT-CODE-001 | `tests/test_core.py` |
| REQ-CORE-FUNC-002 | US-UI-FBK-001 | TEST-UNIT-CODE-002 | `tests/test_core.py` |
| REQ-CORE-FUNC-003 | US-DEV-NUM-001, US-UI-BLD-008, US-UI-BLD-009 | TEST-UNIT-CODE-003 | `tests/test_custom_inputs.py` |
| REQ-CORE-FUNC-004 | US-UI-BLD-010 | TEST-UNIT-OPS-001 | `tests/test_rules_move_and_insert.py` |
| REQ-CORE-FUNC-005 | US-UI-BLD-011 | TEST-UNIT-OPS-002 | `tests/test_rules_move_and_insert.py` |
| REQ-CORE-FUNC-006 | US-UI-BLD-012 | TEST-UNIT-FUNC-001 | `tests/test_variables_defined_before_use.py`, `tests/test_core.py` |
| REQ-UI-POL-003 | US-UI-FBK-001 | TEST-UNIT-RUN-001 | `tests/test_run_mode.py` |
| REQ-UI-POL-004 | US-UI-FBK-001 | TEST-UNIT-RUN-002 | `tests/test_run_mode.py` |
| REQ-UI-FUNC-028 | US-UI-LST-003, US-UI-LST-004 | TEST-UNIT-LST-003 | _TBD (list-expression acceptance coverage to be added)_ |
| REQ-CORE-FUNC-008 | US-DEV-LST-001 | TEST-UNIT-LST-004 | _TBD (rules helper-level tests to be added)_ |
| REQ-CORE-FUNC-009 | US-DEV-LST-001 | TEST-UNIT-CODE-004 | `tests/test_core.py::test_generate_racket_code_for_line_sort_nested_list_without_comparator_keeps_all_values_in_list`, `tests/test_core.py::test_generate_racket_code_for_line_sort_nested_list_with_comparator_uses_final_operator` |
| REQ-CORE-FUNC-010 | US-UI-FBK-001, US-DEV-LST-001 | TEST-UNIT-RUN-003 | _TBD (run-mode define list-expression detection tests to be added)_ |
| REQ-CORE-POL-004 | US-UI-LST-004 | TEST-UNIT-LST-005 | _TBD (inline list cap scoping tests to be added)_ |
| REQ-UI-FUNC-027 | US-UI-FBK-003 | TEST-RUN-STATE-001 | _TBD (mode-switch persistence coverage)_ |
| REQ-UI-FUNC-031 | US-UI-FBK-004 | TEST-UNIT-UI-001 | _TBD (toolbar zoom control placement/visibility tests)_ |
| REQ-UI-FUNC-032 | US-UI-FBK-004 | TEST-UNIT-UI-002 | _TBD (zoom cycle order 100/125/150 loop tests)_ |
| REQ-UI-FUNC-033 | US-UI-FBK-004 | TEST-RUN-STATE-003 | _TBD (zoom persistence across Edit/Run mode switches)_ |
| REQ-UI-POL-005 | US-UI-FBK-004 | TEST-UNIT-UI-003 | _TBD (startup zoom precedence/env override/projector heuristic tests)_ |
| REQ-UI-NFR-001 | US-UI-FBK-004 | TEST-UNIT-UI-004 | _TBD (projector detection failure-safety tests)_ |
| REQ-UI-FUNC-034 | US-UI-EXM-001 | TEST-UNIT-EXM-001 | `tests/test_examples_loader.py::test_examples_catalog_loads_default_file_and_examples` |
| REQ-UI-FUNC-035 | US-UI-EXM-001 | TEST-UNIT-EXM-002 | `tests/test_examples_loader.py::test_examples_file_accepts_single_paired_doc_tag` |
| REQ-CORE-FUNC-011 | US-DEV-EXM-001 | TEST-UNIT-EXM-003 | `tests/test_examples_loader.py::test_parse_code_line_supports_generated_builder_shape` |
| REQ-CORE-FUNC-012 | US-DEV-EXM-001 | TEST-UNIT-EXM-004 | `tests/test_examples_loader.py::test_examples_file_rejects_builder_incompatible_number` |
| REQ-CORE-POL-005 | US-DEV-EXM-001 | TEST-UNIT-EXM-005 | `tests/test_examples_loader.py::test_examples_file_rejects_example_outside_paired_doc` |
| REQ-CORE-POL-006 | US-DEV-EXM-001 | TEST-UNIT-EXM-007 | `tests/test_examples_loader.py::test_examples_file_rejects_unpaired_example_tag` |
| REQ-UI-POL-006 | US-UI-EXM-002 | TEST-E2E-EXM-001 | `tests/test_e2e_hook_actions_contract.py::test_e2e_import_example_action_contract` |
| REQ-UI-FUNC-036 | US-UI-EXM-001 | TEST-UNIT-EXM-006 | `tests/test_examples_loader.py::test_examples_catalog_loads_default_file_and_examples` |
| REQ-E2E-FUNC-004 | US-TEST-EXM-001 | TEST-E2E-EXM-001 | `tests/test_e2e_hook_actions_contract.py::test_e2e_import_example_action_contract` |
| REQ-UI-FUNC-029 | US-UI-RUN-006, US-UI-RUN-007 | TEST-UNIT-RUN-004 | `tests/test_run_mode.py::test_resolve_play_start_index_advances_after_event_boundary_pause`, `tests/test_run_mode.py::test_resolve_play_start_index_wraps_from_last_event_boundary_pause`, `tests/test_run_mode.py::test_resolve_play_start_index_keeps_last_when_not_boundary_pause`, `tests/test_visual_engine.py::test_run_visual_simulation_preview_only_shows_selected_event_heading` |
| REQ-UI-FUNC-030 | US-UI-RUN-006, US-UI-RUN-007 | TEST-RUN-STATE-002 | _TBD (UI-level sequence control-state tests in main.py run controls)_ |
| REQ-CORE-FUNC-013 | US-UI-RUN-008, US-DEV-RUN-001 | TEST-UNIT-RUN-005 | _TBD (state-contract coverage for play/pause/render flags and index boundaries)_ |
| REQ-CORE-FUNC-014 | US-UI-RUN-008, US-DEV-RUN-001 | TEST-UNIT-RUN-006 | _TBD (render-epoch invalidation/race cancellation coverage)_ |
| REQ-UI-FUNC-023 | US-UI-RUN-001 | TEST-RUN-ANIM-001 | `tests/test_visual_engine.py::test_format_map_output_value_bool_uses_racket_symbols`, `tests/test_visual_engine.py::test_format_map_output_value_non_bool_is_stringified` |
| REQ-UI-FUNC-024 | US-UI-RUN-002, US-UI-RUN-005 | TEST-RUN-ANIM-002 | _TBD (run-mode animation tests to be added)_ |
| REQ-UI-FUNC-025 | US-UI-RUN-003 | TEST-RUN-ANIM-003 | _TBD (run-mode animation tests to be added)_ |
| REQ-UI-FUNC-026 | US-UI-RUN-004 | TEST-RUN-ADAPTER-001 | `tests/test_run_trace_adapter.py::test_display_quoted_list_renders_without_leading_quote_in_animation_value` |
| REQ-CORE-FUNC-007 | US-DEV-FBK-003 | TEST-RUN-TRACE-001 | `tests/test_run_trace_adapter.py::test_filter_normalizes_fragmented_list_tokens_and_keeps_all_values`, `tests/test_run_trace_adapter.py::test_map_normalizes_fragmented_list_tokens` |
| REQ-E2E-FUNC-001 | US-TEST-E2E-001 | TEST-E2E-E2EHOOK-001 | `tests/test_e2e_ui_smoke.py::test_e2e_can_build_program_via_hook_and_check_syntax` |
| REQ-E2E-POL-001 | US-TEST-E2E-001 | TEST-E2E-E2EHOOK-001 | `tests/test_e2e_ui_smoke.py::test_e2e_can_build_program_via_hook_and_check_syntax` |
| REQ-E2E-FUNC-003 | US-TEST-E2E-001 | TEST-E2E-E2EHOOK-002 | `tests/test_e2e_ui_smoke.py::test_e2e_can_build_program_via_hook_and_check_syntax` |
| REQ-E2E-POL-002 | US-TEST-E2E-001 | TEST-E2E-E2EHOOK-003 | `tests/test_e2e_ui_smoke.py::test_e2e_can_build_program_via_hook_and_check_syntax` |

## Acceptance criteria (samples)
- When a user drops pills into a line, code view updates within one interaction
- Check Syntax highlights unmatched parentheses line
- Web build served from docs/ renders the app and supports drag-and-drop
- Native zoom button cycles `100% -> 125% -> 150% -> 100%` in one-click steps and keeps the selected zoom after Edit/Run mode switches.

Related docs:
- [BA Project Overview](BA_ProjectOverview.md)
- [Tech Build & Run (UV-only)](../technical/Tech_BuildRun.md)
- [Document Registry](../Document_Registry.md)

Changelog:
- 2.10.4 (2026-04-06): Clarify beginner-mode `range` policy to explicitly reject negative start/end/step values and step `0`, and document interactive end-value normalization to preserve the 7-value teaching cap.
- 2.10.2 (2026-04-05): Update REQ-UI-FUNC-023 to require trace/value-driven map transformation hint text and contextual ambiguity fallback (`x -> f(x)`), preventing function-name hardcoded operator assumptions.
- 2.10.1 (2026-04-05): Update REQ-UI-FUNC-030 to require three subtle play-button glow pulses on event-end auto-pause boundary feedback.
- 2.10.0 (2026-04-05): Expand run-sequence controller contracts with explicit event-boundary semantics, deterministic preview-only navigation expectations, control-affordance details, and new render-invalidation/state requirements (`REQ-CORE-FUNC-013`, `REQ-CORE-FUNC-014`) plus traceability placeholders.
- 2.9.6 (2026-04-05): Tighten examples XML policy: non-self doc tags must close with `</doc>` and wrap all examples; enforce paired `<example>...</example>` tags only.
- 2.9.5 (2026-04-05): Add teacher-authored Examples Loader requirements covering floating loader UI, code-text authoring/parsing, doc-tag cardinality tolerance, import behavior, preview version precedence, CI/build validation gates, and E2E import action contract.
- 2.9.4 (2026-04-05): Scope in-app zoom requirements to native runtime and define browser-native zoom behavior for web builds.
- 2.9.3 (2026-04-05): Clarify zoom requirements to browser-first with normalized native-style fallback when browser document zoom is unavailable.
- 2.9.2 (2026-04-05): Refine presentation zoom requirements to specify browser-zoom behavior (instead of container scaling) and retain startup precedence/failure-safe policy.
- 2.9.1 (2026-04-05): Add presentation zoom requirements (toolbar control, 100/125/150 loop, startup projector-aware default, and failure-safe detection policy) with initial traceability placeholders.
- 2.7.8 (2026-04-04): Clarify sort nested-list comparator as terminal-only, document sort codegen trailing-comparator rule, add run play-icon idle-state requirement, and link new sort/codegen regression tests.
- 2.7.7 (2026-04-04): Add canonical test-entrypoint process requirement (`uv run run-tests`) and align beginner mode naming/test node ids.
- 2.7.6 (2026-04-04): Standardize naming to beginer mode and update mode-gated sort requirement wording and linked test ids.
- 2.7.4 (2026-04-03): Require a single map animation path across callable types and specify predicate map output formatting as `#t`/`#f`.
- 2.7.3 (2026-04-01): Refine Play-on-last semantics so wrap-to-first occurs only after event-end auto-pause; preserve selected last event on manual skip-preview play.
- 2.7.2 (2026-04-01): Clarify skip-preview control semantics for mid-event pause (cancel in-flight render, show selected event heading, stay paused, no autoplay) and update traceability to preview-frame unit coverage.
- 2.7.1 (2026-04-01): Add explicit run-sequence control requirements (event-end advance/wrap, mid-event resume, control-state affordances) and traceability to new run-mode unit tests.
- 2.7.0 (2026-03-31): Shift Run-mode gate from define-bound list detection to capability-based animation eligibility (`Result:` + animatable operations or list-like fallback) and align run-mode core requirement wording.
- 2.6.0 (2026-03-31): Clarify run-mode gate to list-expression definitions (`list`/`range`/`'()`), add list-expression interoperability requirements, and extend traceability with planned test IDs.
- 2.4.3 (2026-03-28): Clarify `display` vs non-display quoted-list animation behavior (`(...)` vs `'(...)`) and map these requirements to adapter regression tests.
- 2.4.2 (2026-03-28): Add requirements for Evaluation/Status persistence, dynamic `empty?` scanner visibility, and trace-token normalization for run visual fidelity.
- 2.1.2 (2026-03-16): Add mode-gated `sort` nested-list comparator requirement (Beginner ON/OFF split) and traceability to rule tests.
- 1.2.1 (2026-01-14): Expand traceability coverage for core builder/code-view/custom-input requirements.
- 1.2.0 (2026-01-14): Add E2E hook requirements, expand traceability matrix with TEST IDs, and align all requirements to standardized REQ IDs.
- 1.1.0 (2026-01-14): Add standardized REQ IDs and initial traceability mapping to user stories/tests.
- 1.0.11 (2026-01-13): Require palette bulk custom-number typing to allow intermediate `-` / trailing `.` states without deletion/red border.
- 1.0.10 (2026-01-13): Clarify bulk custom-number entry is palette-only; in-builder num-custom is single-value only.
- 1.0.9 (2026-01-13): Require active prevention for palette bulk custom-number typing (prevent double spaces and starting an 8th item).
- 1.0.8 (2026-01-11): Add Evaluation/Status readability requirements (icon + consistent font + higher-contrast success/error).
- 1.0.7 (2026-01-11): Add palette double-click append requirement.
- 1.0.6 (2026-01-11): Clarify Code View persistence across Edit/Run mode switches.
- 1.0.5 (2026-01-11): Add Run mode gating and blank Run panel requirement.
- 1.0.4 (2026-01-04): Add bulk custom-number entry requirement (space-separated list) with spawning and list-capacity trimming.
- 1.0.3 (2026-01-04): Require suppression of list hint dots once max length (7) is reached.
- 1.0.2 (2025-12-22): Document pill-styled option selection and extracted custom input helper module.
- 1.0.1 (2025-12-21): Clarified syntax check as local + optional OneCompiler network feedback.
- 1.0.0 (2025-09-27): Baseline after review.
- 0.1.1 (2025-09-27): Added Related docs and Changelog sections.
- 0.1.0 (2025-09-27): Initial draft.



