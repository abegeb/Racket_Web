# Document Registry

Title: Document Registry
Version: 2.9.25
Status: Baseline
Owner: Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models).
Last updated: 2026-04-06

Summary:
Single source of truth for all documentation artifacts, their current versions, owners, and quick notes.

## Index

| Path | Title | Version | Owner | Purpose |
|------|-------|---------|-------|---------|
| userdocs/README.md | userdocs | 2.9.1 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | Overview, conventions, templates/snippet |
| userdocs/ai/AI_exeplan.md | AI Execution Plan | 2.6.0 | GitHub Copilot (co-owned/reviewed by Suharda Silva & Gebrekidan Berhe) - a mix of GPT, Claude, and Gemini models. | Plan to create/maintain docs |
| userdocs/ai/AI_understand.md | AI Understanding | 2.6.1 | GitHub Copilot (co-owned/reviewed by Suharda Silva & Gebrekidan Berhe) - a mix of GPT, Claude, and Gemini models. | Project summary & run/build (UV) |
| userdocs/ai/AI_Onboarding.md | AI Onboarding | 2.6.1 | GitHub Copilot (co-owned/reviewed by Suharda Silva & Gebrekidan Berhe) - a mix of GPT, Claude, and Gemini models. | One-pager for AI agents |
| userdocs/ai/AI_Code_Map.md | AI Code Map | 2.6.0 | GitHub Copilot (co-owned/reviewed by Suharda Silva & Gebrekidan Berhe) - a mix of GPT, Claude, and Gemini models. | Key files, flows, extension points |
| userdocs/ai/AI_Troubleshooting.md | AI Troubleshooting | 2.6.1 | GitHub Copilot (co-owned/reviewed by Suharda Silva & Gebrekidan Berhe) - a mix of GPT, Claude, and Gemini models. | Common issues & fixes |
| userdocs/business/BA_ProjectOverview.md | BA Project Overview | 2.9.0 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | Vision, scope, metrics |
| userdocs/business/BA_Requirements.md | BA Requirements | 2.10.4 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | Functional/non-functional requirements including run-controller/event-boundary contracts, native-only in-app zoom, browser-native web zoom behavior, and beginner-mode range constraints/normalization policy |
| userdocs/business/BA_UserStories.md | BA User Stories | 2.10.4 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | Personas, epics, stories, and explicit run-controller behavior outcomes plus instructor zoom workflows and predicate/range policy acceptance criteria |
| userdocs/business/BA_UserManual.md | BA User Manual | 2.10.3 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | Student-facing supported functions, combinations, pipelines, nesting, constraints, platform zoom usage, beginner-mode range guidance, and run-control behavior expectations |
| userdocs/business/BA_Roadmap.md | BA Roadmap | 2.9.0 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | Milestones & dependencies |
| userdocs/business/BA_Glossary.md | BA Glossary | 2.9.0 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | Terms and definitions |
| userdocs/technical/Tech_Architecture.md | Tech Architecture | 2.8.2 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | System overview, UI flows, run-sequence state/cancellation contracts, runtime branding/version surfaces, runtime-scoped zoom behavior, code-view-driven bracket overlay architecture, and cooperative async run rendering notes |
| userdocs/technical/Tech_BuildRun.md | Tech Build & Run (UV) | 2.7.5 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | How to run/build (UV-only), Pages trigger alignment, and platform zoom behavior notes |
| userdocs/technical/Tech_CodeStructure.md | Tech Code Structure | 2.8.2 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | Modules and responsibilities including run-controller orchestration ownership, bracket-overlay module integration, and async renderer ownership |
| userdocs/technical/Tech_DesignDecisions.md | Tech Design Decisions | 2.7.0 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | ADRs and trade-offs |
| userdocs/technical/Tech_Troubleshooting.md | Tech Troubleshooting | 2.7.2 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | UV/Flet issues & fixes, plus nested filter-map callable and bracket-overlay troubleshooting |
| userdocs/technical/Tech_ContributionGuide.md | Tech Contribution Guide | 2.7.1 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | Branching, PR checklist, and naming conventions |
| userdocs/testing/GETTING_STARTED.md | Testing: Getting Started | 2.6.6 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | How to run tests locally (UV) |
| userdocs/testing/TEST_PLAN.md | Test Plan | 2.6.2 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | Execution strategy for tests & E2E lanes |
| userdocs/technical/Tech_TestPlan.md | Tech Test Plan | 2.8.7 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | Test strategy, run-controller contract coverage, CI gate workflows, smoke checks, beginner/filter-map/bracket-overlay contract coverage, and test-owned examples fixture policy |
| userdocs/technical/Tech_API.md | Tech API: OneCompiler Integration | 2.7.0 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | Exec API request/response and UI mapping |
| userdocs/technical/Tech_Milestones.md | Tech Milestones | 2.7.0 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | Build-chapter milestone notes |
| userdocs/technical/Tech_Messages.md | Tech Messages (UI Copy Reference) | 2.7.0 | Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models). | Central lookup for user-facing UI copy + sentinels |
| userdocs/reference/racket_list_reference/README.md | Racket List Reference Bundle | 1.2.0 | Suharda Silva & Gebrekidan Berhe (analysis prepared with GitHub Copilot). | Local bundle of official Racket docs snapshots and compatibility analysis |
| userdocs/reference/racket_list_reference/Racket_List_Compatibility_Report.md | Racket List Compatibility Report | 1.2.0 | Suharda Silva & Gebrekidan Berhe (analysis prepared with GitHub Copilot). | Differences between student pill model and official Racket behavior with full pill-surface source mapping |
| userdocs/reference/racket_list_reference/sources/racket-reference-index-v9.1.md | Racket Reference Index Snapshot | 9.1-snapshot | Racket authors (snapshot captured by project via MCP). | Offline source snapshot for version/index provenance |
| userdocs/reference/racket_list_reference/sources/racket-pairs-and-lists-v9.1.md | Racket Pairs and Lists Snapshot | 9.1-snapshot | Racket authors (snapshot captured by project via MCP). | Offline source snapshot for list API reference and examples |
| userdocs/reference/racket_list_reference/sources/racket-booleans-v9.1.md | Racket Booleans Snapshot | 9.1-snapshot | Racket authors (snapshot captured by project via MCP). | Offline source snapshot for boolean/truthiness semantics |
| userdocs/reference/racket_list_reference/sources/racket-conditionals-if-and-or-v9.1.md | Racket Conditionals Snapshot | 9.1-snapshot | Racket authors (snapshot captured by project via MCP). | Offline source snapshot for if/and/or syntax semantics |
| userdocs/reference/racket_list_reference/sources/racket-number-types-v9.1.md | Racket Number Types Snapshot | 9.1-snapshot | Racket authors (snapshot captured by project via MCP). | Offline source snapshot for numeric predicate semantics (including parity/sign/type checks) |
| userdocs/reference/racket_list_reference/sources/racket-generic-numbers-v9.1.md | Racket Generic Numbers Snapshot | 9.1-snapshot | Racket authors (snapshot captured by project via MCP). | Offline source snapshot for arithmetic and numeric comparison semantics |
| userdocs/reference/racket_list_reference/sources/racket-strings-v9.1.md | Racket Strings Snapshot | 9.1-snapshot | Racket authors (snapshot captured by project via MCP). | Offline source snapshot for string datatype and `string?` predicate semantics |
| userdocs/reference/racket_list_reference/sources/racket-define-v9.1.md | Racket Define Snapshot | 9.1-snapshot | Racket authors (snapshot captured by project via MCP). | Offline source snapshot for `define` syntactic forms |
| userdocs/reference/racket_list_reference/sources/racket-writing-v9.1.md | Racket Writing Snapshot | 9.1-snapshot | Racket authors (snapshot captured by project via MCP). | Offline source snapshot for `display` and output-writing semantics |

