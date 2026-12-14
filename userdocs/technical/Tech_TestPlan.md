# Tech Test Plan

Title: Tech Test Plan
Version: 2.8.7
Status: Baseline
Owner: Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models).
Last updated: 2026-04-06
Summary:
Test strategy focusing on the builder UX, code generation, UV/Flet builds, and automated pytest coverage (including an optional live OneCompiler test).

## Scope
- Builder interactions (drag, insert, reorder, remove)
- Code view generation for common cases
- Local syntax check behavior
- Run-mode visualisation coverage (animations for range/map/filter/sort/take; cons/first/rest/empty?; folds; display) - traced when available, deterministic fallback otherwise; visuals include scan cursors and consistent map styling across callable types, keep/drop styling for filter, accumulator progression for folds, map predicate outputs rendered as `#t`/`#f`, and state reset between runs
- Run-sequence control semantics (event-boundary play-start policy + skip-preview behavior + cooperative render cancellation expectations)
- Filter nested-map progression semantics (callable slot + list-source slot continuation under `(filter ... (map ... ...))`)
- Bracket overlay correctness driven by generated code-view parentheses (pair extraction, span mapping, define-skip policy, and color conflict fallback cycling)
- Basic build verification (web and desktop)
- Automated tests (pytest) for core helpers, OneCompiler integration, and trace parsing
	- Trace backend unit tests (pure): traced source generation, token substitution, `_id` shape, and stdout trace parsing (ordered events + aggregation).
	- Trace adapter unit tests (pure): quoted-list display normalization, fragmented list-token reconstruction, and map/filter value fidelity.
	- Regression tests (pure): define with empty-list literal renders `(define x '())` correctly; host-aware web target selection chooses direct API on localhost and proxy on non-local origins.

## Smoke tests
- Drag from palette to empty line -> code view shows a single token or call
- Insert pill before another pill -> order preserved; code view updated
- Remove line -> code view updates; no stale highlights
- `uv run flet run --web` starts and loads UI
- `uv run flet build web --output docs --base-url "/<repo-name>/"` completes with artifacts

## Automated tests (pytest + UV)

- Location:
	- Unit tests for pure helpers: `tests/test_core.py`.
	- Unit tests for run trace adapter mapping: `tests/test_run_trace_adapter.py`.
	- Unit tests for trace-driven map hint inference and ambiguity fallback (`x -> f(x)`) in adapter payload shaping: `tests/test_run_trace_adapter_additional.py`.
	- Unit tests for run-mode gating + play-index policy helpers: `tests/test_run_mode.py`.
	- Contract tests for sequence-state helper defaults/reset semantics: `tests/test_run_mode.py::test_create_sequence_state_defaults_and_flag_reset`.
	- Unit tests for run preview-frame renderer behavior: `tests/test_visual_engine.py`.
	- Unit tests for map output value formatting helper used by unified map animation path: `tests/test_visual_engine.py::test_format_map_output_value_bool_uses_racket_symbols`, `tests/test_visual_engine.py::test_format_map_output_value_non_bool_is_stringified`.
	- Regression test for unified predicate-map visual path (no separate True/False bucket layout): `tests/test_visual_engine.py::test_map_even_uses_unified_map_path_without_true_false_buckets`.
	- Regression test for map top-label transformation text rendering (expression on top scan label, not in boxes): `tests/test_visual_engine.py::test_map_step_shows_value_expression_in_top_label_not_box`.
	- Regression tests for cons animation payload fidelity (fragmented list token normalization + non-numeric head preservation): `tests/test_run_trace_adapter.py::test_cons_normalizes_fragmented_list_tokens_and_preserves_element`, `tests/test_run_trace_adapter.py::test_cons_preserves_non_numeric_head_value`.
	- Regression tests for `cons` + list-source paths (including inline range): `tests/test_rules_list_source_paths.py` and `tests/test_core.py::test_generate_racket_code_cons_with_range_source`.
	- Beginner-mode policy tests for nested-list rejection, literal-range negative/zero-step rejection, and output-cap normalization constraints: `tests/test_list_constraints.py` and `tests/test_e2e_custom_number_bulk_spawn.py`.
	- Predicate catalog contract for parity and type/sign dropdown sets (`even?`/`odd?` and `number?`, `integer?`, `positive?`, `negative?`, `string?`): `tests/test_pills_catalog_contract.py`.
	- Contract tests for E2E action responses/errors: `tests/test_e2e_hook_actions_contract.py`.
	- PR-safe E2E examples import coverage is wired to test-owned fixtures under `tests/fixtures/examples` via `RACKETLIST_EXAMPLES_DIR` in the E2E server fixture.
	- Unit tests for examples loader parsing/mapping/validation: `tests/test_examples_loader.py`.
	  - Includes strict XML policy checks for paired-doc wrapper semantics and paired example tags.
	  - Uses test-owned fixtures (`tmp_path`) so assertions remain independent from mutable course examples.
	- Contract tests for builder mutation rollback/transaction behavior: `tests/test_builder_mutation_transaction_contract.py`.
	- Pill catalog contract tests for template integrity: `tests/test_pills_catalog_contract.py`.
	- High-risk rules-engine contract tests (branch/edge characterization before refactor): `tests/test_rules_high_risk_contract.py`.
	- Transition-contract tests for declarative rules refactor safety: `tests/test_rules_transition_contract.py`.
	- Unit tests for rulebook behavior: `tests/test_rules.py` (includes mode-gated `sort` + nested list comparator coverage for beginner mode OFF/ON).
	- Transition contract tests for nested map callable/list-source progression under filter flows: `tests/test_rules_transition_contract.py`.
	- Unit tests for custom input rules: `tests/test_custom_inputs.py`.
	- Unit tests for bracket overlay pair/span/color logic: `tests/test_bracket_overlay.py`.
	- Live OneCompiler integration test: `tests/test_onecompiler_live.py`.
	- PR-safe E2E smoke (test-only hook): `tests/test_e2e_ui_smoke.py`.
	- Manual/live E2E smoke (may call OneCompiler): `tests/test_e2e_ui_onecompiler_live.py`.
	- (Planned) UI-level run-sequence control tests in `src/main.py` paths:
		- play/pause/back/next/replay disablement + triple-pulse glow signaling contract,
		- event-boundary vs mid-event pause state transitions,
		- render-epoch invalidation behavior under rapid control interactions,
		- resize-triggered rerender invalidation safety.
	- (Planned) run-mode animation contract tests for REQ-UI-FUNC-023..026 (map/filter cursor advance with keep/drop styling, foldl/foldr accumulator updates, state reset on rerun/reset, deterministic fallback parity with trace results).
