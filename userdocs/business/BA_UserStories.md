# BA User Stories

Title: BA User Stories
Version: 2.10.4
Status: Baseline
Owner: Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models).
Last updated: 2026-04-06
Summary:
Personas, epics, and user stories with acceptance criteria.

## User story IDs (standard)

Format:
`US-<DOMAIN>-<EPIC>-<NNN>`

Decoding guide:
- `US`: user story artifact
- `<DOMAIN>`: where it primarily impacts
  - `UI` = user journeys / UX
  - `DEV` = developer-facing tooling/refactors
  - `TEST` = test harness / automation
- `<EPIC>`: short code for epic area
  - `BLD` = Expression Building
  - `FBK` = Feedback & Validation
  - `PKG` = Packaging & Distribution
  - `NUM` = Custom numbers
  - `LST` = List constraints/behavior
  - `RUN` = Run mode visualisation and execution fidelity
  - `EXM` = Examples loader and import
- `<NNN>`: 3-digit sequence number (e.g., `001`)

Rules:
- IDs never change once created.
- If a story is split, keep the original ID and create new ones for new slices.
- Acceptance criteria should reference requirement IDs where applicable.

## Personas
- Learner: wants to build and test list operations visually
- Instructor: wants predictable builds and easy demos

## Epics
- Expression Building
- Feedback & Validation
- Run Mode Visualisation
- Packaging & Distribution

- US-UI-EXM-001: As a learner, I can open an Examples Loader in Edit mode and browse grouped examples before importing one.
  - Maps to: REQ-UI-FUNC-034, REQ-UI-FUNC-035, REQ-UI-FUNC-036
  - AC: The Expression Builder shows an Examples launcher in the bottom-right corner during Edit mode.
  - AC: Clicking the launcher opens a floating popup with close `x`, a grouped flat list (group header + indented examples), preview pane, and Import button.
  - AC: Preview version metadata follows precedence: example `v`/`version` overrides doc version, otherwise doc version is shown, otherwise hidden.

- US-UI-EXM-002: As a learner, importing an example replaces my current builder content and loads under normal-mode semantics.
  - Maps to: REQ-UI-POL-006
  - AC: Import replaces current builder lines (does not append).
  - AC: Beginner mode is auto-switched OFF before imported lines are applied.
  - AC: Builder and Code View are refreshed immediately after import.

- US-DEV-EXM-001: As a teacher/developer, I can author examples as Code View text lines in XML-like files and rely on validation gates to keep examples builder-compatible.
  - Maps to: REQ-CORE-FUNC-011, REQ-CORE-FUNC-012, REQ-CORE-POL-005, REQ-CORE-POL-006
  - AC: Example body lines are parsed from code text into builder pill lines.
  - AC: Unsupported heads/tokens or builder-incompatible literals fail validation.
  - AC: Each file allows exactly one doc declaration (single paired doc tag OR self-closing doc tag), and paired doc mode must wrap all examples through an end-of-file `</doc>`.
  - AC: Example tags must be explicit paired tags (`<example ...>...</example>`).
  - AC: Invalid catalogs fail validation in build/test workflows.

- US-TEST-EXM-001: As a tester, I can import examples deterministically via the local E2E action contract.
  - Maps to: REQ-E2E-FUNC-004
  - AC: `POST /e2e/apply` action `import_example` imports by key or group/example reference.
  - AC: Contract response includes imported key/group/example and line count.

## Use cases (list-expression interoperability)
- UC-LST-001: Build list consumers using `range` directly
  - Primary actor: Learner
  - Preconditions: Builder is in Edit mode; a list-consuming head (for example `map`, `take`, or `empty?`) is available.
  - Main flow: Learner inserts the list-consuming head and supplies `range` arguments as the list source.
  - Expected result: The expression validates, code generation nests the expression correctly, and runtime output is consistent with Racket behavior.
- UC-LST-002: Use `'()` as a list source in predicates/accessors
  - Primary actor: Learner
  - Preconditions: Builder is in Edit mode; `empty?`, `first`, or `rest` is available.
  - Main flow: Learner inserts `'()` as the list source where a list expression is expected.
  - Expected result: `empty?` accepts `'()` and behaves correctly; invalid accessor usage remains guarded by existing runtime/validation behavior.
- UC-LST-003: Enter Run mode from non-`list` list definitions
  - Primary actor: Learner
  - Preconditions: Program evaluation status contains `Result:` and the expression/result is supported by run-mode animations.
  - Main flow: Learner clicks Run.
  - Expected result: Run mode eligibility recognizes animatable content and transitions to Run mode.
