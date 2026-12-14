# RacketList — Visual List Processing

A visual learning tool for building Racket expressions and exploring how list operations execute. A collaborative student project at Philipps-Universität Marburg.

**Python · Flet · Racket · Pyodide · GitHub Pages**

[Try the web app](https://gebrekidan-berhe.github.io/Racket_Web/) · [Releases and downloads](https://github.com/gebrekidan-berhe/Racket_Web/releases)

## Desktop downloads

Open the latest release and look for the Windows or macOS ZIP assets (attached
after successful platform builds). Source archives are not installers.
Extract the complete Windows ZIP before running its executable; keep its
supporting files together. On macOS, extract and open the application bundle
inside the macos folder. These builds are unsigned and not Apple-notarized, so
OS security prompts may appear. Use the web app for installation-free access.

## Features

- **Visual expression builder:** compose operations with draggable, category-coloured blocks and inspect generated Racket code.
- **Guided learning:** grammar-aware validation, beginner constraints, and editable XML example collections.
- **Execution visualization:** explore supported list-operation traces through playback controls and animated feedback.
- **Desktop and web:** a Python/Flet application with browser deployment through Pyodide.

Builder flows include lists, ranges, `map`, `filter`, folds, sorting, and `cons`. This is a teaching application, not a complete Racket interpreter; see the [compatibility reference](userdocs/reference/racket_list_reference/Racket_List_Compatibility_Report.md).

## Quick start

Use **Python 3.11** and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/abegeb/Racket_Web.git
cd Racket_Web
uv sync --python 3.11
uv run flet run
```

For a local web session:

```bash
uv run flet run --web
```

Evaluation uses the external OneCompiler service and needs network access. Deployed browser builds may also require a CORS proxy. See the [environment template](.env.example) and [proxy setup](scripts/cloudflare-worker/README.md). Local expression construction and validation are distinct from remote evaluation.

## Architecture

```mermaid
flowchart LR
    Builder[Visual builder] --> Rules[Grammar validation]
    Rules --> Code[Racket code generation]
    Code --> Evaluation[OneCompiler evaluation]
    Evaluation --> Trace[Trace adapter]
    Trace --> Playback[Playback and animation]
```

| Area | Implementation |
| --- | --- |
| UI and application orchestration | [main.py](src/main.py) |
| Expression generation and grammar | [core.py](src/racket_list/core.py), [rules.py](src/racket_list/rules.py) |
| Trace interpretation | [run_trace_adapter.py](src/racket_list/run_trace_adapter.py) |
| Playback and rendering | [run_mode.py](src/racket_list/run_mode.py), [visual_engine.py](src/racket_list/visual_engine.py) |
| Teaching examples | [XML catalog](src/examples/README.md) |

## Development

```bash
uv run check-syntax
uv run validate-examples
uv run run-tests --lane core
```

The local pre-push gate also runs PR-safe headless end-to-end checks:

```bash
uv run pr-pre-push
```

Live-network tests are separate and optional. See the [testing guide](tests/README.md) for lane details and browser prerequisites.

Build a static web distribution:

```bash
uv run build-web -- --output docs --base-url /Racket_Web/
```

The Pages workflow targets `main` and derives its base URL from the repository name.

## Authors and project background

Created by **Gebrekidan Assefa Berhe** and **Podduwage Susinidu Suharda Silva** as a university team project. This repository preserves Gebrekidan's web-development history, including animation, pause/play, and browser-rendering fixes. Its initial commit imported the shared application; commit counts do not represent sole authorship of the codebase.

The 3.5.0 baseline was integrated from the shared project's archived release copy. See [source provenance](PROVENANCE.md). Existing project documentation records AI-assisted development; contributor and licence credits are retained.

## Documentation

- [User manual](userdocs/business/BA_UserManual.md)
- [Architecture](userdocs/technical/Tech_Architecture.md)
- [Build and deployment](userdocs/technical/Tech_BuildRun.md)
- [Complete documentation index](userdocs/README.md)

## Licence

[MIT](LICENSE), with copyright credited to both project authors.
