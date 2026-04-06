# BA User Manual

Title: BA User Manual
Version: 2.10.3
Status: Baseline
Owner: Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models).
Last updated: 2026-04-06
Summary:
Student-facing manual of supported list-learning paths in RacketList, with valid code examples and prioritized learning routes.

## Purpose

This manual documents what students can build and learn using the current pill set, rulebook, and run-mode animation support.

## Zoom Behavior by Platform

1. Native desktop runtime: in-app zoom control is available in the appbar and cycles `100% -> 125% -> 150% -> 100%`.
1. Web runtime (GitHub/GitLab Pages and local `--web`): in-app zoom is not shown; use browser-native zoom controls.

## Run Controls Behavior Expectations

These expectations describe what learners should observe in Run mode when using media controls:

1. Playback is event-scoped: each step represents one run event boundary.
1. Play after event-end pause advances to the next event; Play on the last completed event wraps to the first event.
1. Pause during an in-flight event resumes the same event when Play is pressed.
1. Back/Next select adjacent event previews (start frame/heading) and keep playback paused until Play is pressed.
1. Replay reruns the selected event from its start boundary.
1. Control affordances reflect state: Back/Next are unavailable during active playback and when only one event exists; Replay is unavailable when there are no events.
1. Event-end auto-pause emits three subtle play-button glow pulses as boundary feedback.

## Very Important Paths (Core Learning)

## Examples Loader (Learner + Teacher)

### Learner usage

1. Open Edit mode and click the Examples launcher at the bottom-right of the Expression Builder panel.
1. In the popup, pick a group then an example from the grouped flat list on the left.
1. Review preview text on the right and click Import Example.
1. Import replaces current builder lines and auto-switches beginner mode OFF.
1. Evaluation/Status shows a success message when import is applied.

### Teacher authoring quick rules

Examples are authored under `src/examples/*.xml`.

1. Use exactly one doc declaration per file.
1. Allowed forms:
	- Self-closing doc header: `<doc name="Group" version="1.0"/>`
	- Paired wrapper: `<doc name="Group" version="1.0"> ... </doc>`
1. If using paired `<doc ...>`, it must end with `</doc>` and all examples must be inside.
1. Each example must use explicit paired tags:
	- `<example name="demo"> ... </example>`
1. Validate catalogs before release:
	- `uv run validate-examples`
1. Full authoring guide:
	- `src/examples/README.md`

### 1) List Source Paths

Students should learn these four list-expression sources first.

1. Literal list source

```racket
(list 1 2 3)
```

1. Range source (2 or 3 args)

```racket
(range 0 6)
(range 0 10 2)
```

1. Empty list source

```racket
'()
```

1. Defined variable as list source

```racket
(define xs (list 3 1 2))
(sort xs <)
```

### 2) Single-Operation List Learning

1. Accessors

```racket
(first (list 9 8 7))
(rest (list 9 8 7))
(empty? '())
```

1. Constructors and slicing

```racket
(cons 1 (list 2 3))
(cons 1 (range 0 8 2))
(take (range 0 10) 4)
```

1. Ordering

```racket
(sort (list 3 1 2) <)
(sort (list 3 1 2) >)
```

1. Transform and select

```racket
(map positive? (range -2 4))
(filter number? (list 0 1 2 3 4))
```

1. Aggregate

```racket
(foldl + 0 (list 1 2 3))
(foldr + 0 (list 1 2 3))
```

1. Output

```racket
(display (list 1 2 3))
(display (filter positive? (range -2 7)))
```

### 3) Core Pipelines Students Should Practice

1. range -> map -> fold

```racket
(foldr + 0 (map integer? (range 0 6)))
```

1. list -> filter -> fold

```racket
(foldl + 0 (filter positive? (list -2 -1 0 1 2 3)))
```

1. list/range -> sort -> take

```racket
(take (sort (list 9 3 7 1) <) 2)
(take (sort (range 0 10) >) 3)
```

1. list/range -> empty?

```racket
(empty? (list))
(empty? (range 0 0))
```

1. define list, then reuse across lines

```racket
(define xs (range 0 8 2))
(filter number? xs)
(take xs 2)
```

### 4) Important Constraints Students Should Learn

1. Explicit `(list ...)` max length is 7 elements.
1. Beginner mode can enforce homogeneous list element types.
1. Beginner mode rejects nested list expressions.
1. Beginner mode rejects literal `range` inputs with negative start/end/step values and rejects step `0`.
1. In beginner mode, when a typed `range` end value would exceed the 7-value teaching cap, the builder auto-normalizes end input to a nearest valid value.
1. Variables/functions must be defined before use.
1. Sort comparator insertion after nested list depends on mode/shape constraints.
1. Supported direct list-source starters in list-consuming slots are: variable, `list`, `range`, `'()`.

