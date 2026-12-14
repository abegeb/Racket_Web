|  |  |  |
| --- | --- | --- |
| ► |  | [The Racket Reference](index.html) |

|  |  |
| --- | --- |
| 1 | [Language Model](model.html) |
| 2 | [Notation for Documentation](notation.html) |
| 3 | [Syntactic Forms](syntax.html) |
| 4 | [Datatypes](data.html) |
| 5 | [Structures](structures.html) |
| 6 | [Classes and Objects](mzlib_class.html) |
| 7 | [Units](mzlib_unit.html) |
| 8 | [Contracts](contracts.html) |
| 9 | [Pattern Matching](match.html) |
| 10 | [Control Flow](control.html) |
| 11 | [Concurrency and Parallelism](concurrency.html) |
| 12 | [Macros](Macros.html) |
| 13 | [Input and Output](input-and-output.html) |
| 14 | [Reflection and Security](security.html) |
| 15 | [Operating System](os.html) |
| 16 | [Memory Management](memory.html) |
| 17 | [Unsafe Operations](unsafe.html) |
| 18 | [Running Racket](running.html) |
|  | [Bibliography](doc-bibliography.html) |
|  | [Index](doc-index.html) |

|  |  |  |
| --- | --- | --- |
| ▼ | 3 | [Syntactic Forms](syntax.html) |