- Runner:
	- All tests with coverage:
		- `uv run run-tests --lane all --coverage`
	- Animation/trace branch coverage gate (visual_engine, run_mode, run_trace_adapter, core) at default 85%:
		- `uv run run-tests --lane core --coverage-gate-animation-trace`
	- Animation/trace branch coverage gate with custom threshold (example 80%):
		- `uv run run-tests --lane core --coverage-gate-animation-trace --coverage-branch-threshold 80`
	- Full non-live suite (default lane):
		- `uv run run-tests`
	- Stable non-E2E regression lane (recommended in constrained/local environments):
		- `uv run run-tests --lane core`
	- Only core unit tests (example):
		- `uv run run-tests -- tests/test_core.py -q`
	- Adapter regression tests (example):
		- `uv run run-tests -- tests/test_run_trace_adapter.py -q`
	- Preview-frame renderer tests (example):
		- `uv run run-tests -- tests/test_visual_engine.py -q`
	- Targeted mode-split sort rule tests:
		- `uv run run-tests -- tests/test_rules.py::test_rules_sort_nested_list_allows_operator_when_beginner_mode_off tests/test_rules.py::test_rules_sort_nested_list_keeps_current_behavior_when_beginner_mode_on -q`
	- Only live OneCompiler tests (network required):
		- `uv run run-tests --lane live`
	- PR-safe E2E:
		- `uv run run-tests --lane e2e`
		- Optional visible browser (isolated + auto-close):
			- `scripts\\run_e2e_browser.cmd`
	- Manual/live E2E (may call OneCompiler):
		- `uv run run-tests --lane live`
- Markers:
	- `onecompiler` - marks tests that call the real OneCompiler API over the network.
	- `e2e` - PR-safe E2E lane (no real OneCompiler calls).
	- `e2e_live` - manual E2E lane that may call real OneCompiler.
	- E2E browser controls:
		- Default behavior: PR-safe E2E uses the test-only HTTP hook (no browser automation).
		- Enable Playwright browser automation (optional): `E2E_USE_PLAYWRIGHT=1`.
		- `E2E_OPEN_BROWSER=0` + `E2E_HEADLESS=1` forces headless mode (Playwright only).
		- `E2E_OPEN_BROWSER=1` forces a visible window (Playwright only).
		- `E2E_USE_PLAYWRIGHT=0` forces hook-only mode.
		- Pin browser channel (Windows): `E2E_PLAYWRIGHT_CHANNEL=msedge` or `chrome`.
		- Enable harness debug logging: `E2E_DEBUG=1`.
- CI guidance:
	- PR gate workflow: `.github/workflows/test.yml` runs syntax, examples validation, and `uv run pr-pre-push` across Python 3.10-3.13.
	- Deep nightly/dispatch workflow: `.github/workflows/coverage.yml` runs `uv run run-tests --lane all --coverage` plus animation/trace branch gate.
	- Live OneCompiler tests are intended for local/manual runs and may be skipped when offline.
	- E2E tests are PR-safe by default and remain deterministic via E2E hook/stub paths.

## E2E automation note

Flet web UI is rendered using Flutter/canvaskit, so DOM-level automation (drag/drop) is not reliable.
For deterministic automation, the app exposes a test-only local HTTP hook when `E2E_TEST_MODE=1`.
See `userdocs/testing/TEST_PLAN.md` for the endpoint contract.

