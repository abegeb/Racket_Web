# Test Plan

Title: Test Plan
Version: 2.6.2
Status: Baseline
Owner: Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models).
Last updated: 2026-04-05
This document defines the automated testing strategy for RacketList and how we will evolve it over phases.

## Objectives

- Validate pure helpers (code generation, formatting, error extraction) deterministically.
- Validate integration with the OneCompiler HTTP API using mocks by default (no network in CI), with optional recordings.
- Validate async UX behavior: spinner visible during run, button disabled, error-line highlighting applied.
- Optional end-to-end smoke coverage using a deterministic E2E hook to ensure key flows work.

## Phases

- Phase 0 - Core extraction (IMPLEMENTED)
  - Extract pure, testable helpers into `src/racket_list/core.py`.
  - Add basic unit tests around these helpers.
- Phase 1 - Unit tests
  - Expand unit tests to cover edge cases and failure modes.
- Phase 2 - Integration (mocked)
  - Tests around the OneCompiler client logic using `pytest-mock` to stub network.
  - Optional: add VCR-style recordings to keep a couple of golden-path responses.
  - Note: we also maintain a small set of opt-in *live* integration tests (marked `onecompiler`) for smoke-checking real responses.
- Phase 3 - Async flow
  - Validate the async workflow around the "Check Syntax" action: spinner, disabled state, error mapping.
- Phase 4 - Playwright E2E (optional)
  - Dual-lane approach:
    - PR-safe lane (`e2e`): deterministic smoke that **does not** call OneCompiler.
    - Manual lane (`e2e_live` + `onecompiler`): optional run that may call real OneCompiler.
  - Note: Flet web UI is Flutter/canvaskit, so DOM-level drag/drop automation is unreliable.
    We use a test-only HTTP hook enabled by `E2E_TEST_MODE=1`.

### E2E hook (test-only)

When `E2E_TEST_MODE=1`, the app starts a small local HTTP server (bound to `127.0.0.1`) used by tests.

- Configure port: set `E2E_HTTP_PORT` (default used by tests: `8765`).
- Stub OneCompiler for PR-safe tests: set `E2E_STUB_ONECOMPILER=1`.
- Browser window (optional): set `E2E_OPEN_BROWSER=1` to launch a Playwright-managed browser
  with a temporary user profile (guaranteed separate window + reliable close).
  - Default behavior: PR-safe E2E uses the HTTP hook only (no browser automation).
  - Enable Playwright automation: set `E2E_USE_PLAYWRIGHT=1`.
  - Headless override (Playwright only): set `E2E_OPEN_BROWSER=0` and `E2E_HEADLESS=1`.
  - Legacy behavior (not recommended): set `E2E_USE_PLAYWRIGHT=0` to avoid Playwright.
  - Pin browser channel (Windows): `E2E_PLAYWRIGHT_CHANNEL=msedge` or `chrome`.
  - Enable harness debug logs: `E2E_DEBUG=1`.
- Endpoints:
  - `GET /e2e/state` -> returns `{ code_view, status, stub_onecompiler, lines }`
  - `POST /e2e/apply` with JSON payload:
    - `{ "action": "set_code", "code": "..." }` (legacy: sets Code View text only)
    - `{ "action": "clear" }`
    - `{ "action": "append_line" }`
    - `{ "action": "append_pill", "line_idx": 0, "pill_id": "num-1", "label": "optional" }`
    - `{ "action": "double_click_palette", "pill_id": "op-plus" }`
    - `{ "action": "set_last_interacted_line", "line_idx": 0 | null }`
    - `{ "action": "set_teaching_mode", "enabled": true | false }`
    - `{ "action": "set_palette_state", "pill_id": "num-custom"|"str-custom"|"var-custom", "label": "..." }`
    - `{ "action": "edit_pill", "line_idx": 0, "pill_idx": 0, "label": "..." }` (validated edit)
    - `{ "action": "set_pill_label_unvalidated", "line_idx": 0, "pill_idx": 0, "label": "..." }` (pre-blur simulation)
    - `{ "action": "commit_custom_number_blur", "line_idx": 0, "pill_idx": 0 }` (builder num-custom blur/commit)
    - `{ "action": "move_pill", "from_line": 0, "from_index": 0, "to_line": 0, "to_index": 0 }` (validated move)
    - `{ "action": "import_example", "key": "Group/example" }` or `{ "action": "import_example", "group_name": "Group", "example_name": "example" }`
    - `{ "action": "check_syntax" }`

  Examples authoring/catalog validation:
  - `uv run validate-examples`

## Test matrix (initial)

- generate_racket_code_for_line
  - (define var) only var
  - (define var 123) literal value
  - (define var (map x y)) function call value
  - single literal/variable (#t/#f/number/variable)
  - multi-pill -> parenthesized list
- generate_racket_code
  - multiple lines joined with newlines, empty lines skipped
  - realistic list examples
    - map: (define x (list ...)) + (map ... x)
    - filter: (define x (list ...)) + (filter ... x)
    - foldr: (define xs (list ...)) + (foldr ... ... xs)
    - cons/first/rest: basic list construction and access
- extract_error_line_index
  - matches `main.rkt:3:`
  - matches `line 7`
  - no match -> None
- beautify_stdout
  - maps #t/#f to true/false
  - trims empties; empty -> "No output."
- simplify_error_output
  - summarizes contract violation with friendly message
  - truncates long messages
- format_onecompiler_for_display
  - success -> green + Result formatting
  - failure -> red + simplified message

## CI policy

- Run Phase 0-3 on every PR.
- Keep E2E (Phase 4) as optional/nightly due to environment cost.

## Commands

- Local PR-safe pre-push gate:
  - `uv run pr-pre-push`

- PR-safe E2E:
  - `uv run run-tests --lane e2e`
- Manual/live E2E (may call OneCompiler):
  - `uv run run-tests --lane live`

---

Status: Phase 0 implemented on 2025-09-28.

Changelog:
- 2.6.2 (2026-04-05): Add `uv run pr-pre-push` to test command guidance as a single-command local PR-safe pre-push gate.
- 2.6.1 (2026-04-05): Add `import_example` E2E action to the documented hook contract and include `uv run validate-examples` for examples-catalog validation in test planning.
- 1.0.3 (2026-01-14): Expand documented E2E hook actions to match `src/main.py` and test usage.
- 1.0.2 (2026-01-11): Document E2E hook support for palette double-click append.
- 1.0.1 (2026-01-05): Update E2E browser defaults (Playwright isolated, headed by default) and document headless/legacy overrides.
- 2.0.1 (2026-01-14): Clarify PR-safe E2E runs hook-only by default; Playwright automation is opt-in.
- 2.5.2 (2026-04-04): Standardize lane commands on `uv run run-tests` (`e2e` and `live`).


