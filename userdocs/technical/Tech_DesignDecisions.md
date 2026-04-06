# Tech Design Decisions (ADR)

Title: Tech Design Decisions (ADR)
Version: 2.7.0
Status: Baseline
Owner: Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models).
Last updated: 2026-03-28
Summary:
Key decisions, context, and trade-offs.

## ADR-001: Use UV as the only toolchain for run/build
- Context: Simplicity, reproducibility, single manifest (pyproject.toml)
- Decision: All commands use `uv ...`; no other managers documented
- Status: Accepted
- Consequences: Clear guidance; fewer environment issues

## ADR-002: Use Flet for cross-platform UI
- Context: Python-first, desktop + web targets
- Decision: Build UI with Flet and its Flutter-backed pipeline
- Status: Accepted
- Consequences: Fast iterations; Flutter scaffolding in build/

## ADR-003: Store web build in docs/
- Context: GitHub Pages hosting from root/docs
- Decision: `flet build web --output docs`
- Status: Accepted
- Consequences: Easy deploy; keep docs/ tracked

Related docs:
- [BA Roadmap](../business/BA_Roadmap.md)
- [Tech Build & Run (UV-only)](Tech_BuildRun.md)
- [Document Registry](../Document_Registry.md)

Changelog:
- 1.0.1 (2025-12-21): Build-chapter review; no decision changes.
- 1.0.0 (2025-09-27): Baseline after review.
- 0.1.1 (2025-09-27): Added Related docs and Changelog sections.
- 0.1.0 (2025-09-27): Initial draft.