- UC-LST-004: Build `cons` with inline `range` list source
  - Primary actor: Learner
  - Preconditions: Builder is in Edit mode and `cons` is available.
  - Main flow: Learner builds `(cons <value> (range ...))` progressively.
  - Expected result: Validation accepts the range source path, code generation nests range correctly, and import/evaluation do not report false "expression complete" errors for valid forms.

## Sample stories
- US-UI-BLD-001: As a learner, I can drag a function pill into a line so that I can start composing an expression.
  - Maps to: REQ-UI-FUNC-001
  - AC: Pill appears; expected category hint updates; code view changes accordingly.
- US-UI-BLD-002: As a learner, I can reorder pills within a line so that I can fix mistakes.
  - Maps to: REQ-UI-FUNC-006
  - AC: Drag-over pill highlight; insertion at correct index; code view updates.
- US-UI-BLD-003: As a learner, I can double-click a palette pill so that I can quickly append it to my current work.
  - Maps to: REQ-UI-FUNC-007, REQ-UI-FUNC-008, REQ-UI-FUNC-009
  - AC: Double-clicking a palette pill appends a new pill instance to the end of the last builder line.
  - AC: The append obeys the same validation/requirements as drag-and-drop insertion; if invalid, it does nothing.
  - AC: Custom input pills (number/string/variable) append using their existing placeholder/default value and can be edited afterwards.
  - AC: When accepted, builder UI and Code View refresh immediately.
- US-UI-BLD-004: As a learner, I can double-click a palette pill to insert into the last interacted line.
  - AC: Insert target is the most recently interacted builder line, falling back to last line.
  - AC: If the most recently interacted line is deleted/invalid, fall back to the last line.
- US-UI-PKG-001: As an instructor, I can run the app with a single command so that demos are quick.
  - Maps to: REQ-BUILD-NFR-001
  - AC: `uv run flet run` opens desktop app on supported OS.

- US-UI-FBK-001: As a learner, I can click Run to evaluate my program and enter Run mode when the result is successful and animatable.
  - Maps to: REQ-UI-POL-003, REQ-UI-POL-004, REQ-UI-FUNC-020, REQ-UI-FUNC-021, REQ-UI-FUNC-022, REQ-CORE-POL-002
  - AC: Clicking Run executes the same evaluation as Check Syntax.
  - AC: The app enters Run mode only if:
    - Evaluation Status contains `Result:`
    - The evaluated expression is supported by run visuals (for example `range`, `map`, `filter`, `foldl/foldr`, `sort`, `take`, `cons`, `first`, `rest`, `empty?`), or the final result is list-like for display fallback.
  - AC: If criteria are not met, the app stays in Edit mode and shows feedback.
  - AC: If criteria are met, the edit layout is replaced by a new blank Run panel (AppBar unchanged).
  - AC: Clicking Run while already in Run mode makes no further changes (idempotent).
  - AC: Clicking Edit returns to the exact builder state from before entering Run mode.
  - AC: Code View always mirrors the builder; mode switches must not alter Code View content.

- US-UI-NUM-001: As a learner, I can enter a custom number (int or float) so that I can build expressions without being limited to preset literals.
  - Maps to: REQ-UI-POL-002
  - AC: The Numbers palette contains a number pill that accepts typed input.
  - AC: Input rules:
    - Supports optional leading `-` for negative values.
    - Int: 1-3 digits (e.g., `0`, `7`, `42`, `999`, `-7`, `-42`).
    - Float: one decimal dot `.` is allowed and does not count as a digit (e.g., `1.2`, `12.3`, `0.5`, `-0.2`).
    - Leading-dot forms are not allowed: `.2` and `-.2` are invalid; use `0.2` / `-0.2` instead.
    - Total digits (excluding `.`) max is 3.
    - Total characters max is 4 when `.` is present.
    - The 4th character cannot be `.` (disallow trailing dot like `123.`).
  - AC: Invalid input is rejected (cannot be dropped/inserted) with a clear error message.
  - AC: When the number value changes in the builder, Code View updates accordingly.

- US-UI-NUM-002: As a learner, I can paste a space-separated list of numbers into the custom number pill so that I can quickly build numeric lists.
  - Maps to: REQ-UI-FUNC-010, REQ-UI-POL-001, REQ-UI-POL-002, REQ-UI-FUNC-014, REQ-UI-FUNC-015, REQ-CORE-POL-001
  - AC: The existing custom number pill accepts multiple numbers separated by spaces.
  - AC: Bulk/list entry is palette-only and is not supported when editing a number pill inside the builder.
  - AC: Input format rules:
    - Spaces only (no commas, no newlines).
    - Exactly one space between numbers (no multiple spaces).
    - Max 7 numbers in one input.
  - AC: Active prevention (palette list-input typing):
    - The palette input must actively prevent invalid spacing/count instead of only showing warnings.
    - If the learner types a second consecutive space, the extra space is immediately removed (no red frame for this case).
    - If the learner has already entered 7 numbers, any further attempt to start an 8th number (typing an extra space or any number) is immediately removed (no red frame for this case).
    - While typing a number token, the palette must allow intermediate states for negatives/decimals (e.g., `-`, `1.`, `-1.`) without deleting the character and without showing a red frame.
  - AC: Each number must conform to the existing custom number validation rules.
  - AC: When dropped/inserted into the builder (including quick palette double-click append), the input "spawns" into multiple number pills (one per number) in order.
  - AC: If dropped/inserted into a `list` expression that is near the max length, the app must trim the spawned pills to the remaining list capacity (max 7 total list elements).
    - Example: if the list already has 2 elements and the user drops 7 numbers, only the first 5 spawn.
  - AC: If trimming results in 0 spawned pills (list already full), the drop is rejected with a clear error message.