## Change Management
- Use SemVer in each document header.
- On any change: bump version, update header, update this registry row.
- Promote stable docs to 1.0.0 after review/approval.

### Changelog

- 2.9.25 (2026-04-06): Sync release to project v3.5.0 and register docs sweep for cooperative async run-animation rendering plus test-owned examples fixture policy across Architecture/CodeStructure/TestPlan/Testing guides.

- 2.9.24 (2026-04-06): Sync project release references to v3.4.9 across manifest/runtime metadata and root README release notes.

- 2.9.23 (2026-04-06): Register technical quality-hardening docs update: Tech Test Plan 2.8.6 (CI workflows + risk-area coverage), Tech Code Structure 2.8.1 (bracket-overlay module ownership), Tech Architecture 2.8.1 (code-view overlay + nested map callable validation), and Tech Troubleshooting 2.7.2 (new diagnostics paths).

- 2.9.22 (2026-04-06): Expand Racket reference coverage to complete current pill-surface grounding by adding number-types, generic-numbers, strings, define, and writing snapshots; bump reference bundle/report to 1.2.0 and register new source entries.

- 2.9.21 (2026-04-06): Register release/documentation sync for project v3.4.5 and align BA Requirements/UserStories/UserManual plus Tech Test Plan with beginner-mode range constraints (negative/zero-step rejection + end normalization) and split predicate pill contract coverage.

