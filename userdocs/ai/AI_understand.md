# AI Understanding

Title: AI Understanding
Version: 2.6.1
Status: Baseline
Owner: GitHub Copilot (co-owned/reviewed by Suharda Silva & Gebrekidan Berhe) - a mix of GPT, Claude, and Gemini models.
Last updated: 2026-04-05
Summary:
Concise understanding of the project structure, purpose, and UV-only run/build steps to enable AI agents to work safely and effectively.

## What this project is
- A Python + Flet application that lets users build Racket expressions visually using drag-and-drop "pills" (functions, operators, variables, literals).
- The UI shows:
  - An Expression Builder with multiple lines and reordering.
  - A live "Code View" that renders the generated Racket code.
  - A "Check Syntax" action with local checks (parentheses balance) and an optional live OneCompiler check.
- Targets both desktop (native window) and web (PWA) via Flet's build pipeline.

## Key structure
- pyproject.toml: Project metadata and dependencies (flet), Flet config, app path.
- src/main.py: App entry point and UI glue (drag-drop, layout, code view, syntax checks).
- src/racket_list/pills.py: Pill catalog templates (`PILLS`).
- src/racket_list/rules.py: Grammar + program validation (single source of truth).
- src/racket_list/config.py: Centralized runtime configuration (OneCompiler settings via env vars).
- docs/: Prebuilt web output (for GitHub Pages hosting).
- build/: Tooling/artifacts produced by Flet builds.
- storage/: Placeholder for app data.
- uv.lock: Locked dependency versions for reproducible runs.

## How to run (UV only)
- Desktop:
```cmd
uv run flet run
```
- Web:
```cmd
uv run flet run --web
```

## Notes
- OneCompiler: The app performs a real network call to the OneCompiler exec API when you click "Check Syntax".
  Local checks run first; OneCompiler is used for evaluation/error feedback.
- Optional (prepare local env):
```cmd
uv sync
```
Then run:
```cmd
uv run flet run
uv run flet run --web
```

## How to build (UV only)
- Sync dev dependencies first for build tooling:
```cmd
uv sync
```
- Web (GitHub Pages, outputs to docs/):
```cmd
uv run flet build web --output docs --base-url "/<repo-name>/"
```
- Windows:
```cmd
uv run flet build windows -v
```
- macOS:
```cmd
uv run flet build macos -v
```
- Linux:
```cmd
uv run flet build linux -v
```
- Android:
```cmd
uv run flet build apk -v
```
- iOS:
```cmd
uv run flet build ipa -v
```

## Source of truth
- Manifest: `pyproject.toml`
- Entry: `src/main.py`

### Version and compatibility source of truth (always check first)
- Python support range: read `requires-python` in `pyproject.toml`.
- Flet runtime/dev versions: read `dependencies` and dev dependency group in `pyproject.toml`.
- Playwright test version: read dev dependency group in `pyproject.toml`.
- Racket-list semantics and compatibility source: `userdocs/reference/racket_list_reference/README.md` and `userdocs/reference/racket_list_reference/Racket_List_Compatibility_Report.md`.
- Flet API usage policy: before editing UI code, verify relevant API signatures in official Flet docs for the pinned project version.

Other important modules:
- Pill catalog: `src/racket_list/pills.py`
- Rulebook: `src/racket_list/rules.py`
- Config: `src/racket_list/config.py`

## Update triggers
- Any change to Flet/UV versions, run/build commands, or app path should trigger an update to this doc and the Tech_BuildRun.md.

- Any change touching UI controls should be checked against official Flet docs and kept compatible with versions pinned in `pyproject.toml`.


- 2.5.0 (2026-03-28): Baseline release alignment. Unified project package and userdocs to v2.5.0.
Related docs:
- [AI Execution Plan](AI_exeplan.md)
- [Tech Build & Run (UV-only)](../technical/Tech_BuildRun.md)
- [Document Registry](../Document_Registry.md)

Changelog:
- 2.6.1 (2026-04-05): Add explicit version/compatibility source-of-truth guidance for Python/Flet/Playwright plus Racket reference bundle and Flet-doc verification requirement.
- 1.1.0 (2025-12-21): Update structure section to include `pills.py`, `rules.py`, and `config.py`.
- 1.0.2 (2025-12-21): Clarified that "Check Syntax" can call the live OneCompiler API after local checks.
- 1.0.1 (2025-09-27): Added Related docs and Changelog sections.
- 1.0.0 (2025-09-27): Initial baseline created.