- US-UI-BLD-005: As a learner, I can use a dedicated "Boolean & Null" palette category so that I can find `#t`, `#f`, and `'()` quickly.
  - Maps to: REQ-UI-FUNC-002
  - AC: The palette contains a category named "Boolean & Null".
  - AC: The category contains `#t`, `#f`, and `'()`.
  - AC: `#t` and `#f` are not shown in the Keywords category.
  - AC: `'()` is not shown in any "List values" category.

- US-UI-LST-001: As a learner, I can build lists that behave like real Racket lists.
  - Maps to: REQ-UI-FUNC-005, REQ-CORE-POL-001
  - AC: `(list ...)` can contain a mix of values (numbers, strings, booleans, `'()`, other lists, variables).
    - Example: `(list 1 "a" #t '() (list 2 3) x)` is allowed.
  - AC: `(list ...)` accepts up to 7 elements (teaching constraint).
  - AC: Once the list has 7 elements, no "next category" hint dots are shown suggesting more elements can be added.
  - AC: Adding an 8th element is rejected with a clear error message.
  - AC: The same max-7 constraint applies when `list` is used as a nested list expression (e.g., after `first`).
  - AC: The same "stop hint dots at 7 elements" behavior applies for nested list expressions.

- US-UI-LST-002: As a learner, I can get mode-appropriate `sort` behavior with nested lists so advanced comparator insertion is available only outside beginner mode.
  - Maps to: REQ-CORE-POL-003, REQ-UI-FUNC-004
  - AC: With beginner mode OFF, after building `(sort (list ...))`, I can append a comparator operator pill (`<`, `<=`, `>`, `>=`, `=`).
  - AC: With beginner mode ON, comparator insertion in that same nested-list position is rejected to preserve beginner constraints.
  - AC: After a comparator is appended in beginner mode OFF, the sort expression is complete; additional pills (including extra comparators) are rejected.
  - AC: Example valid expression when beginner mode is OFF: `(sort (list 3 1 2) <)`.

- US-UI-LST-003: As a learner, I can use any supported list expression source (`list`, `range`, `'()`, or list-valued variables) in list-consuming forms so I can solve tasks without rewriting expressions to `list`.
  - Maps to: REQ-UI-FUNC-028
  - AC: `first`, `rest`, and `empty?` accept inline `range` and `'()` where a list expression is expected.
  - AC: `map`, `filter`, `foldl`, `foldr`, `take`, and `sort` accept inline `range` as a list source where list input is expected.
  - AC: The same forms accept variables previously defined from `list`, `range`, or `'()`.
  - AC: Validation feedback remains deterministic and does not regress existing accepted `list`-based flows.

- US-UI-LST-004: As a learner, I can keep teaching constraints focused on explicit inline `(list ...)` construction so range-based expressions are not incorrectly limited by list-capacity rules.
  - Maps to: REQ-CORE-POL-004, REQ-UI-FUNC-028
  - AC: Inline `(list ...)` still enforces max 7 elements in builder validation and hint suppression behavior.
  - AC: Inline `range` usage in list-consuming forms is not blocked by inline `(list ...)` capacity checks.
  - AC: Existing bulk custom-number list-capacity trimming behavior for explicit inline `(list ...)` remains unchanged.

- US-DEV-LST-001: As a developer, I can rely on a unified list-expression abstraction in validation, code generation, and run-mode gating so that list semantics stay consistent across all execution paths.
  - Maps to: REQ-CORE-FUNC-008, REQ-CORE-FUNC-009, REQ-CORE-FUNC-010
  - AC: Rules logic uses shared list-expression checks instead of duplicating `label == list` checks across branches.
  - AC: Code generation preserves nested list-producing forms without requiring a literal `list` token as the only nested-form marker.
  - AC: Sort codegen only emits a comparator when an explicit trailing comparator token is present; otherwise trailing values remain in the nested list/range source.
  - AC: Run-mode eligibility uses animation capability checks (trace-derived operation support and list-like result fallback) instead of requiring `define`-bound list detection.
  - AC: Regression coverage exists for validation, codegen, and run-mode gating behavior.

