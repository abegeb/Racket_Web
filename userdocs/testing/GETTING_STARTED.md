# Testing: Getting Started

Title: Testing: Getting Started
Version: 2.6.6
Status: Baseline
Owner: Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models).
Last updated: 2026-04-05
This guide shows how to set up and run tests locally using UV, including optional E2E smoke checks.

## Install dev dependencies

We manage dev deps via UV. From the repo root:

```
uv sync
```

This installs pytest, pytest-asyncio, pytest-cov, pytest-mock, and Playwright python bindings.

If you want to run Playwright locally, install browsers (optional):

```
uv run playwright install
```

On Windows cmd.exe, the above commands work as-is.

## Run tests

Canonical command (full non-live lane):

```
uv run run-tests
```

Single-command local pre-push gate (PR-safe):

```
uv run pr-pre-push
```

Examples catalog validation only:

```
uv run validate-examples
```

Run strict examples-loader tests (authoring XML rules + parser validation):

```
uv run run-tests -- tests/test_examples_loader.py -q
```

Run all tests with coverage:

```
uv run run-tests --lane all --coverage
```

Run branch coverage gate for animation/trace modules (default threshold 85%):

```
uv run run-tests --lane core --coverage-gate-animation-trace
```

Override the gate threshold (example: 80%):

```
uv run run-tests --lane core --coverage-gate-animation-trace --coverage-branch-threshold 80
```

Run a subset (example):

```
uv run run-tests -- tests/test_core.py -q
```

### Live OneCompiler tests (network required)

Some tests call the real OneCompiler API over the network (see `tests/test_onecompiler_live.py`). These are marked with the `onecompiler` pytest marker and are intended for local/manual runs only.

Live policy in this repo is intentionally minimal:

- keep only a small smoke subset for live OneCompiler checks,
- keep primary correctness coverage in non-live unit/integration tests.

- If there is no network connectivity or OneCompiler is unreachable, these tests will be skipped automatically.
- Use this to run the live/manual lane:

```
uv run run-tests --lane live
```

## Optional E2E tests

RacketList has a **PR-safe** E2E lane and an **optional manual/live** lane:

- `e2e`: PR-safe smoke tests (no real OneCompiler calls)
- `e2e_live`: manual smoke tests that may call real OneCompiler

Run PR-safe E2E:

```
uv run run-tests --lane e2e
```

By default, PR-safe E2E uses the test-only HTTP hook (no browser automation).
This keeps the PR-safe lane fast and deterministic.

To enable browser automation (optional):

```bat
set E2E_USE_PLAYWRIGHT=1
```

To force headless mode (browser automation only):

```bat
set E2E_OPEN_BROWSER=0
set E2E_HEADLESS=1
```

### E2E with a real browser window (auto-close)

If you want to actually see the app open during the test run and ensure all tabs/windows
are closed afterwards, use the Playwright-managed browser mode.

Note: `E2E_OPEN_BROWSER=1` uses a Playwright persistent context with a temporary
browser profile to ensure it never reuses your already-open browser window.

If you want to force the legacy non-Playwright behavior (not recommended), set
`E2E_USE_PLAYWRIGHT=0`.

On Windows cmd.exe (each `set` must be on its own line):

```bat
cd /d "f:\Z Uni\Semester 02\Project (Racket List)\racket-list"
set E2E_OPEN_BROWSER=1
set E2E_HEADLESS=0
set E2E_USE_PLAYWRIGHT=1
set E2E_PLAYWRIGHT_BROWSER=chromium
set E2E_PLAYWRIGHT_CHANNEL=msedge
uv run run-tests --lane e2e
```

Troubleshooting (optional):

```bat
set E2E_DEBUG=1
```

### Convenience scripts

To avoid copy/paste issues with environment variables:

```bat
scripts\run_e2e_headless.cmd
```

```bat
scripts\run_e2e_browser.cmd
```

Run the manual/live lane:

```
uv run run-tests --lane live
```

Notes:
- E2E uses a test-only HTTP hook enabled by `E2E_TEST_MODE=1`.
- Tests set `E2E_HTTP_PORT` and can set `E2E_STUB_ONECOMPILER=1` for PR-safety.
- PR-safe E2E examples-import tests use test-owned fixtures via `RACKETLIST_EXAMPLES_DIR` (not mutable `src/examples/*.xml`).

## Release sweep

Run this full command sequence before cutting a release:

```
uv run check-syntax
uv run validate-examples
uv run run-tests --lane all --coverage
uv run build-web
```

## Folder layout

- src/racket_list/core.py - Phase 0 helpers (pure, unit-tested)
- tests/ - pytest suite (to be added in Phase 1+)
- userdocs/testing/ - this documentation

## Notes

- CI should avoid real network calls. Integration tests must mock OneCompiler or use prerecorded responses.
- E2E is optional and can be flaky on shared runners. Prefer local/manual or nightly execution.

## Test IDs (standard)

We use stable Test IDs so requirements and stories can reference tests without relying on fragile line numbers.

Preferred reference order:
1) `TEST-...` (stable, human-readable)
2) pytest node id (stable enough; helps developers run exactly one test)

Format:
`TEST-<LEVEL>-<AREA>-<NNN>`

Decoding guide:
- `TEST`: test artifact
- `<LEVEL>`: test level
	- `UNIT` = pure helpers / no UI
	- `INT` = integration (mocked network, module integration)
	- `E2E` = end-to-end via test-only hook / Playwright
	- `LIVE` = live network/manual lane
- `<AREA>`: feature area under test
	- `BLD` = builder interactions (insert/move/remove/validation)
	- `CODE` = code generation/code view
	- `RUN` = run-mode gating and run panel
	- `NUM` = custom numbers (single + bulk)
	- `VAR` = custom variable rules
	- `STR` = custom string rules
	- `LST` = list constraints
	- `E2EHOOK` = E2E hook contract
- `<NNN>`: 3-digit sequence number within a level+area

Rules:
- Each test function gets at most one `TEST-...` ID (in its docstring or a central mapping table).
- IDs never change; if a test is replaced, keep the ID on the replacement.
- Referencing tests from BA docs should use `TEST-...` + optionally include the pytest node id.

Changelog:
- 2.6.6 (2026-04-06): Document test-owned examples fixture routing for PR-safe E2E imports (`RACKETLIST_EXAMPLES_DIR`).
- 2.6.5 (2026-04-05): Add animation/trace branch-coverage gate command (`--coverage-gate-animation-trace`) and threshold override option (`--coverage-branch-threshold`).
- 2.6.4 (2026-04-05): Clarify minimal live OneCompiler policy (small smoke-only subset) and reinforce non-live unit/integration as the primary correctness layer.
- 2.6.3 (2026-04-05): Add `uv run pr-pre-push` as the recommended single-command local PR-safe pre-push gate.
- 2.6.2 (2026-04-05): Add strict examples-loader test command and release command sweep (syntax, examples validation, full coverage lane, web build).
- 2.6.1 (2026-04-05): Add examples-catalog validation command (`uv run validate-examples`) to local testing workflow.
- 1.1.0 (2026-01-14): Add standardized TEST ID convention (levels/areas) for traceability.
- 1.0.1 (2026-01-05): Update E2E defaults (Playwright isolated, headed by default) and document headless override and legacy toggle.
- 2.0.1 (2026-01-14): Clarify PR-safe E2E runs via HTTP hook by default; browser automation is opt-in.
- 2.5.2 (2026-04-04): Standardize test execution on the canonical `uv run run-tests` command and lane presets.


