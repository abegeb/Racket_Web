# Tech Contribution Guide

Title: Tech Contribution Guide
Version: 2.7.1
Status: Baseline
Owner: Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models).
Last updated: 2026-04-05
Summary:
Working practices, branching, PRs, and documentation/versioning expectations.

## Branching model
- Personal branches -> Dev -> Test -> Main (see README workflow)

## PR checklist
- [ ] Runs locally via `uv run flet run` (desktop and/or web as applicable)
- [ ] Implementation plan is documented and approved before changes (when non-trivial)
- [ ] Docs updated if commands/structure changed
- [ ] Versions bumped in changed docs; registry updated
- [ ] Scope is minimal and well-described

## Style & docs
- Keep UV-only commands for run/build
- Add or update headers with SemVer, owner, and date
- Keep changes atomic and reference related docs/issues
- Prefer names that reflect real runtime shape/behavior
- For mutable wrappers/containers (for example `SimpleNamespace`, dict state holders), use suffixes like `_ref` or `_state` instead of value-like names such as `_idx`/`_id`
- Keep canonical product terminology consistent in code and docs (for this project: "beginner mode"); preserve aliases only for backward compatibility

Related docs:
- [AI Onboarding](../ai/AI_Onboarding.md)
- [Document Registry](../Document_Registry.md)
- [Tech Test Plan](Tech_TestPlan.md)

Changelog:
- 2.7.1 (2026-04-05): Add naming-convention guidance for state/container variables (`_ref`/`_state`) and beginner-mode terminology consistency.
- 1.0.1 (2025-12-21): Build-chapter review; align checklist with current docs workflow.
- 1.0.2 (2026-01-04): Require an approved implementation plan before non-trivial changes.
- 1.0.0 (2025-09-27): Baseline after review.
- 0.1.1 (2025-09-27): Added Related docs and Changelog sections.
- 0.1.0 (2025-09-27): Initial draft.