- US-UI-FBK-002: As a learner, I can enable beginner mode so that stricter beginner rules can be enforced when required.
  - Maps to: REQ-UI-FUNC-004
  - AC: A "Beginner" toggle is visible on the top-right, before "Edit".
  - AC: When beginner mode is ON, lists must be homogeneous by kind (no mixing within the same list).
    - Allowed examples: `(list 1 2 3)`, `(list "a" "b")`, `(list #t #f)`, `(list '() '())`.
    - Disallowed examples: `(list 1 "a")`, `(list "a" #t)`, `(list x 1)`.
  - AC: When beginner mode is OFF, mixed lists are allowed.
  - AC: When beginner mode is ON, nested list expressions are rejected.
  - AC: When beginner mode is ON, literal `range` forms reject negative start/end/step values and reject step `0`.
  - AC: When beginner mode is ON, literal `range` forms that exceed 7 generated values are corrected during builder insertion by normalizing end-value input to the nearest valid teaching-safe bound.

- US-UI-BLD-006: As a learner, I can choose supported predicate variants using dedicated predicate pills so that parity checks and type/sign checks are both quick to access.
  - Maps to: REQ-UI-FUNC-003
  - AC: The Conditions & Predicates palette contains a parity predicate pill with options `even?` and `odd?`.
  - AC: The Conditions & Predicates palette also contains a separate type/sign predicate pill with options `number?`, `integer?`, `positive?`, `negative?`, and `string?`.
  - AC: The selection UI uses a pill-styled popup menu (not a blue dropdown field) so it visually matches other pills.
  - AC: Dropping each predicate pill into the builder starts with a valid default option (e.g., `even?` for parity and `number?` for type/sign), never a placeholder value.

- US-UI-BLD-007: As a learner, I can use `empty?` as its own predicate pill so that list/empty checks are always available without being mixed into numeric predicates.
  - Maps to: REQ-UI-FUNC-002
  - AC: The Conditions & Predicates palette contains a dedicated `empty?` pill.
  - AC: `empty?` is not present inside the `even?`/`odd?` dropdown.

- US-UI-BLD-008: As a learner, I can enter a custom short string so that I can build expressions without being limited to preset string literals.
  - Maps to: REQ-CORE-FUNC-003
  - AC: The Strings palette contains a custom text pill that accepts typed input.
  - AC: Max length is 5 characters per pill.
  - AC: Dropping the pill into the builder produces a valid Racket string literal in Code View (quoted), e.g. `"abc"`.
  - AC: Input longer than 5 characters is rejected with a clear error message.
  - AC: When the string value changes in the builder, Code View updates accordingly.

- US-UI-BLD-009: As a learner, I can enter a custom variable name so that I can define and use my own variables.
  - Maps to: REQ-CORE-FUNC-003
  - AC: The Variables palette contains a custom variable pill that accepts typed input.
  - AC: Max length is 5 characters per pill.
  - AC: Variable naming rules:
    - Must start with a letter.
    - Remaining characters may be letters, digits, or hyphen (`-`).
  - AC: Invalid names are rejected (cannot be dropped/inserted) with a clear error message.
  - AC: When the variable name changes in the builder, Code View updates accordingly.

- US-UI-BLD-010: As a learner, I can build simple arithmetic expressions using numbers and previously defined variables so that I can compute values used in list exercises.
  - Maps to: REQ-CORE-FUNC-004
  - AC: I can build `(+ 1 2)`.
  - AC: After `(define x 1)`, I can build `(+ x 2)`.
  - AC: I can build `(define y (+ x 2))` after defining `x`.
  - AC: If I use a variable before defining it, I get the existing validation error (must be defined before use).

- US-UI-BLD-011: As a learner, I can define derived values using arithmetic (e.g., squaring a number), so I can compute values before building lists.
  - Maps to: REQ-CORE-FUNC-005
  - AC: After `(define x 3)`, I can build `(define y (* x x))`.
  - AC: I can build `(list x y)` after defining both `x` and `y`.

- US-UI-BLD-012: As a learner, I can define a simple single-argument function and map it over a list, so I can apply a named operation to each list element.
  - Maps to: REQ-CORE-FUNC-006
  - AC: I can build `(define (square n) (* n n))`.
  - AC: I can build `(map square (list 2 3 4))` (no quote-reader syntax required).

- US-DEV-PKG-001: As a developer, I can keep runtime configuration in a dedicated module so that secrets and endpoints are not scattered across the UI code.
  - Maps to: REQ-BUILD-NFR-001
  - AC: OneCompiler settings (API URL, static ID, timeout) live in a config module (not in `src/main.py`).
  - AC: Values can be overridden by environment variables without code changes.
  - AC: The app runs as before with default values when env vars are not set.