## Notes
- Manual smoke tests remain useful for UI behavior and layout.

Related docs:
- [BA User Stories](../business/BA_UserStories.md)
- [Tech Contribution Guide](Tech_ContributionGuide.md)
- [Document Registry](../Document_Registry.md)

Changelog:
- 2.8.6 (2026-04-06): Add CI workflow gate documentation (`test.yml`, `coverage.yml`) and expand scope/coverage notes for filter nested-map progression and code-view-driven bracket overlay tests.
- 2.8.5 (2026-04-06): Extend coverage inventory for beginner-mode range normalization/negative-value constraints and split predicate catalog contract (parity + type/sign dropdown sets).
- 2.8.4 (2026-04-05): Add coverage notes for map top-label rendering contract, cons+range source-path/codegen regressions, beginner-mode nested/range policy tests, and predicate dropdown contract coverage.
- 2.8.3 (2026-04-05): Add explicit adapter coverage note for trace-driven map hint inference and contextual ambiguity fallback (`x -> f(x)`).
- 2.8.2 (2026-04-05): Update run-sequence control contract note to explicitly cover triple subtle play-button glow pulses at event-end auto-pause.
- 2.8.1 (2026-04-05): Add animation/trace branch-coverage gate command documentation and threshold override usage.
- 2.8.0 (2026-04-05): Expand run-sequence controller test contract coverage notes (event-boundary semantics + epoch invalidation), and register new map-path unification and cons payload-fidelity regression tests.
- 2.7.2 (2026-04-05): Extend examples-loader test coverage notes with strict XML validation (non-self doc closure/wrapper semantics and paired `<example>...</example>` tag enforcement).
- 2.7.1 (2026-04-05): Add examples loader validation coverage (`tests/test_examples_loader.py`) and E2E `import_example` action contract coverage in `tests/test_e2e_hook_actions_contract.py`.
- 2.5.9 (2026-04-04): Consolidate test command guidance to canonical `uv run run-tests` lanes and passthrough examples; refresh targeted sort node ids to beginner naming.
- 2.5.8 (2026-04-04): Rename mode references and targeted test node ids to beginer mode naming.
- 2.5.7 (2026-04-04): Add transition-contract coverage (`tests/test_rules_transition_contract.py`) to lock range/list-source and define ambiguity branches for declarative rules refactor safety.
- 2.5.6 (2026-04-04): Add high-risk rules-engine characterization coverage in `tests/test_rules_high_risk_contract.py` (list-source gating, range/take/sort branches, and function-definition usage contracts).
- 2.5.5 (2026-04-04): Add new E2E action contract, mutation transaction rollback, and pill catalog contract tests; expand run-mode sequence-state helper coverage notes.
- 2.5.3 (2026-04-03): Update run-mode animation scope for unified map rendering and add helper-level map output formatting coverage notes.
- 2.5.2 (2026-04-01): Add preview-frame unit coverage for run-sequence skip behavior and document targeted pytest command for `tests/test_visual_engine.py`.
- 2.5.1 (2026-04-01): Add run-sequence control helper coverage in `tests/test_run_mode.py` and document remaining planned UI-level control-state tests.
- 2.4.3 (2026-03-28): Add stable non-E2E regression lane command (`-m "not e2e and not e2e_live"`) for environments where E2E hook startup is constrained.
- 2.4.2 (2026-03-28): Add run trace adapter regression-test coverage and commands (`tests/test_run_trace_adapter.py`) for quoted-list display and fragmented list-token normalization.
- 2.4.1 (2026-03-18): Add regression coverage notes for define empty-list literal codegen and host-aware web target selection.
- 2.1.2 (2026-03-16): Add mode-gated `sort` nested-list comparator test coverage notes and targeted pytest command.
- 2.1.1 (2026-02-28): Expand run-mode animation coverage notes (cursor/keep-drop/fold accumulator/no booleans/reset) and planned tests; bump metadata.
- 2.0.2 (2026-02-26): Add trace backend unit-test coverage to automated tests scope; bump metadata.
- 1.2.3 (2026-01-05): Update E2E browser defaults (Playwright isolated, headed by default) and document headless/legacy overrides.
- 1.2.2 (2025-12-22): Add `test_custom_inputs.py` to the unit-test inventory.
- 1.2.1 (2025-12-22): Document E2E visible-browser script and Playwright channel/debug env vars.
- 1.2.0 (2025-12-22): Added dual-lane E2E smoke tests using a test-only HTTP hook; documented new markers and commands.
- 1.1.0 (2025-12-03): Document automated pytest suite, coverage command, and live OneCompiler marker.
- 1.0.0 (2025-09-27): Baseline after review.
- 0.1.1 (2025-09-27): Added Related docs and Changelog sections.
- 0.1.0 (2025-09-27): Initial draft.
- 2.0.1 (2026-01-14): Clarify PR-safe E2E is hook-only by default; Playwright automation is opt-in.
