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
| 3.12 | Conditionals:   if, cond, and, and or |
| 3.13 | [Dispatch:   case](case.html) |
| 3.14 | [Definitions:   define, define-syntax, ...](define.html) |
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

On this page:

|  |
| --- |
| [if](#%28form._%28%28quote._~23~25kernel%29._if%29%29) |
| [cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29) |
| [else](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._else%29%29) |
| [=>](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._~3d~3e%29%29) |
| [and](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29) |
| [or](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) |

Racket

[top](../index.html "up to the documentation top")  contents  [← prev](shared.html "backward to \"3.11 Constructing Graphs: shared\"")  [up](syntax.html "up to \"3 Syntactic Forms\"")  [next ->](case.html "forward to \"3.13 Dispatch: case\"")

### 3.12 Conditionals: [if](#%28form._%28%28quote._~23~25kernel%29._if%29%29), [cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29), [and](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29), and [or](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29)[🔗](#(part._if) "Link to here")ℹ

> > > ![+](finger.png)[Conditionals](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=conditionals.html&version=9.1) in [The Racket Guide](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=index.html&version=9.1) introduces conditionals.

> |  |
> | --- |
> | syntax  ([if](#%28form._%28%28quote._~23~25kernel%29._if%29%29) test-expr then-expr else-expr) |

Evaluates test-expr. If it produces any value other than
#f, then then-expr is evaluated, and its results are
the result for the [if](#%28form._%28%28quote._~23~25kernel%29._if%29%29) form. Otherwise, else-expr is
evaluated, and its results are the result for the [if](#%28form._%28%28quote._~23~25kernel%29._if%29%29)
form. The then-expr and else-expr are in tail
position with respect to the [if](#%28form._%28%28quote._~23~25kernel%29._if%29%29) form.

Examples:

> |  |
> | --- |
> | > ([if](#%28form._%28%28quote._~23~25kernel%29._if%29%29) ([positive?](number-types.html#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29) -5) ([error](exns.html#%28def._%28%28quote._~23~25kernel%29._error%29%29) "doesn't get here") 2) |
> | 2 |
> | > ([if](#%28form._%28%28quote._~23~25kernel%29._if%29%29) ([positive?](number-types.html#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29) 5) 1 ([error](exns.html#%28def._%28%28quote._~23~25kernel%29._error%29%29) "doesn't get here")) |
> | 1 |
> | > ([if](#%28form._%28%28quote._~23~25kernel%29._if%29%29) 'we-have-no-bananas "yes" "no") |
> | "yes" |

> |  |
> | --- |
> | syntax  ([cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29) cond-clause ...) |
> |  |
> | |  |  |  |  |  | | --- | --- | --- | --- | --- | | cond-clause |  | = |  | [test-expr then-body ...+] | |  |  | | |  | [[else](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._else%29%29) then-body ...+] | |  |  | | |  | [test-expr [=>](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._~3d~3e%29%29) proc-expr] | |  |  | | |  | [test-expr] | |

> > > ![+](finger.png)[Chaining Tests: cond](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=conditionals.html%23%2528part._cond%2529&version=9.1) in [The Racket Guide](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=index.html&version=9.1) introduces [cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29).

A cond-clause that starts with [else](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._else%29%29) must be the last
cond-clause.

If no cond-clauses are present, the result is [#<void>](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=void_undefined.html&version=9.1).

If only a [[else](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._else%29%29) then-body [...+](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=syntax&rel=stxparse-patterns.html%23%2528form._%2528%2528lib._syntax%252Fparse..rkt%2529._......%252B%2529%2529&version=9.1)] is present, then the
then-bodys are evaluated. The results from all but the last
then-body are ignored. The results of the last
then-body, which is in tail position with respect to the
[cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29) form, are the results for the whole [cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29)
form.

Otherwise, the first test-expr is evaluated. If it produces
#f, then the result is the same as a [cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29) form with
the remaining cond-clauses, in tail position with respect to
the original [cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29) form. Otherwise, evaluation depends on the
form of the cond-clause:

> > |  |
> > | --- |
> > | [test-expr then-body ...+] |
>
> The then-bodys are
> evaluated in order, and the results from all but the last
> then-body are ignored. The results of the last
> then-body, which is in tail position with respect to the
> [cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29) form, provides the result for the whole [cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29)
> form.

> > |  |
> > | --- |
> > | [test-expr [=>](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._~3d~3e%29%29) proc-expr] |
>
> The proc-expr is
> evaluated, and it must produce a procedure that accepts one argument,
> otherwise the [exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised. The procedure is applied
> to the result of test-expr in tail position with respect to
> the [cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29) expression.

> > |  |
> > | --- |
> > | [test-expr] |
>
> The result of the test-expr is
> returned as the result of the [cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29) form. The
> test-expr is not in tail position.

Examples:

> |  |
> | --- |
> | > ([cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29)) |
> | |  | | --- | | > ([cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29) | | [[else](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._else%29%29) 5]) | |
> | 5 |
> | |  | | --- | | > ([cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29) | | [([positive?](number-types.html#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29) -5) ([error](exns.html#%28def._%28%28quote._~23~25kernel%29._error%29%29) "doesn't get here")] | | [([zero?](number-types.html#%28def._%28%28quote._~23~25kernel%29._zero~3f%29%29) -5) ([error](exns.html#%28def._%28%28quote._~23~25kernel%29._error%29%29) "doesn't get here, either")] | | [([positive?](number-types.html#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29) 5) 'here]) | |
> | 'here |
> | |  | | --- | | > ([cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29) | | [([member](pairs.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29) 2 '(1 2 3)) [=>](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._~3d~3e%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (l) ([map](pairs.html#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29) [-](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._-%29%29) l))]) | |
> | '(-2 -3) |
> | |  | | --- | | > ([cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29) | | [([member](pairs.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29) 2 '(1 2 3))]) | |
> | '(2 3) |

> |  |
> | --- |
> | syntax  [else](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._else%29%29) |

Recognized specially within forms like [cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29). An
[else](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._else%29%29) form as an expression is a syntax error.

> |  |
> | --- |
> | syntax  [=>](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._~3d~3e%29%29) |

Recognized specially within forms like [cond](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._cond%29%29). A
[=>](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._~3d~3e%29%29) form as an expression is a syntax error.

> |  |
> | --- |
> | syntax  ([and](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29) expr ...) |

> > > ![+](finger.png)[Combining Tests: and and or](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=conditionals.html%23%2528part._and%252Bor%2529&version=9.1) in [The Racket Guide](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=index.html&version=9.1) introduces [and](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29).

If no exprs are provided, then result is #t.

If a single expr is provided, then it is in tail position, so
the results of the [and](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29) expression are the results of the
expr.

Otherwise, the first expr is evaluated. If it produces
#f, the result of the [and](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29) expression is
#f. Otherwise, the result is the same as an [and](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29)
expression with the remaining exprs in tail position with
respect to the original [and](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29) form.

Examples:

> |  |
> | --- |
> | > ([and](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29)) |
> | #t |
> | > ([and](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29) 1) |
> | 1 |
> | > ([and](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29) ([values](values.html#%28def._%28%28quote._~23~25kernel%29._values%29%29) 1 2)) |
> | |  | | --- | | 1 | | 2 | |
> | > ([and](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29) #f ([error](exns.html#%28def._%28%28quote._~23~25kernel%29._error%29%29) "doesn't get here")) |
> | #f |
> | > ([and](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29) #t 5) |
> | 5 |

> |  |
> | --- |
> | syntax  ([or](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) expr ...) |

> > > ![+](finger.png)[Combining Tests: and and or](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=conditionals.html%23%2528part._and%252Bor%2529&version=9.1) in [The Racket Guide](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=index.html&version=9.1) introduces [or](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29).

If no exprs are provided, then result is #f.

If a single expr is provided, then it is in tail position, so
the results of the [or](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) expression are the results of the
expr.

Otherwise, the first expr is evaluated. If it produces a
value other than #f, that result is the result of the
[or](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) expression. Otherwise, the result is the same as an
[or](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) expression with the remaining exprs in tail
position with respect to the original [or](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) form.

Examples:

> |  |
> | --- |
> | > ([or](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29)) |
> | #f |
> | > ([or](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) 1) |
> | 1 |
> | > ([or](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) ([values](values.html#%28def._%28%28quote._~23~25kernel%29._values%29%29) 1 2)) |
> | |  | | --- | | 1 | | 2 | |
> | > ([or](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) 5 ([error](exns.html#%28def._%28%28quote._~23~25kernel%29._error%29%29) "doesn't get here")) |
> | 5 |
> | > ([or](#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) #f 5) |
> | 5 |

[top](../index.html "up to the documentation top")  contents  [← prev](shared.html "backward to \"3.11 Constructing Graphs: shared\"")  [up](syntax.html "up to \"3 Syntactic Forms\"")  [next ->](case.html "forward to \"3.13 Dispatch: case\"")