- US-DEV-BLD-001: As a developer, I can keep pill definitions in a dedicated module so that `src/main.py` stays readable and focused on UI logic.
  - AC: The pill catalog (`PILLS`) is defined outside `src/main.py`.
  - AC: Palette and builder behavior is unchanged (drag/drop, editing, validation).
  - AC: Tests pass after the refactor.

- US-DEV-NUM-001: As a developer, I can keep custom input normalization logic in a pure module so that validation rules are reusable and unit-testable.
  - Maps to: REQ-CORE-FUNC-003
  - AC: Custom number/string/variable normalization + validation and quote/unquote logic lives in `src/racket_list/custom_inputs.py`.
  - AC: `src/main.py` uses those functions (no duplicate/embedded rule logic).
  - AC: Unit tests cover these rules in `tests/test_custom_inputs.py`.

- US-DEV-FBK-001: As a developer, I can centralize user-facing UI copy so that the same messages are consistent and easy to update.
  - Maps to: REQ-UI-FUNC-016, REQ-UI-FUNC-017, REQ-UI-FUNC-018, REQ-UI-FUNC-019
  - AC: Common Evaluation/Status and helper strings live in `src/racket_list/messages.py`.
  - AC: Technical reference exists at `userdocs/technical/Tech_Messages.md`.
  - AC: `src/main.py` references these constants instead of inlining repeated strings.
  - AC: Behavior is unchanged; OneCompiler "no output" detection still works via the same sentinel text.
  - AC: PR-safe tests pass (`pytest -m "not e2e_live"`).

- US-DEV-FBK-002: As a developer, I can invoke a trace-enabled OneCompiler backend path to capture ordered call/return traces and final outputs for predicates/list operations so we can drive future dataflow animations.
  - AC: The traced request wraps covered built-ins (`even?`, `odd?`, `empty?`, `filter`, `map`, `foldr`, `cons`, `first`, `rest`, `list`, `display`) with `rl-<name>` wrappers and traces them; user-defined functions are traced directly.
  - AC: The generated source includes `#lang racket/base`, `(require racket/list)`, `(require racket/trace)`, wrapper `define` + `trace` + `untrace`, and call-site substitution to wrapper names.
  - AC: The OneCompiler `_id` is randomized per call (9-char alnum).
  - AC: Parsing returns ordered events (call/return/output), per-function aggregation, raw stdout, and a `result` string built from non-trace lines in order.
  - AC: Normal OneCompiler path remains the default and unchanged.
  - AC: Unit tests cover wrapper generation, token substitution, trace parsing, and `_id` shape; any live trace tests are marked/optional.

- US-UI-RUN-001: As a learner, I can see run-mode animations for list construction and element-wise transforms so I understand how range/map/filter/sort/take affect data.
  - AC: Supported constructs animate: `range`, `map`, `filter`, `sort`, `take` (including `take (range ...)` and `sort (range ...)`), showing inputs and resulting lists.
  - AC: Animations use the app's visual design language and layout patterns consistently.
  - AC: `map` uses one consistent animation style for both numeric transforms and predicate callables (no alternate predicate-only layout).
  - AC: Predicate-style `map` results are displayed as `#t`/`#f` within the same map animation path.
  - AC: Map transformation hint text is derived from trace/value evidence and must not assume operators from function names (for example, custom `sqr` definitions must not be forced to `x * x`).
  - AC: If transformation structure is ambiguous, map hint text uses contextual fallback `x -> f(x)`.
  - AC: Map/filter animations show a scan cursor, keep/drop styling for elements, hide predicate boolean flashes, and keep partially built outputs visible as steps progress.
  - AC: Animation steps align with ordered trace call/return/output events and preserve evaluated value order; visual state resets on rerun/reset.
  - AC: Results shown in the animation match the evaluation result shown in Code View / Evaluation panel.

- US-UI-RUN-002: As a learner, I can see run-mode animations for list accessors and constructors so I understand `cons`, `first`, `rest`, and `empty?`.
  - AC: `cons` shows the new element joining the existing list (max 7 elements respected); `first`/`rest` highlight the head/tail; `empty?` visually distinguishes empty vs non-empty lists.
  - AC: Animations use our UI components and keep labels/legend consistent with builder pills.
  - AC: When trace data is available, the animation follows the same order/values as the trace; otherwise it derives the steps from the evaluated expression; visual state resets on rerun/reset.

