# Tech Build & Run (UV-only)

Title: Tech Build & Run (UV-only)
Version: 2.7.5
Status: Baseline
Owner: Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models).
Last updated: 2026-04-05
Summary:
Canonical run and build instructions using UV only.

## Run
Desktop:
```cmd
uv run flet run
```
Web:
```cmd
uv run flet run --web
```
Optional: prepare local environment (for tooling and faster runs):
```cmd
uv sync
```

## Test
Canonical pytest entrypoint:
```cmd
uv run run-tests
```
Catalog validation is run before pytest in the `run-tests` entrypoint.

Validate examples catalog only:
```cmd
uv run validate-examples
```
Examples authoring guide:
- `src/examples/README.md`
Lane presets:
```cmd
uv run run-tests --lane core
uv run run-tests --lane e2e
uv run run-tests --lane live
uv run run-tests --lane all --coverage
```
Targeted file run (example):
```cmd
uv run run-tests -- tests/test_core.py -q
```

Single-command local pre-push gate (PR-safe):

```cmd
uv run pr-pre-push
```

## Build
Sync dev dependencies first (for Flet build tooling):
```cmd
uv sync
```
Web (GitHub Pages target):
```cmd
uv run build-web
```
`build-web` runs examples catalog validation first and fails fast if teacher-authored examples are invalid.
Default behavior in this repo:
- output: `docs`
- base URL: not forced by the `build-web` wrapper

Base URL source for this repository:
- GitLab CI (`.gitlab-ci.yml`) derives `--base-url` from `CI_PAGES_URL`.
	- Root URL pages -> `/`
	- Project-path pages -> `/<project-path>/`
- GitHub Actions (`.github/workflows/pages.yml`) is available as an alternative Pages pipeline.
	- Current workflow trigger: push to `main` and manual `workflow_dispatch`.
	- Build step sets `BASE_URL=/${{ github.event.repository.name }}/` and runs `uv run build-web -- --output docs --base-url "${BASE_URL}"`.
- Local runs can pass explicit base URL when required.

Zoom behavior note:
- Native desktop runs provide in-app zoom controls.
- Web runs/builds rely on browser-native zoom controls (no in-app web zoom control).

Override when building for another repo path:
```cmd
uv run build-web -- --base-url "/<repo-name>/"
```
Windows:
```cmd
uv run flet build windows -v
```
macOS:
```cmd
uv run flet build macos -v
```
Linux:
```cmd
uv run flet build linux -v
```
Android:
```cmd
uv run flet build apk -v
```
iOS:
```cmd
uv run flet build ipa -v
```

## Release-readiness checklist

Run this full sweep before a release cut:

```cmd
uv run check-syntax
uv run validate-examples
uv run run-tests --lane all --coverage
uv run build-web
```

## Troubleshooting
- If builds fail due to missing extras: ensure `uv sync` ran.
- Wrong Uni GitLab Pages base path: verify CI resolves `BASE_URL` correctly from `CI_PAGES_URL`; for local publish use `uv run build-web -- --base-url "/<repo-name>/"`.
- If web build loads `python-worker.js` but fails with `ModuleNotFoundError: No module named 'flet'` or `flet_js.send is not a function`, delete `build/.hash/package` or use `uv run build-web`, then rebuild.
- If a deployed web build shows `Network Error: unknown url type: https` on Check Syntax/Run, rebuild and redeploy from the latest code, then hard-refresh/unregister the old service worker.
- If local web run (`uv run flet run --web`) shows `Network Error: Failed to fetch` on Check Syntax/Run, localhost routing uses direct `ONECOMPILER_API_URL`; verify direct API reachability plus browser/network policy.
- If a deployed/static web build shows `Network Error: Failed to fetch` on Check Syntax/Run, non-local routing uses `ONECOMPILER_WEB_PROXY_URL`; verify proxy reachability and CORS/origin allow rules.
- If artifacts stale: clean `build/` and rebuild.
- OneCompiler network: the syntax check calls `https://onecompiler.com/api/code/exec`; ensure internet access and retry if timeouts occur.

## Configuration (.env)
- Copy `.env.example` to `.env` in repo root to override defaults.
- Runtime note: `src/main.py` reads `.env` (not `.env.example`) for local runs.
- OneCompiler settings can be overridden with env vars:
  - `ONECOMPILER_API_URL`
  - `ONECOMPILER_WEB_PROXY_URL`
  - `ONECOMPILER_STATIC_ID`
  - `ONECOMPILER_TIMEOUT_SEC`