- 2.9.20 (2026-04-05): Register cons+range list-source acceptance, predicate dropdown expansion, beginner-mode range/nested constraints, and map top-label behavior updates across BA Requirements (2.10.3), BA User Stories (2.10.3), BA User Manual (2.10.2), and Tech Test Plan (2.8.4).

- 2.9.19 (2026-04-05): Register trace-driven map hint requirement/docs update across BA Requirements (2.10.2), BA User Stories (2.10.2), and Tech Test Plan (2.8.3).

- 2.9.18 (2026-04-05): Register triple-pulse run-control feedback requirement/docs update across BA Requirements/UserStories/UserManual and Tech Test Plan.

- 2.9.17 (2026-04-05): Register animation/trace branch-coverage gate docs update across Testing Getting Started (2.6.5) and Tech Test Plan (2.8.1).

- 2.9.16 (2026-04-05): Register Testing Getting Started bump to 2.6.4 for explicit minimal-live OneCompiler smoke policy and non-live-first correctness guidance.

- 2.9.15 (2026-04-05): Register animation/media-controller documentation contract update set across BA Requirements/UserStories/UserManual and technical Architecture/CodeStructure/TestPlan (state semantics, event boundaries, control affordances, and render invalidation expectations).

- 2.9.14 (2026-04-05): Add agent guidance updates across AI docs for version source-of-truth (`pyproject.toml`), Racket reference source (`userdocs/reference/racket_list_reference`), and Flet API verification against official docs.

- 2.9.13 (2026-04-05): Sync docs for new `uv run pr-pre-push` single-command local PR-safe pre-push gate across Tech Build & Run and testing guides.

- 2.9.12 (2026-04-05): Release-readiness docs sweep: bump project to 3.4.0 and sync BA/User/Tech/Testing docs for examples authoring guidance, strict XML policy, and release-check command coverage.

- 2.9.11 (2026-04-05): Register examples-loader implementation docs update set (BA Requirements/UserStories, Tech Architecture/BuildRun/CodeStructure/TestPlan, Testing Getting Started) and synchronize tracked versions.

- 2.9.10 (2026-04-05): Bump Tech Build & Run to restore GitHub Pages trigger branch reference to `saviour` and keep workflow/docs aligned.

- 2.9.9 (2026-04-05): Bump BA User Manual and Tech Build & Run for platform zoom guidance and GitHub Pages trigger alignment notes.

- 2.9.8 (2026-04-05): Bump BA Requirements/UserStories and Tech Architecture to scope in-app zoom to native runtime and align web behavior to browser-native zoom controls.

- 2.9.7 (2026-04-05): Bump BA Requirements/UserStories and Tech Architecture to align zoom wording with browser-first behavior plus normalized native-style fallback when browser document zoom is unavailable.

- 2.9.6 (2026-04-05): Bump Tech Architecture for runtime-aware zoom behavior (Pyodide browser zoom vs non-Pyodide native-style fallback) and static package-version badge source notes.

- 2.9.5 (2026-04-05): Register zoom-behavior refinement to browser zoom and dedicated toolbar icon source across BA Requirements/UserStories and Tech Architecture.

- 2.9.4 (2026-04-05): Register presentation-zoom documentation updates across BA Requirements/User Stories and Tech Architecture (toolbar cycle, startup projector-aware defaults, env override precedence).

- 2.9.3 (2026-04-05): Bump Tech Architecture to document appbar logo asset fallback behavior and Evaluation/Status bottom-right release badge.

- 2.9.2 (2026-04-05): Bump Tech Contribution Guide to add naming-convention rules (`_ref`/`_state` for mutable containers) and beginner-mode terminology consistency.

- 2.9.1 (2026-04-05): Bump Tech Architecture and Tech Troubleshooting for post-Flet-upgrade cleanup (dependency version alignment, Python floor correction).

- 2.9.0 (2026-04-04): Folder-wise base minor bump across userdocs groups (AI 2.6.0, Business 2.9.0, Technical 2.7.0, Testing 2.6.0, Templates 2.6.0, Reference bundle 1.1.0) and project minor bump to 3.3.0.

