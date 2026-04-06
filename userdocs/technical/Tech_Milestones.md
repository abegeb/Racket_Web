# Tech Milestones

Title: Tech Milestones
Version: 2.7.0
Status: Baseline
Owner: Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models).
Last updated: 2026-04-04
Summary:
Build-chapter style milestones capturing shipped functionality and notable refactors.

## Build Chapter: 2025-12-21 (Milestone)
Scope: Expression-builder correctness and extensibility improvements.

Delivered:
- Grammar enforcement via `src/racket_list/rules.py` used by UI drag/drop and hint dots.
- Beginer mode toggle enforcing homogeneous list elements (optional).
- Custom editable pills:
  - `num-custom`: validated numeric input; palette state persists; drag payload stays in sync.
  - `str-custom`: max-5 chars; stored as quoted Racket string; drop-time validation.
  - `var-custom`: max-5 chars; validates conservative variable naming; drop-time validation.
- Predicate UX:
  - `even?`/`odd?` grouped as a dropdown pill.
  - `empty?` is its own pill.
- Dropdown UX stabilization:
  - Palette shows dropdown pills as non-interactive previews.
  - Builder uses real dropdowns and normalizes placeholder values to valid options.
- Refactors for maintainability:
  - OneCompiler constants moved into `src/racket_list/config.py` with env-var overrides.
  - Pill catalog moved into `src/racket_list/pills.py`.

Verification:
- Unit tests: `uv run run-tests`.

Related docs:
- [Tech Architecture](Tech_Architecture.md)
- [Tech Build & Run (UV-only)](Tech_BuildRun.md)
- [BA User Stories](../business/BA_UserStories.md)
- [Document Registry](../Document_Registry.md)

## Build Chapter: 2026-01-14 (2.0.0 Baseline)
Scope: Documentation baseline cut and traceability hardening.

Delivered:
- Standardized artifact IDs and traceability:
  - Requirements: `REQ-<DOMAIN>-<TYPE>-<NNN>`
  - User stories: `US-<DOMAIN>-<EPIC>-<NNN>`
  - Tests: `TEST-<LEVEL>-<AREA>-<NNN>`
- Full-coverage BA traceability table linking `REQ` <-> `US` <-> `TEST` (+ pytest node ids where helpful).
- Documentation conventions normalized:
  - Changelogs newest-first (descending).
  - BA user stories normalized to `ID: story` formatting.

Verification:
- Doc-only change; optional sanity: `uv run run-tests`.

Changelog:
- 2.5.3 (2026-04-04): Replace remaining direct pytest command examples with canonical `uv run run-tests` references.
- 2.5.2 (2026-04-04): Standardize milestone wording to beginer mode naming.
- 2.0.0 (2026-01-14): Add Build Chapter 2.0.0 baseline milestone entry and align header for the major doc release.
- 1.0.0 (2025-12-21): Initial milestone entry for current build chapter.