- US-UI-RUN-003: As a learner, I can see run-mode animations for folds so I understand how `foldl` and `foldr` combine list elements with an accumulator.
  - AC: Both `foldl` and `foldr` show per-element combination order, current accumulator, and final result; operator/predicate labels are visible during the animation; predicate/operation booleans are not flashed to the learner.
  - AC: Supports built-in operators (`+`, `-`, `*`, `/`, `mod`, `<`, `>`, `<=`, `>=`, `=`) and simple lambdas defined in the builder where trace permits; if a function cannot be traced, the animation uses derived deterministic steps with the same inputs/outputs.
  - AC: Visual flow matches the product design system; timing is consistent with other run-mode animations; visual state resets on rerun/reset.

- US-UI-RUN-004: As a learner, I can see run-mode animations for `display` so I understand how string/number outputs are emitted.
  - AC: `display` renders the emitted value in the run-mode animation area using our typography/color system; quoted strings appear without surrounding quotes in the visual but keep quotes in Code View.
  - AC: Multiple displays in one evaluation appear in order and align with trace/output ordering.
  - AC: When no output is produced, the animation area reflects the "no output" state without errors.
  - AC: For list values, `(display x)` animates as `(...)`, while direct list evaluation without `display` reuses the same animation path but keeps quote style as `'(...)`.

- US-UI-RUN-005: As a learner, I can clearly see all list items during the `empty?` animation so I can understand why the result is `#true` or `#false`.
  - Maps to: REQ-UI-FUNC-024
  - AC: The scanner boundary dynamically scales to item count and viewport so all items remain visible inside the boundary.
  - AC: The list label is separated from the item lane and never overlaps items.
  - AC: The scanner bar sweep stays within the boundary and does not hide values.

- US-UI-RUN-006: As a learner, I can use Run controls that behave predictably per event so I can step through traces without losing context.
  - Maps to: REQ-UI-FUNC-029, REQ-UI-FUNC-030
  - AC: Event-end auto-pause sets Play to resume from the next event.
  - AC: If Play is pressed at event-end on the last event, playback wraps to the first event.
  - AC: If paused mid-event, Play resumes the same event rather than skipping.
  - AC: Back/Next are disabled while rendering/playing and for single-event traces.
  - AC: Replay reruns the current event and can interrupt an in-flight render safely.
  - AC: Event-end auto-pause emits three subtle play-button glow pulses.

- US-UI-RUN-007: As a learner, when paused mid-event I can skip to the previous/next event preview so I can reorient without auto-running animations.
  - Maps to: REQ-UI-FUNC-029, REQ-UI-FUNC-030
  - AC: If Back/Next is clicked while paused mid-event, the current in-flight event render is cancelled before changing selection.
  - AC: Back/Next moves exactly one event backward/forward by event index.
  - AC: After Back/Next, the selected event's first frame/heading is shown immediately (preview only), not the event-end frame.
  - AC: Back/Next does not autoplay; playback remains paused until Play is clicked.
  - AC: After manual skip selection, Play starts from the selected event start boundary.

- US-UI-RUN-008: As a learner, I can rely on predictable run-control state behavior so I always know whether playback is running, paused mid-event, or paused at an event boundary.
  - Maps to: REQ-UI-FUNC-029, REQ-UI-FUNC-030, REQ-CORE-FUNC-013
  - AC: Event boundaries are treated as completion points for exactly one normalized run event.
  - AC: Mid-event Pause keeps the same event selected, while boundary pause marks the event as completed.
  - AC: After boundary pause, Play advances to the next event and wraps from the last event to the first.
  - AC: Replay reruns the selected event from its start boundary after in-flight render invalidation completes.
  - AC: Control affordances match state (Back/Next enabled only in paused states with multiple events; Replay disabled when no events exist).

- US-DEV-RUN-001: As a developer, I can depend on a deterministic render invalidation contract so rapid control interactions do not produce stale animation frames.
  - Maps to: REQ-CORE-FUNC-014
  - AC: Every new render request invalidates prior render epochs before rendering the newly selected event.
  - AC: Stale render loops stop cooperative updates when epoch mismatch is detected.
  - AC: Back/Next/Replay/resize interactions maintain deterministic final selection and do not leave overlapping render tasks.

- US-UI-FBK-003: As a learner, I can keep my last Evaluation/Status message when switching from Run back to Edit so I do not lose execution context.
  - Maps to: REQ-UI-FUNC-027
  - AC: Clicking Edit after Run keeps the latest Evaluation/Status text, icon, color, and visibility state.
  - AC: Mode changes alone do not clear Evaluation/Status; only explicit evaluation events can replace it.