- Web routing behavior:
	- Local origins (`localhost`, `127.*`) use `ONECOMPILER_API_URL` directly.
	- Non-local/deployed origins use `ONECOMPILER_WEB_PROXY_URL` (default fallback when unset).
- Current default web proxy endpoint in config: `https://racket-compiler.abegeb07.workers.dev`
- For static web builds (GitHub Pages), set a full URL with scheme:
	- Example: `ONECOMPILER_WEB_PROXY_URL=https://racket-compiler.abegeb07.workers.dev`
	- Reference worker implementation: `scripts/cloudflare-worker/onecompiler-proxy.js`
	- Setup notes: `scripts/cloudflare-worker/README.md`
- For local web runs, `ONECOMPILER_WEB_PROXY_URL` is optional because localhost origins use direct API routing.
- Toggle OneCompiler response logging to `storage/temp/onecompiler_responses.log`:
	- `LOG_ONECOMPILER=0` (default): disabled
	- `LOG_ONECOMPILER=1`: enabled
	- Note: `.env` is not auto-loaded by Python; load it via your shell/CI, or set env vars directly.

Related docs:
- [AI Understanding](../ai/AI_understand.md)
- [Tech Troubleshooting](Tech_Troubleshooting.md)
- [Document Registry](../Document_Registry.md)

Changelog:
- 2.7.5 (2026-04-05): Document `uv run pr-pre-push` as the canonical single-command local PR-safe pre-push gate.
- 2.7.4 (2026-04-05): Add examples authoring guide reference (`src/examples/README.md`) and a release-readiness command checklist (syntax, examples validation, full tests, web build).
- 2.7.3 (2026-04-05): Add `uv run validate-examples` command and document examples validation gate in both `run-tests` and `build-web` workflows.
- 2.7.2 (2026-04-05): Restore GitHub Pages workflow trigger documentation to `saviour` branch with manual `workflow_dispatch`.
- 2.7.1 (2026-04-05): Update GitHub Pages trigger branch to `main` and document native-only in-app zoom vs browser-native web zoom behavior.
- 2.5.4 (2026-04-04): Add canonical test command guidance via `uv run run-tests` with lane presets and targeted passthrough example.
- 2.5.3 (2026-04-03): Add GitHub Actions Pages workflow as an alternative to GitLab CI, including current trigger and base-url behavior.
- 2.5.2 (2026-04-02): Update CI base-url guidance: GitLab Pages path is derived dynamically from `CI_PAGES_URL` instead of hardcoded `/racket-list/`.
- 2.5.1 (2026-04-02): Clarify base-url ownership: `build-web` does not enforce `--base-url`; CI sets `/racket-list/` and local builds may override explicitly.
- 2.4.1 (2026-03-18): Document host-aware web routing for local vs deployed web runs and split `Failed to fetch` guidance by active route.
- 2.3.2 (2026-03-17): Update `Failed to fetch` troubleshooting for default proxy-fallback behavior and document current default proxy endpoint.
- 2.3.1 (2026-03-17): Clarify `.env` vs `.env.example` runtime behavior and add local verification guidance for proxy URL format.
- 2.3.0 (2026-03-17): Add static-web proxy configuration guidance for `Failed to fetch` and document Cloudflare Worker reference files.
- 2.2.0 (2026-03-16): Default web build command to `uv run build-web` for `/racket-list/`; add override guidance and web deploy troubleshooting note.
- 2.1.0 (2026-03-15): Add `build-web` wrapper to clear stale Flet Pyodide package hash before web builds; document the `ModuleNotFoundError: flet` workaround.
- 1.2.1 (2025-12-21): Clarify `.env` is not auto-loaded; keep config guidance env-var based.
- 1.2.0 (2025-12-21): Refresh run/build notes for milestone; document OneCompiler env overrides.
- 1.1.0 (2025-09-28): Document OneCompiler logging toggle; add `.env.example`.
- 1.0.1 (2025-09-27): Note OneCompiler network dependency for syntax checks.
- 1.0.0 (2025-09-27): Baseline after review.
- 0.1.1 (2025-09-27): Added Related docs and Changelog sections.
- 0.1.0 (2025-09-27): Initial draft.

