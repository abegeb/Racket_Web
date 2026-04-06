# userdocs

Title: userdocs
Version: 2.9.1
Status: Baseline
Owner: Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models).
Last updated: 2026-04-05
Summary:
Centralized documentation hub for business analysis, technical, and AI-facing docs. All docs follow semantic versioning and are tracked via the Document Registry.

Contents:
- business/ - BA documents (overview, requirements, roadmap, user stories, glossary)
- technical/ - Technical docs (architecture, build/run, code structure, ADRs, troubleshooting, contribution guide, test plan)
- ai/ - AI-facing docs (execution plan, understanding, onboarding, code map, troubleshooting)
- testing/ - Testing playbooks and lane guidance
- reference/ - External reference bundles and compatibility analyses used for curriculum alignment
- Document_Registry.md - Master index with versions and ownership

Conventions:
- Semantic versioning (SemVer): MAJOR.MINOR.PATCH
  - 0.x.y = draft, 1.0.0 = baseline approved
  - Patch for fixes/typos, minor for content additions, major for structural/intent changes
- Changelog ordering:
  - Changelogs are **newest-first** (descending by version/date).
  - Avoid inserting older 1.0.x entries after newer 1.2.x entries.
  - If a doc crosses major versions (e.g., 1.x -> 2.x), keep the older history but still newest-first.
- Story formatting (BA User Stories):
  - The canonical format is `US-...: <As a ...>` (ID, colon, story/title).
  - Do not split the story ID onto its own bullet (e.g., avoid an `- As a ...` line with `- US-...` below it).
  - Use `Maps to: REQ-...` when the story is driven by an explicit requirement.
- Traceability:
  - BA requirements (`REQ-...`) link to BA stories (`US-...`) and tests (`TEST-...`).
  - Prefer referencing tests by `TEST-...` and optionally include a pytest node id.
- Naming:
  - AI-specific docs prefix: AI_
  - BA docs prefix: BA_
  - Tech docs prefix: Tech_
- Update process:
  1) Edit the doc and bump version per SemVer
  2) Update its header (version/date/status)
  3) Update Document_Registry.md entry
  4) For new docs, use the template in `userdocs/templates/DOC_TEMPLATE.md` or VS Code snippet `newdoc`

Navigation:
- See Document_Registry.md for a complete list and versions.

Related docs:
- [Document Registry](Document_Registry.md)
- [AI Understanding](ai/AI_understand.md)
- [Tech Build & Run (UV-only)](technical/Tech_BuildRun.md)
- [Tech Milestones](technical/Tech_Milestones.md)
- [Examples Catalog Authoring Guide](../src/examples/README.md)
- [Racket List Reference Bundle](reference/racket_list_reference/README.md)

Changelog:
- 2.9.1 (2026-04-05): Add direct navigation to examples catalog authoring guide (`src/examples/README.md`) and refresh metadata date/version.
- 2.5.3 (2026-04-04): Add reference documentation area and link to Racket list compatibility bundle.
- 2.5.1 (2026-04-01): Refresh hub wording, fix encoding artifacts, and clarify section purpose for business/technical/ai/testing docs.
- 1.1.0 (2025-12-21): Add milestone navigation and refresh hub metadata.
- 1.0.0 (2025-09-27): Baseline after review; mention templates/snippet for new docs.
- 0.1.1 (2025-09-27): Added Related docs and Changelog sections.
- 0.1.0 (2025-09-27): Initial draft.