- US-UI-FBK-004: As an instructor demonstrating Racket programming on a projector, I can quickly increase browser zoom (or start with projector-aware zoom) so students can read the interface during screen sharing.
  - Maps to: REQ-UI-FUNC-031, REQ-UI-FUNC-032, REQ-UI-FUNC-033, REQ-UI-POL-005, REQ-UI-NFR-001
  - AC: On native desktop runtime, a Zoom control is visible in the appbar to the left of the Beginner toggle.
  - AC: Native in-app zoom click cycles in this exact order: `100% -> 125% -> 150% -> 100%`.
  - AC: Native in-app zoom applies to both Edit and Run views and remains active when switching between those modes.
  - AC: On web builds, in-app zoom control is not shown and users rely on browser-native zoom controls.
  - AC: Startup zoom precedence is: `RACKETLIST_STARTUP_ZOOM` override -> projector-aware `125%` default when detected/enabled -> otherwise `100%`.
  - AC: If projector/external-display detection is unavailable or fails, startup remains safe at `100%` and the app continues without errors.

- US-DEV-FBK-003: As a developer, I can normalize fragmented traced list tokens before visualization so run animations always match evaluated list values.
  - Maps to: REQ-CORE-FUNC-007
  - AC: Inputs like `"'(0" ... `"6)"` are normalized into `[0, 1, 2, 3, 4, 5, 6]` before animation mapping.
  - AC: Filter keep/drop matching uses normalized values and duplicate-aware matching.

- US-TEST-E2E-001: As a developer, I can run deterministic PR-safe UI smoke checks so that I can validate the app end-to-end without relying on flaky drag/drop automation or real network calls.
  - Maps to: REQ-E2E-FUNC-001, REQ-E2E-POL-001, REQ-E2E-FUNC-002, REQ-E2E-FUNC-003, REQ-E2E-POL-002
  - AC: A test-only automation hook is available only when `E2E_TEST_MODE=1`.
  - AC: The hook binds only to `127.0.0.1` (local machine).
  - AC: The hook supports reading state (`code_view`, `status`) for assertions.
  - AC: The hook supports applying actions (set code, clear, check syntax).
  - AC: When `E2E_STUB_ONECOMPILER=1`, the "check syntax" action does not call OneCompiler.
  - AC: There is a PR-safe test suite runnable with `uv run run-tests --lane e2e`.

- US-TEST-E2E-002: As a developer, I can optionally run manual/live UI smoke checks so that I can validate the full OneCompiler integration end-to-end.
  - AC: There is a manual/live test suite runnable with `uv run run-tests --lane live`.
  - AC: Manual/live E2E tests may call the real OneCompiler API and are clearly marked as optional.

- US-TEST-E2E-003: As a developer, I can run all standard test lanes via one canonical command so CI and docs stay consistent.
  - Maps to: REQ-DOC-POL-001
  - AC: `uv run run-tests` executes the default full non-live suite.
  - AC: `--lane core`, `--lane e2e`, and `--lane live` map to the documented lane presets.
  - AC: Targeted pytest invocations remain possible through passthrough args (`uv run run-tests -- <pytest args>`).

Related docs:
- [BA Requirements](BA_Requirements.md)
- [Tech Test Plan](../technical/Tech_TestPlan.md)
- [Document Registry](../Document_Registry.md)

Changelog:
- 2.10.4 (2026-04-06): Update beginner-mode range story criteria for explicit negative/zero-step rejection and insertion-time end normalization; split predicate story to document dedicated parity and type/sign pills.
- 2.10.2 (2026-04-05): Extend US-UI-RUN-001 acceptance criteria with trace/value-driven map hint requirements and contextual ambiguity fallback (`x -> f(x)`).
- 2.10.1 (2026-04-05): Update US-UI-RUN-006 acceptance criteria to require three subtle play-button glow pulses at event-end auto-pause.
- 2.10.0 (2026-04-05): Add explicit run-controller behavior stories for event-boundary semantics, control affordance expectations, and deterministic render invalidation under rapid interactions.
- 2.9.6 (2026-04-05): Align Examples Loader stories to grouped flat-list popup navigation and strict XML policy (paired doc wrapper semantics and paired example tags).
- 2.9.5 (2026-04-05): Add Examples Loader stories for popup browsing, version precedence in preview, replace-import semantics with beginner auto-off, code-text authoring constraints, and E2E import contract.
- 2.9.4 (2026-04-05): Scope instructor in-app zoom acceptance criteria to native runtime and set web behavior to browser-native zoom controls.
- 2.9.3 (2026-04-05): Clarify instructor zoom story to browser-first behavior with normalized native-style fallback when browser document zoom is unavailable.
- 2.9.2 (2026-04-05): Refine instructor presentation zoom story to require browser-zoom behavior across Edit/Run, keeping startup projector-aware precedence.
- 2.9.1 (2026-04-05): Add instructor-focused presentation zoom story with one-click 100/125/150 cycle, mode-persistent zoom, and projector-aware startup behavior.
- 2.7.7 (2026-04-04): Add terminal-comparator acceptance criterion for nested-list sort and clarify sort codegen trailing-comparator behavior in developer story.
- 2.7.6 (2026-04-04): Add canonical run-tests story and acceptance criteria; align mode wording to beginner naming and lane command examples.
- 2.7.5 (2026-04-04): Standardize all mode language to beginer mode for mode-gated sort and homogeneous-list acceptance criteria.
- 2.7.3 (2026-04-03): Clarify Run-mode story acceptance criteria for unified `map` animation path and `#t`/`#f` predicate output rendering.
- 2.7.2 (2026-04-01): Add user story for mid-event pause skip-preview behavior (cancel in-flight render, preview selected event start frame, no autoplay until Play).
- 2.7.1 (2026-04-01): Add run-sequence control story/ACs for event-end advance+wrap, mid-event resume, replay semantics, control disablement, and auto-pause glow.
- 2.7.0 (2026-03-31): Shift Run-mode story/ACs from define-bound list gating to capability-based animation eligibility (`Result:` + animatable operation or list-like fallback).
- 2.6.0 (2026-03-31): Add list-expression interoperability use cases, extend run-gating ACs from `list`-only to `list`/`range`/`'()`, and add new learner/developer stories for cross-path list semantics consistency.
- 2.4.3 (2026-03-28): Add AC clarifying quoted-list rendering differences between `display` and direct list evaluation while reusing display animation path.
- 2.4.2 (2026-03-28): Add stories and acceptance criteria for run-mode `empty?` visibility, Evaluation/Status persistence across mode switches, and trace-token normalization fidelity.
- 2.1.2 (2026-03-16): Add user story for mode-gated `sort` nested-list comparator behavior (Beginner ON/OFF).
- 2.0.4 (2026-02-26): Add developer story for trace-enabled OneCompiler backend with ordered trace parsing; bump header metadata.
- 1.2.1 (2026-01-14): Add missing story-to-requirement mappings for builder, list, and custom input stories.
- 1.2.0 (2026-01-14): Align E2E testing stories to standardized E2E hook requirement IDs.
- 1.1.0 (2026-01-14): Add standardized US IDs and link key stories to REQ IDs for traceability.
- 1.0.21 (2026-01-13): Allow intermediate `-` and trailing `.` states while typing bulk custom-number input in the palette (no deletion/red frame).
- 1.0.20 (2026-01-13): Clarify bulk custom-number entry is palette-only; in-builder num-custom is single-value only.
- 1.0.19 (2026-01-13): Add active-prevention acceptance criteria for custom number bulk entry in the palette (no double spaces; prevent 8th item; remove red-frame warning for these cases).
- 1.0.18 (2026-01-11): Clarify bulk custom-number spawning applies to palette double-click append.
- 1.0.17 (2026-01-11): Implement palette double-click insert targeting last interacted line.
- 1.0.16 (2026-01-11): Link Tech Messages doc from UI copy centralization story.
- 1.0.15 (2026-01-11): Add developer story for centralizing UI message constants.
- 1.0.14 (2026-01-11): Add user story for palette double-click append and a deferred follow-up story for last-interacted-line insertion.
- 1.0.13 (2026-01-11): Add user story for Run mode gating and blank Run panel.
- 1.0.12 (2026-01-04): Add user story for bulk number entry (space-separated) that spawns multiple number pills with list-capacity trimming.
- 1.0.11 (2026-01-04): Add acceptance criteria to suppress list hint dots at max length (7).
- 1.0.10 (2025-12-22): Update predicate selection story to allow pill-styled popup menus; add developer story for extracted custom input helpers + unit tests.
- 1.0.9 (2025-12-22): Added user stories for dual-lane deterministic E2E UI smoke tests (PR-safe + manual/live).
- 1.0.8 (2025-12-21): Refactored configuration and pill catalog into separate modules; added developer stories covering this.
- 1.0.7 (2025-12-21): Added user story for custom variable pill with naming validation.
- 1.0.6 (2025-12-21): Added user stories for `empty?` as its own pill and a custom string/text pill (max 5 chars); clarified predicate dropdown expectations.
- 1.0.5 (2025-12-21): Renamed toggle in story to "Beginner".
- 1.0.4 (2025-12-21): Updated list story to allow mixed lists; added beginer mode toggle story.
- 1.0.3 (2025-12-21): Added stories for Boolean & Null category and list constraints (max 7, no mixing).
- 1.0.2 (2025-12-21): Clarified custom number story to allow negatives and disallow leading-dot floats.
- 1.0.1 (2025-12-21): Added user story for custom number pill input with validation rules.
- 1.0.0 (2025-09-27): Baseline after review.
- 0.1.1 (2025-09-27): Added Related docs and Changelog sections.
- 0.1.0 (2025-09-27): Initial draft.