- 2.8.20 (2026-04-04): Bump BA Requirements/User Stories for terminal sort-comparator and sort codegen tail rules; bump Tech Troubleshooting for Clipboard API migration and executor-thread shutdown warning mitigation.

- 2.8.19 (2026-04-04): Final test-command docs sweep: update Tech Milestones to canonical `uv run run-tests` examples and bump registry row.

- 2.8.18 (2026-04-04): Register canonical run-tests consolidation updates across BA requirements/stories and testing/technical docs.

- 2.8.17 (2026-04-04): Bump BA/Tech/reference docs for beginer mode terminology standardization and refreshed test node references.

- 2.8.16 (2026-04-04): Add Racket list reference bundle under userdocs/reference with MCP-downloaded 9.1 snapshots and a compatibility/differences report; bump userdocs hub to 2.5.3.

- 2.8.15 (2026-04-04): Bump Tech Test Plan to 2.5.7 to include PR7 transition-contract coverage for declarative rules refactor safety.

- 2.8.14 (2026-04-04): Bump Tech Test Plan to 2.5.6 and register high-risk rules-engine characterization tests added for PR6 pre-refactor coverage.

- 2.8.13 (2026-04-04): Sync technical docs after refactor/test additions (Tech Architecture 2.5.5, Tech Code Structure 2.6.2, Tech Test Plan 2.5.5).

- 2.8.12 (2026-04-04): Bump project release metadata to 3.2.0 (version and description in `pyproject.toml`) and refresh root README release note.

- 2.8.11 (2026-04-03): Encoding cleanup sweep for userdocs (UTF-8 mojibake artifact correction) and version synchronization for touched documents.
- 2.8.10 (2026-04-03): Bump BA Requirements/User Stories and Tech Architecture/Test Plan for unified `map` animation behavior and `#t`/`#f` predicate output documentation.

- 2.8.9 (2026-04-03): Bump Tech Build & Run to 2.5.3 to document GitHub Actions Pages workflow as an alternative deployment path to GitLab CI.

- 2.8.8 (2026-04-02): Bump Tech Build & Run to 2.5.2 for dynamic GitLab Pages base-url derivation from `CI_PAGES_URL`.

- 2.8.7 (2026-04-02): Bump Tech Build & Run to 2.5.1 to clarify base-url behavior (`build-web` sets output only; CI currently sets `/racket-list/`).

- 2.8.6 (2026-04-01): Main release metadata alignment: bump package version in `pyproject.toml` to `3.0.0` and refresh release description.

- 2.8.5 (2026-04-01): Bump userdocs hub to 2.5.1 for README cleanup (encoding fixes, section-role clarity, and testing-folder mention).

- 2.8.4 (2026-04-01): Bump BA Requirements for last-event Play semantics after skip-preview navigation (wrap only after event-end auto-pause).

- 2.8.3 (2026-04-01): Bump BA Requirements/User Stories and Tech Architecture/Test Plan for paused skip-preview media-control semantics and preview-frame unit coverage.

- 2.8.2 (2026-04-01): Bump BA Requirements/User Stories and Tech Architecture/Test Plan for run-sequence media-control semantics, event-end play/wrap behavior, and helper-level unit coverage.


- 2.8.1 (2026-04-01): Bump BA User Manual for explicit fold-over-map list/range examples aligned with codegen tests.

