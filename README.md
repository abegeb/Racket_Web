# RacketList app

Current release: 3.4.5

RacketList is a Flet-based expression-builder app for learning list-oriented
Racket operations with optional run-trace visualization.

For full project docs, start at `userdocs/README.md`.

## Release notes

- 3.4.5: Beginner mode range handling refined for teaching constraints. Literal range inputs now reject negatives and step 0 in beginner mode, and builder insertion paths normalize end values to keep range output length within 7. Conditions palette now keeps a dedicated parity pill (`even?`/`odd?`) and a separate type/sign predicate pill.
- 3.4.0: Examples Loader polish + stricter examples XML enforcement. Loader UI now uses grouped flat list navigation and immediate builder refresh on import. Examples authoring now strictly enforces doc-wrapper and paired example-tag rules.
- 3.3.3: Web in-app zoom controls were cleanly removed to restore fluid browser-native scaling behavior on deployed web builds; native desktop in-app zoom remains available.
- 3.3.2: Zoom behavior normalized across runtimes. Browser/Pyodide attempts
  in-app zoom is available on native desktop runtime only; web builds use
  browser-native zoom controls and do not expose in-app zoom.

## README scope

This root README is a quick start only. Detailed references are intentionally
centralized to avoid duplication drift.

- Build/run details: `userdocs/technical/Tech_BuildRun.md`
- Testing lanes and markers: `tests/README.md` and `userdocs/testing/GETTING_STARTED.md`
- Examples authoring/editing: `src/examples/README.md`
- Cloudflare Worker proxy setup: `scripts/cloudflare-worker/README.md`

## Run

Desktop:

```cmd
uv run flet run
```

Web:

```cmd
uv run flet run --web
```

## Test

Canonical command:

```cmd
uv run run-tests
```

Examples catalog validation:

```cmd
uv run validate-examples
```

Single-command local pre-push gate:

```cmd
uv run pr-pre-push
```

Named stable lanes:

```cmd
uv run run-tests --lane core
uv run run-tests --lane e2e
uv run run-tests --lane live
```

## Build

Web (GitHub Pages):

```cmd
uv run build-web
```

Note:

- The local `build-web` wrapper in `src/racket_list/_scripts.py` sets default output to `docs`.
- It does not force a default `--base-url`; pass one explicitly when needed.
- GitLab CI derives `--base-url` from `CI_PAGES_URL` in `.gitlab-ci.yml`.
  - Root-hosted Pages URL -> `/`
  - Project-path Pages URL -> `/<project-path>/`
- GitHub Actions Pages workflow is also available in `.github/workflows/pages.yml`.
  - Current trigger is push to `saviour` plus manual `workflow_dispatch`.
  - It builds with `uv run build-web -- --output docs --base-url "/${{ github.event.repository.name }}/"`.

For forks or alternate Pages paths:

```cmd
uv run build-web -- --base-url "/your-repo-name/"
```

Platform builds:

```cmd
uv run flet build windows -v
uv run flet build macos -v
uv run flet build linux -v
uv run flet build apk -v
uv run flet build ipa -v
```

## Web OneCompiler note

Desktop runs call OneCompiler directly. Web builds run in-browser, so CORS
applies. If Evaluation/Status shows `Network Error: Failed to fetch`, configure
a proxy and set:

```env
ONECOMPILER_WEB_PROXY_URL=https://<your-worker>.workers.dev
```