## Good-To-Have Paths (Next-Level Learning)

### 1) Deeper Compositions

1. map over range with variable-driven bounds

```racket
(define start 1)
(define stop 6)
(map integer? (range start stop))
```

1. sort(map(...), comparator) and sort(filter(...), comparator)

```racket
(sort (map number? (list 5 2 9 1)) <)
(sort (filter positive? (range -3 10)) >)
```

1. take after map/filter with variable n

```racket
(define n 3)
(take (filter positive? (range -2 10)) n)
```

### 2) Function-Learning Paths

1. Student-defined function with map/filter/fold usage

```racket
(define (square x) (* x x))
(map square (list 1 2 3))
(foldl + 0 (map square (list 1 2 3)))
```

1. Compare foldl vs foldr with same operator/data

```racket
(foldl - 0 (list 1 2 3))
(foldr - 0 (list 1 2 3))
```

1. User-defined function mapped before fold (list and range forms)

```racket
(define (item x) (* x x))
(foldr + 0 (map item (range 1 6)))

(define (item x) (* x x))
(foldr + 0 (map item (list 1 6)))

(define (item x) (* x x))
(foldl + 0 (map item (list 1 6)))
```

### 3) Animation Coherence Principle

Every valid learning path should have either:

1. A step animation, or
1. A clear fallback result display/error message (fail-fast, not silent behavior).

This avoids valid-but-silent confusion.

## Not Needed Right Now

1. Full general-purpose nested expression grammar beyond the current learning scope.
1. Large expansion to advanced higher-order/sequence APIs not in the current pill set.
1. Deep non-list logic curriculum as a first-class animation track.

## Supported Source x Operation Matrix (Current Target)

Sources: `list`, `range`, `'()`, list variable.

Operations:

1. first
1. rest
1. empty?
1. map
1. filter
1. foldl
1. foldr
1. sort
1. take
1. cons

Representative examples:

```racket
(first (range 1 5))
(rest '())
(map even? xs)
(filter odd? '())
(foldl + 0 (range 0 4))
(sort xs >)
(take '() 2)
(cons 0 xs)
```

## Implementation and Test Plan (Completed in This Cycle)

### Plan Step 1: Documentation

1. Add this user manual with prioritized path tiers.
1. Include valid code examples for functions, combinations, pipelines, and nestings.
1. Keep source-of-truth alignment with rules, pills, and animation support.

### Plan Step 2: Non-live / Non-E2E tests (Builder-style)

1. Add builder-append matrix tests for source x operation combinations.
1. Add tests to reject non-supported list-source starters in list-consuming slots.
1. Add foldl parity test for define-before-use behavior matching foldr.

### Plan Step 3: Gap Improvements

1. Very important (low-medium risk): explicit source x operation combination tests.
1. Good to have (medium risk): tighten list-source starter validation to label-aware supported starters.
1. Good to have (medium risk): align foldl define-before-use checks with foldr at program-validation level.

## Risk Notes for Code Change

1. Low risk: doc additions and matrix tests.
1. Medium risk: stricter list-source validation can reject previously accepted but semantically weak builder paths.
1. Low-medium risk: foldl program-level parity update improves predictability.

## Changelog

- 2.10.3 (2026-04-06): Clarify beginner-mode range constraints (no negative start/end/step, no zero step) and document builder end-value auto-normalization to preserve the 7-value teaching cap.
- 2.10.1 (2026-04-05): Update run-control boundary feedback wording to three subtle play-button glow pulses at event-end auto-pause.
- 2.10.0 (2026-04-05): Add learner-facing Run control behavior expectations for event boundaries, play/pause/back/next/replay semantics, preview-only navigation, and boundary-pause glow feedback.

- 2.9.2 (2026-04-05): Add Examples Loader learner workflow and teacher authoring quick rules (strict doc wrapper and paired example-tag guidance) with validation command references.
- 2.9.1 (2026-04-05): Add platform-specific zoom usage guidance (native in-app zoom, web browser-native zoom).
- 2.8.1 (2026-04-01): Add explicit fold-over-map samples for user-defined function over range/list to match tested scenarios.
- 2.8.0 (2026-04-01): Initial baseline user manual for list-learning paths, pipelines, nesting examples, source-operation matrix, and implementation/test plan tracking.