- 2.8.0 (2026-04-01): Add BA User Manual documenting supported list-learning paths, pipeline/nesting examples, source-operation matrix, and implementation/test plan alignment.
- 2.7.0 (2026-03-31): Bump BA Requirements and BA User Stories for capability-based Run-mode gating; update Tech Messages content for the Run warning copy.
- 2.6.0 (2026-03-31): Bump BA Requirements, BA User Stories, and Tech Code Structure for list-expression interoperability use cases/ACs and cross-module responsibilities.
- 2.5.0 (2026-03-28): Baseline release alignment. Unified project package and userdocs to v2.5.0.
- 2.4.3 (2026-03-28): Bump BA Requirements/User Stories and Tech Architecture for quoted-list animation behavior clarity; bump Tech Test Plan for new run-trace adapter regression coverage and stable non-E2E lane guidance.
- 2.4.2 (2026-03-28): Bump BA Requirements/User Stories/Roadmap and Tech Architecture for run-mode fidelity updates (`empty?` dynamic visibility, trace token normalization, Evaluation/Status persistence across mode switching).
- 2.4.1 (2026-03-18): Apply owner naming strategy across main userdocs; document host-aware web routing and regression-test coverage updates; align tracked doc headers and registry rows to 2.4.1.
- 2.4.0 (2026-03-17): Beta release alignment. Unified project package version and all userdocs to v2.4.0.
- 2.0.9 (2026-03-17): Bump Tech Architecture, Tech API, Tech Build & Run, and Tech Troubleshooting for default proxy-fallback behavior alignment.
- 2.0.8 (2026-03-17): Bump Tech Architecture, Tech API, Tech Build & Run, and Tech Troubleshooting to clarify `.env` runtime loading and call-time OneCompiler env resolution.
- 2.0.7 (2026-03-17): Bump Tech Architecture, Tech API, Tech Build & Run, and Tech Troubleshooting for web proxy routing and `Failed to fetch` static-web guidance.
- 2.0.6 (2026-03-16): Bump BA Requirements/User Stories and Tech Architecture/Test Plan for mode-gated sort nested-list comparator docs and logic color note.
- 2.0.5 (2026-03-16): Bump Tech Build & Run, Tech API, and Tech Troubleshooting for default GitHub Pages base path and web OneCompiler networking notes.
- 2.0.4 (2026-03-15): Bump Tech Build & Run for `build-web` stale Flet web package hash workaround.
- 2.0.3 (2026-02-28): Bump BA Requirements (run-mode animation detail), BA User Stories (map/filter/fold ACs), Tech Test Plan (run-mode coverage notes).
- 2.0.2 (2026-02-26): Bump BA User Stories (run-mode animation scope), BA Requirements (run-mode animation requirements), Tech Test Plan (run-mode scope).
- 2.0.1 (2026-02-26): Bump BA User Stories (trace backend story), Tech API (trace variant), and Tech Test Plan (trace unit tests).
- 2.0.0 (2026-01-14): Baseline cut: standardize doc set on 2.0.0 (REQ/US/TEST conventions + traceability + formatting norms).
- 1.0.19 (2026-01-14): Sync BA Requirements/User Stories version bumps after expanding traceability mappings.
- 1.0.18 (2026-01-14): Bump BA Requirements/User Stories for expanded traceability; bump Testing Getting Started for TEST ID convention.
- 1.0.17 (2026-01-14): Add standardized REQ/US IDs + initial traceability mapping; expand documented E2E hook actions.
- 1.0.16 (2026-01-13): Bump BA Requirements/User Stories: palette bulk custom-number typing allows intermediate `-` and trailing `.` without deletion/red frame.
- 1.0.15 (2026-01-13): Bump BA Requirements/User Stories: bulk custom-number entry palette-only; builder num-custom single-value only.
- 1.0.14 (2026-01-13): Bump BA Requirements/User Stories for active-prevention bulk custom-number palette typing rules.
- 1.0.13 (2026-01-11): Bump BA User Stories version after clarifying bulk number spawning includes double-click.
- 1.0.12 (2026-01-11): Mark last-interacted-line double-click targeting story implemented; add PR-safe test hook.
- 1.0.11 (2026-01-11): Add Tech Messages doc for centralized UI copy reference.
- 1.0.10 (2026-01-11): Add developer story and code refactor for centralizing UI message constants.
- 1.0.9 (2026-01-11): Bump BA Requirements for REQ-UI-EVAL-01 Evaluation/Status readability requirements.
- 1.0.8 (2026-01-11): Document palette double-click append (feature + E2E hook) and bump related BA/Tech/AI/testing docs.
- 1.0.7 (2026-01-11): Bump AI/Tech docs for Code View persistence note.
- 1.0.6 (2026-01-11): Bump BA Requirements for Code View persistence across mode switching.
- 1.0.4 (2026-01-05): Update testing docs for E2E browser default (Playwright isolated, headed by default).
- 1.0.5 (2026-01-11): Update BA docs for Run mode gating and blank Run panel.
- 1.0.3 (2026-01-04): Bump BA doc versions for bulk custom-number list input story/requirements.
- 1.0.2 (2025-12-22): Track doc updates for custom input helper extraction and test-plan refresh.
- 1.0.1 (2025-12-22): Bump tracked doc versions for E2E browser troubleshooting updates.
- 1.0.0 (2025-09-27): Baseline registry and updated versions post-review; note templates and snippet.
- 0.1.1 (2025-09-27): Updated versions after adding Related docs and Changelogs across documents.
- 0.1.0 (2025-09-27): Initial registry.



