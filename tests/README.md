# tests

This folder contains unit tests, integration-style helper tests, and PR-safe E2E
tests that drive the app through the local E2E HTTP hook.

## Primary lanes

Stable non-E2E, non-live:

```cmd
uv run run-tests --lane core
```

PR-safe E2E (non-live):

```cmd
uv run run-tests --lane e2e
```

Full non-live suite:

```cmd
uv run run-tests
```

Single-command local pre-push gate:

```cmd
uv run pr-pre-push
```

Examples catalog validation only:

```cmd
uv run validate-examples
```

Examples loader targeted tests:

```cmd
uv run run-tests -- tests/test_examples_loader.py -q
```

## Live-network lanes (optional)

These can hit real OneCompiler/network endpoints and are optional in CI-safe flows.

Live coverage policy in this repo is intentionally minimal (sanity-level only):

- One direct OneCompiler API smoke test
- One E2E live check-syntax path smoke test

```cmd
uv run run-tests --lane live
```

## OneCompiler Smoke Fixtures (non-live)

Frozen trace fixtures used for deterministic non-live smoke coverage:

- Dataset: `tests/fixtures/onecompiler_trace_smoke_snapshots.json`
- Validation tests: `tests/test_onecompiler_smoke_fixtures_nonlive.py`

Run smoke fixture validation only:

```cmd
uv run run-tests -- tests/test_onecompiler_smoke_fixtures_nonlive.py -q
```

Manual optional live capture utility (writes a separate captured file by default):

```cmd
uv run --no-sync python scripts/capture_onecompiler_trace_snapshots.py
```

Optional args:

```cmd
uv run --no-sync python scripts/capture_onecompiler_trace_snapshots.py --in tests/fixtures/onecompiler_trace_smoke_snapshots.json --out tests/fixtures/onecompiler_trace_smoke_snapshots.captured.json --timeout 30
```

## Notes

- Test markers are defined in `pyproject.toml` under `[tool.pytest.ini_options]`.
- For broader testing guidance, see `userdocs/testing/GETTING_STARTED.md`.
- Pytest E2E runs are forced to non-visible/headless mode by default to avoid opening tabs in a user browser session.
- Visible browser runs are opt-in only: set `E2E_ALLOW_VISIBLE=1` together with `E2E_OPEN_BROWSER=1`.
- Live-network tests are kept to the absolute minimum necessary and should not replace non-live unit/integration coverage.
- The smoke fixture workflow keeps PR-safe lanes non-live: capture once manually, then freeze snapshots for deterministic regression coverage.

## Release-readiness quick sweep

```cmd
uv run check-syntax
uv run validate-examples
uv run run-tests --lane all --coverage
uv run build-web
```

For day-to-day PR-safe local checks, prefer `uv run pr-pre-push`.