# Examples Catalog Authoring Guide

This folder contains teacher-authored examples loaded by the in-app Examples Loader.

## What belongs here

- One or more XML files (`*.xml`) that define one group of examples each.
- Each example body is written as Code View style Racket lines.
- Each non-empty line maps to exactly one builder line after parsing.

## File format rules

Exactly one doc declaration is required per file:

1. Self-closing doc declaration:

```xml
<doc name="Reducers" version="1.0"/>
<example name="foldr-sum">(foldr + 0 (list 1 2 3))</example>
```

2. Paired doc wrapper declaration:

```xml
<doc name="Reducers" version="1.0">
  <example name="foldr-sum">(foldr + 0 (list 1 2 3))</example>
</doc>
```

### Strict constraints

- If `<doc ...>` is not self-closing, it must end with `</doc>`.
- In paired-doc mode, all `<example>` blocks must be inside the `<doc>...</doc>` wrapper.
- `<example>` tags must be paired (`<example ...>...</example>`). Self-closing or unpaired example tags are invalid.
- `name` is required for both `doc` and `example`.
- Optional version fields:
  - `doc`: `version`
  - `example`: `v` or `version`
- Version shown in UI preview uses precedence: example version > doc version > hidden.

## Editing workflow

1. Edit or add a file in this folder.
2. Keep code lines builder-compatible (supported pill vocabulary only).
3. Run validation:

```cmd
uv run validate-examples
```

4. Run targeted tests:

```cmd
uv run run-tests -- tests/test_examples_loader.py -q
```

5. Optional full pre-release sweep:

```cmd
uv run check-syntax
uv run run-tests --lane all --coverage
uv run build-web
```

## Common validation failures

- `exactly one doc declaration is required`:
  Multiple or malformed doc declarations.
- `non-self-closing <doc ...> must have a closing </doc>`:
  You used `<doc ...>` without an end tag.
- `all examples must be inside this block`:
  In paired-doc mode, an example is outside the wrapper.
- `matching </example> closing tag`:
  Example tag pair is broken.
- `Unsupported expression head` or literal errors:
  Example line uses syntax not representable by the current pill vocabulary.
