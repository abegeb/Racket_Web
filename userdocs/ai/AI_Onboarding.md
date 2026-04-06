# AI Onboarding

Title: AI Onboarding
Version: 2.6.1
Status: Baseline
Owner: GitHub Copilot (co-owned/reviewed by Suharda Silva & Gebrekidan Berhe) - a mix of GPT, Claude, and Gemini models.
Last updated: 2026-04-05
Summary:
Quick start for AI agents: repo map, safe operations, and common workflows.

## Repo map (essentials)
- `pyproject.toml` - single manifest; dependencies and Flet config.
- `src/main.py` - core Flet app, drag-and-drop builder, code view, validation glue.
- `src/racket_list/rules.py` - drop/sequence validation and program-level checks.
- `src/racket_list/pills.py` - pill catalog templates (`PILLS`).
- `src/racket_list/config.py` - central config (OneCompiler settings + env overrides).
- `docs/` - web build output (served by GitHub Pages).
- `build/` - platform scaffolding and artifacts created by Flet.
- `userdocs/` - documentation hub (this file included).

## Agent startup checklist (required)
- Read `userdocs/` AI docs first (especially this file and `AI_understand.md`).
- Read `pyproject.toml` before coding and use it as source of truth for:
  - Python supported range (`requires-python`)
  - Flet version (`dependencies` and dev extras)
  - Playwright version (dev dependency)
- Read `userdocs/reference/racket_list_reference/README.md` and `userdocs/reference/racket_list_reference/Racket_List_Compatibility_Report.md` for Racket-list version context and semantic source-of-truth notes.
- When touching Flet UI APIs, confirm signatures/parameters against relevant official Flet docs before editing.

### Recommended prompt for new agents
Read userdocs and project documentation to understand project structure and workflow. Also read pyproject.toml first and use it as the version source of truth (Python/Flet/Playwright). Use userdocs/reference/racket_list_reference as semantic source-of-truth for Racket-list behavior and versions. Verify any Flet API changes against official Flet docs before coding.

## Safe operations policy
- Use only UV commands for run/build:
  - `uv run flet run`, `uv run flet run --web`, `uv sync`, `uv run flet build ...`
- Don't introduce alternate package managers or global tooling.
- Avoid network calls from app code unless explicitly requested.
- Always present an implementation/change plan before editing any files.
- Only apply changes after explicit user approval of the plan.
- If requirements are unclear, pause and ask clarifying questions; do not guess.
- Keep edits small and reversible; update relevant docs on change.

## Common tasks
- Run desktop: `uv run flet run`
- Run web: `uv run flet run --web`
- Build web: `uv sync` then `uv run flet build web --output docs --base-url "/<repo-name>/"`
- Build desktop: `uv sync` then `uv run flet build windows -v` (or macos/linux)

## When to update docs
- On changes to dependencies, run/build commands, app path, or structure.
- Update AI_understand.md and Tech_BuildRun.md; bump versions in headers and Document_Registry.

## Contacts & ownership
- Product/BA: Suharda Silva
- Tech: Suharda Silva
- AI: Copilot (operational drafts), Suharda Silva (approval)

Related docs:
- [AI Understanding](AI_understand.md)
- [Tech Contribution Guide](../technical/Tech_ContributionGuide.md)
- [Document Registry](../Document_Registry.md)

Changelog:
- 2.6.1 (2026-04-05): Add mandatory startup checklist for version source-of-truth (`pyproject.toml`), Racket reference source (`userdocs/reference/racket_list_reference`), and relevant Flet API documentation checks.
- 1.0.1 (2025-12-21): Update repo map for module split (`rules.py`, `pills.py`, `config.py`).
- 1.0.2 (2026-01-04): Add plan-first and approval-gated change policy.
- 1.0.0 (2025-09-27): Baseline after review.
- 0.1.1 (2025-09-27): Added Related docs and Changelog sections.
- 0.1.0 (2025-09-27): Initial draft.



