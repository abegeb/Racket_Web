# Racket List Compatibility Report

Title: Racket List Compatibility Report
Version: 1.2.0
Status: Baseline
Owner: Suharda Silva & Gebrekidan Berhe (analysis prepared with GitHub Copilot)
Last updated: 2026-04-06
Summary:
Comparison of current RacketList student-facing pills and grammar against official Racket documentation and examples.

## Source basis
- Official docs snapshot version: 9.1
- Retrieved from docs.racket-lang.org via MCP and stored in this folder under sources/
- Key reference areas used:
  - Pairs and Lists (list functions, map/filter/fold/sort/take/range/cons/first/rest/empty?)
  - Booleans (#t/#f, not, truthiness)
  - Conditionals (if/and/or syntax forms and short-circuit semantics)
  - Number Types (`number?`, `integer?`, `positive?`, `negative?`, `even?`, `odd?`)
  - Generic Numerics (arithmetic and numeric comparisons)
  - Strings (`string?` and string datatype semantics)
  - Definitions (`define` forms)
  - Writing (`display` behavior)

## Current student tool surface (from pills)
Supported core pills and forms:
- define
- list
- display
- range
- take
- sort
- cons
- first
- rest
- filter
- map
- foldl/foldr (dropdown)
- predicates: number?/integer?/positive?/negative?/string?, even?/odd?, empty?
- logic: and/or/not (as logic pill dropdown)
- operators: + - * / mod and comparators = < > <= >=
- literals: number, string, #t, #f, '()

## Pill-to-source coverage map
The local snapshot set covers all currently buildable expression-builder constructs.

- `list`, `range`, `take`, `sort`, `cons`, `first`, `rest`, `filter`, `map`, `foldl`, `foldr`, `empty?`, `'()`: `sources/racket-pairs-and-lists-v9.1.md`
- `#t`, `#f`, `not`: `sources/racket-booleans-v9.1.md`
- `and`, `or`: `sources/racket-conditionals-if-and-or-v9.1.md`
- `number?`, `integer?`, `positive?`, `negative?`, `even?`, `odd?`: `sources/racket-number-types-v9.1.md`
- `+`, `-`, `*`, `/`, `mod`, `=`, `<`, `>`, `<=`, `>=`: `sources/racket-generic-numbers-v9.1.md`
- `string?`: `sources/racket-strings-v9.1.md`
- `define`: `sources/racket-define-v9.1.md`
- `display`: `sources/racket-writing-v9.1.md`

## Compatibility summary
Alignment with official behavior:
- Core list pipeline forms are present and generate valid Racket syntax for common teaching examples.
- #t/#f truth values and not are consistent with Racket boolean semantics.
- map/filter/fold/sort/take/range/basic pair/list selectors are available for standard beginner workflows.

Intentional constraints/differences (educational):
- List length cap: explicit max 7 elements in builder validation.
- Optional beginer mode: homogeneous list element types enforced when enabled.
- Strict custom-number input policy: max 3 digits / short float patterns.
- Grammar is category-and-label guided, not full general expression AST.
- Builder validates a restricted safe subset before runtime execution.

## Detailed differences vs official Racket behavior

### 1) Arity and generality reductions
- map/filter/fold currently support only a restricted single-list learning path.
- Official Racket supports multiple list arguments for map/andmap/ormap/for-each and broader fold arities.
- Impact: some valid multi-list Racket programs cannot be built directly with current pills.

### 2) List source restrictions in builder slots
- For list-consuming positions, builder typically allows variable, list, range, or '() (plus specific fold/map compatibility branch).
- Official Racket accepts any expression evaluating to a compatible value.
- Impact: some expression-first forms (for example nested computed list sources not represented by current pills) are blocked in-builder.

### 3) and/or representation
- In Racket, and/or are syntax forms with short-circuit semantics.
- In app UX they are presented as a logic pill with fixed-arity construction constraints.
- Generated code remains legal, but construction flexibility is reduced compared to general Racket expression composition.

### 4) empty? usage model
- Builder routes empty? through list-source-oriented grammar.
- In Racket docs, null?/empty? style checks are general predicates over values (returning #f for non-empty/non-null values).
- Impact: stricter builder guidance than runtime language permissiveness.

### 5) sort/take parameter richness
- sort in official racket/list supports richer comparator/key patterns than exposed by current operator-focused pill UX.
- take semantics in Racket include runtime constraints (for example index bounds) not pre-validated by full static list-length reasoning in all builder paths.
- Impact: some runtime errors are still language-level, not fully prevented at build time.

## Missing functionality (candidate roadmap items)
Not currently exposed as pills, despite presence in official list ecosystem:
- andmap, ormap, for-each
- filter-map, filter-not, append-map
- inclusive-range
- list-tail, list-ref, append, reverse, member/assoc families
- key-oriented sort options and richer comparator functions

These are not bugs by default; many are likely outside the intended beginner scope.

## Intentional differences (explicit)
These appear deliberate and should be evaluated as policy decisions, not defects:
- Max 7 list elements
- Optional homogeneous-list beginer mode
- Simplified expression grammar to avoid advanced nesting complexity
- Strict custom input guards to reduce invalid student states

## Evaluation checklist for maintainers
When deciding whether to close gaps, evaluate each item by:
- Pedagogical value for target learners
- UI complexity and cognitive load
- Testability in non-e2e lanes
- Risk of introducing grammar ambiguity/regression

Suggested decision labels:
- Keep intentional
- Add as optional advanced mode
- Add to default curriculum
- Defer
