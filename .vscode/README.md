# VS Code Workspace Tasks

This folder contains project-level VS Code task definitions for UV-based workflows.

## Recommended test tasks

- Run Tests (Default): `uv run run-tests`
  - Runs the default non-live regression lane (`pr`).
- Run Tests (Core): `uv run run-tests --lane core`
  - Runs fast non-E2E checks.
- Run Tests (E2E PR-safe): `uv run run-tests --lane e2e`
  - PR-safe E2E lane.
- Run Tests (Live): `uv run run-tests --lane live`
  - Optional live-network lane.
- Run Tests (Coverage): `uv run run-tests --lane all --coverage`

## Run and build tasks

- Run App (Desktop): `uv run flet run`
- Run App (Web): `uv run flet run --web`
- UV Sync: `uv sync`
- Check Syntax (AST): `uv run check-syntax`
- Compile .pyc: `uv run compile-pyc`
- Build Web (docs): `uv run build-web`

## Notes

- Tasks are intentionally standardized to keep local, CI, and docs workflows aligned.
- If `uv run <script>` fails on Windows due to file locks, use `uv run --no-sync` where appropriate.