|  |  |
| --- | --- |
| 3.1 | [Modules:   module, module\*, ...](module.html) |
| 3.2 | [Importing and Exporting:   require and provide](require.html) |
| 3.3 | [Literals:   quote and #%datum](quote.html) |
| 3.4 | [Expression Wrapper:   #%expression](__expression.html) |
| 3.5 | [Variable References and #%top](__top.html) |
| 3.6 | [Locations:   #%variable-reference](Locations____variable-reference.html) |
| 3.7 | [Procedure Applications and #%app](application.html) |
| 3.8 | [Procedure Expressions:   lambda and case-lambda](lambda.html) |
| 3.9 | [Local Binding:   let, let\*, letrec, ...](let.html) |
| 3.10 | [Local Definitions:   local](local.html) |
| 3.11 | [Constructing Graphs:   shared](shared.html) |
| 3.12 | [Conditionals:   if, cond, and, and or](if.html) |
| 3.13 | [Dispatch:   case](case.html) |
| 3.14 | Definitions:   define, define-syntax, ... |
| 3.15 | [Sequencing:   begin, begin0, and begin-for-syntax](begin.html) |
| 3.16 | [Guarded Evaluation:   when and unless](when_unless.html) |
| 3.17 | [Assignment:   set! and set!-values](set_.html) |
| 3.18 | [Iterations and Comprehensions:   for, for/  list, ...](for.html) |
| 3.19 | [Continuation Marks:   with-continuation-mark](wcm.html) |
| 3.20 | [Quasiquoting:   quasiquote, unquote, and unquote-splicing](quasiquote.html) |
| 3.21 | [Syntax Quoting:   quote-syntax](Syntax_Quoting__quote-syntax.html) |
| 3.22 | [Interaction Wrapper:   #%top-interaction](__top-interaction.html) |
| 3.23 | [Blocks:   block](block.html) |
| 3.24 | [Internal-Definition Limiting:   #%stratified-body](stratified-body.html) |
| 3.25 | [Performance Hints:   begin-encourage-inline](performance-hint.html) |
| 3.26 | [Importing Modules Lazily:   lazy-require](lazy-require.html) |

|  |  |  |
| --- | --- | --- |
| ► | 3.14 | Definitions:   define, define-syntax, ... |

|  |  |
| --- | --- |
| 3.14.1 | [require Macros](#%28part._require-syntax%29) |
| 3.14.2 | [provide Macros](#%28part._provide-syntax%29) |

On this page:

|  |
| --- |
| [define](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) |
| [define-values](#%28form._%28%28quote._~23~25kernel%29._define-values%29%29) |
| [define-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-syntax%29%29) |
| [define-syntaxes](#%28form._%28%28quote._~23~25kernel%29._define-syntaxes%29%29) |
| [define-for-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-for-syntax%29%29) |
| [define-values-for-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fdefine..rkt%29._define-values-for-syntax%29%29) |
| 3.14.1 [require Macros](#%28part._require-syntax%29) |
| [define-require-syntax](#%28form._%28%28lib._racket%2Frequire-syntax..rkt%29._define-require-syntax%29%29) |
| [syntax-local-require-introduce](#%28def._%28%28lib._racket%2Frequire-syntax..rkt%29._syntax-local-require-introduce%29%29) |
| 3.14.2 [provide Macros](#%28part._provide-syntax%29) |
| [define-provide-syntax](#%28form._%28%28lib._racket%2Fprovide-syntax..rkt%29._define-provide-syntax%29%29) |
| [syntax-local-provide-introduce](#%28def._%28%28lib._racket%2Fprovide-syntax..rkt%29._syntax-local-provide-introduce%29%29) |

Racket

[top](../index.html "up to the documentation top")  contents  [← prev](case.html "backward to \"3.13 Dispatch: case\"")  [up](syntax.html "up to \"3 Syntactic Forms\"")  [next →](begin.html "forward to \"3.15 Sequencing: begin, begin0, and begin-for-syntax\"")

### 3.14 Definitions: [define](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29), [define-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-syntax%29%29), ...[🔗](#(part._define) "Link to here")ℹ

> > > ![+](finger.png)[Definitions: define](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=define.html&version=9.1) in [The Racket Guide](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=index.html&version=9.1) introduces definitions.

> |  |
> | --- |
> | syntax  ([define](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) id expr) |
> | ([define](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) (head args) body ...+) |
> |  |
> | |  |  |  |  |  | | --- | --- | --- | --- | --- | | head |  | = |  | id | |  |  | | |  | (head args) | |  |  |  |  |  | | args |  | = |  | arg ... | |  |  | | |  | arg ... . rest-id | |  |  |  |  |  | | arg |  | = |  | arg-id | |  |  | | |  | [arg-id default-expr] | |  |  | | |  | keyword arg-id | |  |  | | |  | keyword [arg-id default-expr] | |

The first form [bind](syntax-model.html#%28tech._bind%29)s id to the result of
expr, and the second form [bind](syntax-model.html#%28tech._bind%29)s id to a
procedure. In the second case, the generated procedure is
(CVT (head args) body [...+](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=syntax&rel=stxparse-patterns.html%23%2528form._%2528%2528lib._syntax%252Fparse..rkt%2529._......%252B%2529%2529&version=9.1)), using the CVT meta-function
defined as follows:

> |  |
> | --- |
> | (CVT (id . kw-formals) . datum)   [=](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3d%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) kw-formals . datum) |
> | (CVT (head . kw-formals) . datum) [=](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3d%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) kw-formals expr) |
> | if (CVT head . datum) [=](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3d%29%29) expr |

In an [internal-definition context](syntax-model.html#%28tech._internal._definition._context%29), a [define](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) form
introduces a local binding; see [Internal Definitions](syntax-model.html#%28part._intdef-body%29).
At the top level, the top-level binding for id is created after
evaluating expr, if it does not exist already, and the
top-level mapping of id (in the [namespace](syntax-model.html#%28tech._namespace%29) linked
with the compiled definition) is set to the binding at the same time.

In a context that allows [liberal expansion](stxtrans.html#%28tech._liberal._expansion%29) of [define](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29),
id is bound as syntax if expr is an immediate
[lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) form with keyword arguments or args include
keyword arguments.

Examples:

> |  |
> | --- |
> | ([define](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) x 10) |
> |  |
> | > x |
> | 10 |
> |  |
> | |  | | --- | | ([define](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) (f x) | | ([+](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) x 1)) | |
> |  |
> | > (f 10) |
> | 11 |
> |  |
> | |  | | --- | | ([define](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) ((f x) [y 20]) | | ([+](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) x y)) | |
> |  |
> | > ((f 10) 30) |
> | 40 |
> | > ((f 10)) |
> | 30 |

> |  |
> | --- |
> | syntax  ([define-values](#%28form._%28%28quote._~23~25kernel%29._define-values%29%29) (id ...) expr) |

Evaluates the expr, and [bind](syntax-model.html#%28tech._bind%29)s the results to the
ids, in order, if the number of results matches the number of
ids; if expr produces a different number of results,
the [exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised.

In an [internal-definition context](syntax-model.html#%28tech._internal._definition._context%29) (see [Internal Definitions](syntax-model.html#%28part._intdef-body%29)),
a [define-values](#%28form._%28%28quote._~23~25kernel%29._define-values%29%29) form introduces local bindings.
At the top level, the top-level binding for each id is
created after evaluating expr, if it does not exist already,
and the top-level mapping of each id (in the
[namespace](syntax-model.html#%28tech._namespace%29) linked with the compiled definition) is set to
the binding at the same time.

Examples:

> |  |
> | --- |
> | > ([define-values](#%28form._%28%28quote._~23~25kernel%29._define-values%29%29) () ([values](values.html#%28def._%28%28quote._~23~25kernel%29._values%29%29))) |
> | > ([define-values](#%28form._%28%28quote._~23~25kernel%29._define-values%29%29) (x y z) ([values](values.html#%28def._%28%28quote._~23~25kernel%29._values%29%29) 1 2 3)) |
> | > z |
> | 3 |

If a [define-values](#%28form._%28%28quote._~23~25kernel%29._define-values%29%29) form for a function definition in a module
body has a 'compiler-hint:cross-module-inline
[syntax property](stxprops.html#%28tech._syntax._property%29) with a true value, then the Racket treats the
property as a performance hint. See
[Function-Call Optimizations](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=performance.html%23%2528part._func-call-performance%2529&version=9.1) in [The Racket Guide](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=index.html&version=9.1) for more
information, and see also [begin-encourage-inline](performance-hint.html#%28form._%28%28lib._racket%2Fperformance-hint..rkt%29._begin-encourage-inline%29%29).

> |  |
> | --- |
> | syntax  ([define-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-syntax%29%29) id expr) |
> | ([define-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-syntax%29%29) (head args) body ...+) |

The first form creates a [transformer](syntax-model.html#%28tech._transformer%29) binding (see
[Transformer Bindings](syntax-model.html#%28part._transformer-model%29)) of id with the value of
expr, which is an expression at [phase level](syntax-model.html#%28tech._phase._level%29) 1 relative
to the surrounding context. (See [Identifiers, Binding, and Scopes](syntax-model.html#%28part._id-model%29) for information
on [phase levels](syntax-model.html#%28tech._phase._level%29).) Evaluation of expr side is
[parameterize](parameters.html#%28form._%28%28lib._racket%2Fprivate%2Fmore-scheme..rkt%29._parameterize%29%29)d to set [current-namespace](Namespaces.html#%28def._%28%28quote._~23~25kernel%29._current-namespace%29%29) as in
[let-syntax](let.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._let-syntax%29%29).

The second form is a shorthand the same as for [define](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29); it
expands to a definition of the first form where the expr is a
[lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) form.

In an [internal-definition context](syntax-model.html#%28tech._internal._definition._context%29) (see [Internal Definitions](syntax-model.html#%28part._intdef-body%29)),
a [define-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-syntax%29%29) form introduces a local binding.

Examples:

> |  |  |  |  |  |
> | --- | --- | --- | --- | --- |
> | |  | | --- | | > ([define-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-syntax%29%29) foo | | ([syntax-rules](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._syntax-rules%29%29) () | | (([\_](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29.__%29%29) a [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29)) | | ([printf](Writing.html#%28def._%28%28quote._~23~25kernel%29._printf%29%29) "~a\n" ([list](pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29) a [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29)))))) | |
> | > (foo 1 2 3 4) |
> | (1 2 3 4) |
> | |  | | --- | | > ([define-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-syntax%29%29) (bar syntax-object) | | ([syntax-case](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._syntax-case%29%29) syntax-object () | | (([\_](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29.__%29%29) a [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29)) | | #'([printf](Writing.html#%28def._%28%28quote._~23~25kernel%29._printf%29%29) "~a\n" ([list](pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29) a [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29)))))) | |
> | > (bar 1 2 3 4) |
> | (1 2 3 4) |

> |  |
> | --- |
> | syntax  ([define-syntaxes](#%28form._%28%28quote._~23~25kernel%29._define-syntaxes%29%29) (id ...) expr) |

Like [define-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-syntax%29%29), but creates a [transformer](syntax-model.html#%28tech._transformer%29) binding
for each id. The expr should produce as many values
as ids, and each value is bound to the corresponding
id.

When expr produces zero values for a top-level
[define-syntaxes](#%28form._%28%28quote._~23~25kernel%29._define-syntaxes%29%29) (i.e., not in a module or internal-definition
position), then the ids are effectively declared without
binding; see [Macro-Introduced Bindings](syntax-model.html#%28part._macro-introduced-bindings%29).

In an [internal-definition context](syntax-model.html#%28tech._internal._definition._context%29) (see [Internal Definitions](syntax-model.html#%28part._intdef-body%29)),
a [define-syntaxes](#%28form._%28%28quote._~23~25kernel%29._define-syntaxes%29%29) form introduces local bindings.

Examples:

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | |  | | --- | | > ([define-syntaxes](#%28form._%28%28quote._~23~25kernel%29._define-syntaxes%29%29) (foo1 foo2 foo3) | | ([let](let.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._let%29%29) ([transformer1 ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (syntax-object) | | ([syntax-case](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._syntax-case%29%29) syntax-object () | | [([\_](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29.__%29%29)) #'1]))] | | [transformer2 ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (syntax-object) | | ([syntax-case](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._syntax-case%29%29) syntax-object () | | [([\_](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29.__%29%29)) #'2]))] | | [transformer3 ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (syntax-object) | | ([syntax-case](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._syntax-case%29%29) syntax-object () | | [([\_](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29.__%29%29)) #'3]))]) | | ([values](values.html#%28def._%28%28quote._~23~25kernel%29._values%29%29) transformer1 | | transformer2 | | transformer3))) | |
> | > (foo1) |
> | 1 |
> | > (foo2) |
> | 2 |
> | > (foo3) |
> | 3 |

> |  |
> | --- |
> | syntax  ([define-for-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-for-syntax%29%29) id expr) |
> | ([define-for-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-for-syntax%29%29) (head args) body ...+) |

Like [define](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29), except that the binding is at [phase level](syntax-model.html#%28tech._phase._level%29)
1 instead of [phase level](syntax-model.html#%28tech._phase._level%29) 0 relative to its context. The
expression for the binding is also at [phase level](syntax-model.html#%28tech._phase._level%29) 1. (See
[Identifiers, Binding, and Scopes](syntax-model.html#%28part._id-model%29) for information on [phase levels](syntax-model.html#%28tech._phase._level%29).) The form
is a shorthand for ([begin-for-syntax](begin.html#%28form._%28%28quote._~23~25kernel%29._begin-for-syntax%29%29) ([define](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) id expr)) or
([begin-for-syntax](begin.html#%28form._%28%28quote._~23~25kernel%29._begin-for-syntax%29%29) ([define](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) (head args) body [...+](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=syntax&rel=stxparse-patterns.html%23%2528form._%2528%2528lib._syntax%252Fparse..rkt%2529._......%252B%2529%2529&version=9.1))).

Within a module, bindings introduced by [define-for-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-for-syntax%29%29)
must appear before their uses or in the same
[define-for-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-for-syntax%29%29) form (i.e., the [define-for-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-for-syntax%29%29)
form must be expanded before the use is expanded). In particular,
mutually recursive functions bound by [define-for-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-for-syntax%29%29) must
be defined by the same [define-for-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-for-syntax%29%29) form.

Examples:

> |  |
> | --- |
> | > ([define-for-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-for-syntax%29%29) helper 2) |
> | |  | | --- | | > ([define-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-syntax%29%29) (make-two syntax-object) | | ([printf](Writing.html#%28def._%28%28quote._~23~25kernel%29._printf%29%29) "helper is ~a\n" helper) | | #'2) | |
> | > (make-two) |
> | helper is 2 |
> | 2 |
> | ; ‘helper' is not bound in the runtime phase |
> | > helper |
> | helper: undefined; |
> | cannot reference an identifier before its definition |
> | in module: top-level |
> | |  | | --- | | > ([define-for-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-for-syntax%29%29) (filter-ids ids) | | ([filter](pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._filter%29%29) [identifier?](stxops.html#%28def._%28%28lib._racket%2Fprivate%2Fstx..rkt%29._identifier~3f%29%29) ids)) | |
> | |  | | --- | | > ([define-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-syntax%29%29) (show-variables syntax-object) | | ([syntax-case](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._syntax-case%29%29) syntax-object () | | [([\_](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29.__%29%29) expr [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29)) | | ([with-syntax](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._with-syntax%29%29) ([(only-ids [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29)) | | (filter-ids ([syntax->list](stxops.html#%28def._%28%28quote._~23~25kernel%29._syntax-~3elist%29%29) #'(expr [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29))))]) | | #'([list](pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29) only-ids [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29)))])) | |
> | |  | | --- | | > ([let](let.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._let%29%29) ([a 1] [b 2] [c 3]) | | (show-variables a 5 2 b c)) | |
> | '(1 2 3) |

> |  |
> | --- |
> | syntax  ([define-values-for-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fdefine..rkt%29._define-values-for-syntax%29%29) (id ...) expr) |

Like [define-for-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-for-syntax%29%29), but expr must produce as
many values as supplied ids, and all of the ids are
bound (at [phase level](syntax-model.html#%28tech._phase._level%29) 1).

Examples:

> |  |
> | --- |
> | > ([define-values-for-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fdefine..rkt%29._define-values-for-syntax%29%29) (foo1 foo2) ([values](values.html#%28def._%28%28quote._~23~25kernel%29._values%29%29) 1 2)) |
> | |  | | --- | | > ([define-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-syntax%29%29) (bar syntax-object) | | ([printf](Writing.html#%28def._%28%28quote._~23~25kernel%29._printf%29%29) "foo1 is ~a foo2 is ~a\n" foo1 foo2) | | #'2) | |
> | > (bar) |
> | foo1 is 1 foo2 is 2 |
> | 2 |

#### 3.14.1 [require](require.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._require%29%29) Macros[🔗](#(part._require-syntax) "Link to here")ℹ

|  |  |
| --- | --- |
| ([require](require.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._require%29%29) [racket/require-syntax](#%28mod-path._racket%2Frequire-syntax%29)) | package: [base](https://pkgs.racket-lang.org/package/base "Install this package using `raco pkg install base`") |

The bindings documented in this section are provided by the [racket/require-syntax](#%28mod-path._racket%2Frequire-syntax%29) library, not [racket/base](index.html) or [racket](index.html).

> |  |
> | --- |
> | syntax  ([define-require-syntax](#%28form._%28%28lib._racket%2Frequire-syntax..rkt%29._define-require-syntax%29%29) id proc-expr) |
> | ([define-require-syntax](#%28form._%28%28lib._racket%2Frequire-syntax..rkt%29._define-require-syntax%29%29) (id args ...) body ...+) |

The first form is like [define-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-syntax%29%29), but for a
[require](require.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._require%29%29) sub-form. The proc-expr must produce a
procedure that accepts and returns a syntax object representing a
[require](require.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._require%29%29) sub-form.

This form expands to [define-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-syntax%29%29) with a use of
[make-require-transformer](stxtrans.html#%28def._%28%28lib._racket%2Frequire-transform..rkt%29._make-require-transformer%29%29) (see [require Transformers](stxtrans.html#%28part._require-trans%29) for
more information).

The second form is a shorthand the same as for [define-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-syntax%29%29); it
expands to a definition of the first form where the proc-expr is a
[lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) form.

> |  |
> | --- |
> | procedure  ([syntax-local-require-introduce](#%28def._%28%28lib._racket%2Frequire-syntax..rkt%29._syntax-local-require-introduce%29%29) stx) → [syntax?](stxops.html#%28def._%28%28quote._~23~25kernel%29._syntax~3f%29%29) |
> | stx : [syntax?](stxops.html#%28def._%28%28quote._~23~25kernel%29._syntax~3f%29%29) |

For backward compatibility only; equivalent to [syntax-local-introduce](stxtrans.html#%28def._%28%28quote._~23~25kernel%29._syntax-local-introduce%29%29).

Changed in version 6.90.0.29 of package base: Made equivalent to [syntax-local-introduce](stxtrans.html#%28def._%28%28quote._~23~25kernel%29._syntax-local-introduce%29%29).

#### 3.14.2 [provide](require.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._provide%29%29) Macros[🔗](#(part._provide-syntax) "Link to here")ℹ

|  |  |
| --- | --- |
| ([require](require.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._require%29%29) [racket/provide-syntax](#%28mod-path._racket%2Fprovide-syntax%29)) | package: [base](https://pkgs.racket-lang.org/package/base "Install this package using `raco pkg install base`") |

The bindings documented in this section are provided by the [racket/provide-syntax](#%28mod-path._racket%2Fprovide-syntax%29) library, not [racket/base](index.html) or [racket](index.html).

> |  |
> | --- |
> | syntax  ([define-provide-syntax](#%28form._%28%28lib._racket%2Fprovide-syntax..rkt%29._define-provide-syntax%29%29) id proc-expr) |
> | ([define-provide-syntax](#%28form._%28%28lib._racket%2Fprovide-syntax..rkt%29._define-provide-syntax%29%29) (id args ...) body ...+) |

The first form is like [define-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-syntax%29%29), but for a
[provide](require.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._provide%29%29) sub-form. The proc-expr must produce a
procedure that accepts and returns a syntax object representing a
[provide](require.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._provide%29%29) sub-form.

This form expands to [define-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-syntax%29%29) with a use of
[make-provide-transformer](stxtrans.html#%28def._%28%28lib._racket%2Fprovide-transform..rkt%29._make-provide-transformer%29%29) (see [provide Transformers](stxtrans.html#%28part._provide-trans%29) for
more information).

The second form is a shorthand the same as for [define-syntax](#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define-syntax%29%29); it
expands to a definition of the first form where the [expr](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=syntax&rel=Library_Syntax_Classes_and_Literal_Sets.html%23%2528form._%2528%2528lib._syntax%252Fparse..rkt%2529._expr%2529%2529&version=9.1) is a
[lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) form.

> |  |
> | --- |
> | procedure  ([syntax-local-provide-introduce](#%28def._%28%28lib._racket%2Fprovide-syntax..rkt%29._syntax-local-provide-introduce%29%29) stx) → [syntax?](stxops.html#%28def._%28%28quote._~23~25kernel%29._syntax~3f%29%29) |
> | stx : [syntax?](stxops.html#%28def._%28%28quote._~23~25kernel%29._syntax~3f%29%29) |

For backward compatibility only; equivalent to [syntax-local-introduce](stxtrans.html#%28def._%28%28quote._~23~25kernel%29._syntax-local-introduce%29%29).

Changed in version 6.90.0.29 of package base: Made equivalent to [syntax-local-introduce](stxtrans.html#%28def._%28%28quote._~23~25kernel%29._syntax-local-introduce%29%29).

[top](../index.html "up to the documentation top")  contents  [← prev](case.html "backward to \"3.13 Dispatch: case\"")  [up](syntax.html "up to \"3 Syntactic Forms\"")  [next →](begin.html "forward to \"3.15 Sequencing: begin, begin0, and begin-for-syntax\"")