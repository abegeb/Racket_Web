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
| ► | 4 | [Datatypes](data.html) |

|  |  |
| --- | --- |
| 4.1 | [Equality](Equality.html) |
| 4.2 | [Booleans](booleans.html) |
| 4.3 | [Numbers](numbers.html) |
| 4.4 | [Strings](strings.html) |
| 4.5 | [Byte Strings](bytestrings.html) |
| 4.6 | [Characters](characters.html) |
| 4.7 | [Symbols](symbols.html) |
| 4.8 | [Regular Expressions](regexp.html) |
| 4.9 | [Keywords](keywords.html) |
| 4.10 | [Pairs and Lists](pairs.html) |
| 4.11 | [Mutable Pairs and Lists](mpairs.html) |
| 4.12 | [Vectors](vectors.html) |
| 4.13 | [Stencil Vectors](stencil_vectors.html) |
| 4.14 | [Boxes](boxes.html) |
| 4.15 | [Hash Tables](hashtables.html) |
| 4.16 | [Treelists](treelist.html) |
| 4.17 | [Sequences and Streams](sequences_streams.html) |
| 4.18 | [Dictionaries](dicts.html) |
| 4.19 | [Sets](sets.html) |
| 4.20 | [Procedures](procedures.html) |
| 4.21 | [Void](void.html) |
| 4.22 | [Undefined](undefined.html) |

|  |  |  |
| --- | --- | --- |
| ▼ | 4.3 | [Numbers](numbers.html) |

|  |  |
| --- | --- |
| 4.3.1 | Number Types |
| 4.3.2 | [Generic Numerics](generic-numbers.html) |
| 4.3.3 | [Flonums](flonums.html) |
| 4.3.4 | [Fixnums](fixnums.html) |
| 4.3.5 | [Extflonums](extflonums.html) |

On this page:

|  |
| --- |
| [number?](#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
| [complex?](#%28def._%28%28quote._~23~25kernel%29._complex~3f%29%29) |
| [real?](#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
| [rational?](#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29) |
| [integer?](#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) |
| [exact-integer?](#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
| [exact-nonnegative-integer?](#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
| [exact-positive-integer?](#%28def._%28%28quote._~23~25kernel%29._exact-positive-integer~3f%29%29) |
| [inexact-real?](#%28def._%28%28quote._~23~25kernel%29._inexact-real~3f%29%29) |
| [fixnum?](#%28def._%28%28quote._~23~25kernel%29._fixnum~3f%29%29) |
| [flonum?](#%28def._%28%28quote._~23~25kernel%29._flonum~3f%29%29) |
| [double-flonum?](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._double-flonum~3f%29%29) |
| [single-flonum?](#%28def._%28%28quote._~23~25kernel%29._single-flonum~3f%29%29) |
| [single-flonum-available?](#%28def._%28%28quote._~23~25kernel%29._single-flonum-available~3f%29%29) |
| [zero?](#%28def._%28%28quote._~23~25kernel%29._zero~3f%29%29) |
| [positive?](#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29) |
| [negative?](#%28def._%28%28quote._~23~25kernel%29._negative~3f%29%29) |
| [even?](#%28def._%28%28quote._~23~25kernel%29._even~3f%29%29) |
| [odd?](#%28def._%28%28quote._~23~25kernel%29._odd~3f%29%29) |
| [exact?](#%28def._%28%28quote._~23~25kernel%29._exact~3f%29%29) |
| [inexact?](#%28def._%28%28quote._~23~25kernel%29._inexact~3f%29%29) |
| [inexact->exact](#%28def._%28%28quote._~23~25kernel%29._inexact-~3eexact%29%29) |
| [exact->inexact](#%28def._%28%28quote._~23~25kernel%29._exact-~3einexact%29%29) |
| [real->single-flonum](#%28def._%28%28quote._~23~25kernel%29._real-~3esingle-flonum%29%29) |
| [real->double-flonum](#%28def._%28%28quote._~23~25kernel%29._real-~3edouble-flonum%29%29) |

Racket

[top](../index.html "up to the documentation top")  contents  [← prev](numbers.html "backward to \"4.3 Numbers\"")  [up](numbers.html "up to \"4.3 Numbers\"")  [next →](generic-numbers.html "forward to \"4.3.2 Generic Numerics\"")

#### 4.3.1 Number Types[🔗](#(part._number-types) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([number?](#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) v) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns #t if v
is a number, #f otherwise.

Examples:

> |  |
> | --- |
> | > ([number?](#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) 1) |
> | #t |
> | > ([number?](#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) 2+3i) |
> | #t |
> | > ([number?](#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) "hello") |
> | #f |
> | > ([number?](#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) +nan.0) |
> | #t |

> |  |
> | --- |
> | procedure  ([complex?](#%28def._%28%28quote._~23~25kernel%29._complex~3f%29%29) v) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns ([number?](#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) v),
because all numbers are [complex numbers](numbers.html#%28tech._complex._number%29).

> |  |
> | --- |
> | procedure  ([real?](#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) v) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns #t if v is
a [real number](numbers.html#%28tech._real._number%29), #f otherwise.

Examples:

> |  |
> | --- |
> | > ([real?](#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) 1) |
> | #t |
> | > ([real?](#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) +inf.0) |
> | #t |
> | > ([real?](#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) 2+3i) |
> | #f |
> | > ([real?](#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) 2.0+0.0i) |
> | #f |
> | > ([real?](#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) "hello") |
> | #f |

> |  |
> | --- |
> | procedure  ([rational?](#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29) v) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns #t if
v is a [rational number](numbers.html#%28tech._rational._number%29), #f otherwise.

Examples:

> |  |
> | --- |
> | > ([rational?](#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29) 1) |
> | #t |
> | > ([rational?](#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29) +inf.0) |
> | #f |
> | > ([rational?](#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29) "hello") |
> | #f |

> |  |
> | --- |
> | procedure  ([integer?](#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) v) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns #t if v
is a number that is an [integer](numbers.html#%28tech._integer%29), #f otherwise.

Examples:

> |  |
> | --- |
> | > ([integer?](#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) 1) |
> | #t |
> | > ([integer?](#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) 2.3) |
> | #f |
> | > ([integer?](#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) 4.0) |
> | #t |
> | > ([integer?](#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) +inf.0) |
> | #f |
> | > ([integer?](#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) 2+3i) |
> | #f |
> | > ([integer?](#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) "hello") |
> | #f |

> |  |
> | --- |
> | procedure  ([exact-integer?](#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) v) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns ([and](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29) ([integer?](#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) v) ([exact?](#%28def._%28%28quote._~23~25kernel%29._exact~3f%29%29) v)).

Examples:

> |  |
> | --- |
> | > ([exact-integer?](#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) 1) |
> | #t |
> | > ([exact-integer?](#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) 4.0) |
> | #f |

> |  |
> | --- |
> | procedure  ([exact-nonnegative-integer?](#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) v) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns ([and](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29) ([exact-integer?](#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) v) ([not](booleans.html#%28def._%28%28quote._~23~25kernel%29._not%29%29) ([negative?](#%28def._%28%28quote._~23~25kernel%29._negative~3f%29%29) v))).

Examples:

> |  |
> | --- |
> | > ([exact-nonnegative-integer?](#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) 0) |
> | #t |
> | > ([exact-nonnegative-integer?](#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) -1) |
> | #f |

> |  |
> | --- |
> | procedure  ([exact-positive-integer?](#%28def._%28%28quote._~23~25kernel%29._exact-positive-integer~3f%29%29) v) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns ([and](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29) ([exact-integer?](#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) v) ([positive?](#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29) v)).

Examples:

> |  |
> | --- |
> | > ([exact-positive-integer?](#%28def._%28%28quote._~23~25kernel%29._exact-positive-integer~3f%29%29) 1) |
> | #t |
> | > ([exact-positive-integer?](#%28def._%28%28quote._~23~25kernel%29._exact-positive-integer~3f%29%29) 0) |
> | #f |

> |  |
> | --- |
> | procedure  ([inexact-real?](#%28def._%28%28quote._~23~25kernel%29._inexact-real~3f%29%29) v) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns ([and](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29) ([real?](#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) v) ([inexact?](#%28def._%28%28quote._~23~25kernel%29._inexact~3f%29%29) v)).

> |  |
> | --- |
> | procedure  ([fixnum?](#%28def._%28%28quote._~23~25kernel%29._fixnum~3f%29%29) v) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Return #t if v is a [fixnum](numbers.html#%28tech._fixnum%29), #f
otherwise.

Note: the result of this function is platform-dependent, so using it in
syntax transformers can lead to platform-dependent bytecode files.
See also [fixnum-for-every-system?](fixnums.html#%28def._%28%28lib._racket%2Ffixnum..rkt%29._fixnum-for-every-system~3f%29%29).

> |  |
> | --- |
> | procedure  ([flonum?](#%28def._%28%28quote._~23~25kernel%29._flonum~3f%29%29) v) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Return #t if v is a [flonum](numbers.html#%28tech._flonum%29), #f
otherwise.

> |  |
> | --- |
> | procedure  ([double-flonum?](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._double-flonum~3f%29%29) v) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Identical to [flonum?](#%28def._%28%28quote._~23~25kernel%29._flonum~3f%29%29).

> |  |
> | --- |
> | procedure  ([single-flonum?](#%28def._%28%28quote._~23~25kernel%29._single-flonum~3f%29%29) v) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Return #t if
v is a [single-flonum](numbers.html#%28tech._single._flonum%29) (i.e., a single-precision
floating-point number), #f otherwise.

> |  |
> | --- |
> | procedure  ([single-flonum-available?](#%28def._%28%28quote._~23~25kernel%29._single-flonum-available~3f%29%29)) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |

Returns #t if [single-flonums](numbers.html#%28tech._single._flonum%29) are supported on
the current platform, #f otherwise.

Currently, [single-flonum-available?](#%28def._%28%28quote._~23~25kernel%29._single-flonum-available~3f%29%29) produces #t when
([system-type](runtime.html#%28def._%28%28quote._~23~25kernel%29._system-type%29%29) 'vm) produces 'racket, and
[single-flonum-available?](#%28def._%28%28quote._~23~25kernel%29._single-flonum-available~3f%29%29) produces #f otherwise.

If the result is #f, then [single-flonum?](#%28def._%28%28quote._~23~25kernel%29._single-flonum~3f%29%29) also
produces #f for all arguments.

Added in version 7.3.0.5 of package base.

> |  |
> | --- |
> | procedure  ([zero?](#%28def._%28%28quote._~23~25kernel%29._zero~3f%29%29) z) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | z : [number?](#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns ([=](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3d%29%29) 0 z).

Examples:

> |  |
> | --- |
> | > ([zero?](#%28def._%28%28quote._~23~25kernel%29._zero~3f%29%29) 0) |
> | #t |
> | > ([zero?](#%28def._%28%28quote._~23~25kernel%29._zero~3f%29%29) -0.0) |
> | #t |

> |  |
> | --- |
> | procedure  ([positive?](#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29) x) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | x : [real?](#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Returns ([>](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3e%29%29) x 0).

Examples:

> |  |
> | --- |
> | > ([positive?](#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29) 10) |
> | #t |
> | > ([positive?](#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29) -10) |
> | #f |
> | > ([positive?](#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29) 0.0) |
> | #f |

> |  |
> | --- |
> | procedure  ([negative?](#%28def._%28%28quote._~23~25kernel%29._negative~3f%29%29) x) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | x : [real?](#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Returns ([<](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3c%29%29) x 0).

Examples:

> |  |
> | --- |
> | > ([negative?](#%28def._%28%28quote._~23~25kernel%29._negative~3f%29%29) 10) |
> | #f |
> | > ([negative?](#%28def._%28%28quote._~23~25kernel%29._negative~3f%29%29) -10) |
> | #t |
> | > ([negative?](#%28def._%28%28quote._~23~25kernel%29._negative~3f%29%29) -0.0) |
> | #f |

> |  |
> | --- |
> | procedure  ([even?](#%28def._%28%28quote._~23~25kernel%29._even~3f%29%29) n) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | n : [integer?](#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) |

Returns ([zero?](#%28def._%28%28quote._~23~25kernel%29._zero~3f%29%29) ([modulo](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._modulo%29%29) n 2)).

Examples:

> |  |
> | --- |
> | > ([even?](#%28def._%28%28quote._~23~25kernel%29._even~3f%29%29) 10.0) |
> | #t |
> | > ([even?](#%28def._%28%28quote._~23~25kernel%29._even~3f%29%29) 11) |
> | #f |
> | > ([even?](#%28def._%28%28quote._~23~25kernel%29._even~3f%29%29) +inf.0) |
> | even?: contract violation |
> | expected: integer? |
> | given: +inf.0 |

> |  |
> | --- |
> | procedure  ([odd?](#%28def._%28%28quote._~23~25kernel%29._odd~3f%29%29) n) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | n : [integer?](#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) |

Returns ([not](booleans.html#%28def._%28%28quote._~23~25kernel%29._not%29%29) ([even?](#%28def._%28%28quote._~23~25kernel%29._even~3f%29%29) n)).

Examples:

> |  |
> | --- |
> | > ([odd?](#%28def._%28%28quote._~23~25kernel%29._odd~3f%29%29) 10.0) |
> | #f |
> | > ([odd?](#%28def._%28%28quote._~23~25kernel%29._odd~3f%29%29) 11) |
> | #t |
> | > ([odd?](#%28def._%28%28quote._~23~25kernel%29._odd~3f%29%29) +inf.0) |
> | odd?: contract violation |
> | expected: integer? |
> | given: +inf.0 |

> |  |
> | --- |
> | procedure  ([exact?](#%28def._%28%28quote._~23~25kernel%29._exact~3f%29%29) z) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | z : [number?](#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns #t if z
is an exact number, #f otherwise.

Examples:

> |  |
> | --- |
> | > ([exact?](#%28def._%28%28quote._~23~25kernel%29._exact~3f%29%29) 1) |
> | #t |
> | > ([exact?](#%28def._%28%28quote._~23~25kernel%29._exact~3f%29%29) 1.0) |
> | #f |

> |  |
> | --- |
> | procedure  ([inexact?](#%28def._%28%28quote._~23~25kernel%29._inexact~3f%29%29) z) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | z : [number?](#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns #t if z
is an inexact number, #f otherwise.

Examples:

> |  |
> | --- |
> | > ([inexact?](#%28def._%28%28quote._~23~25kernel%29._inexact~3f%29%29) 1) |
> | #f |
> | > ([inexact?](#%28def._%28%28quote._~23~25kernel%29._inexact~3f%29%29) 1.0) |
> | #t |

> |  |
> | --- |
> | procedure  ([inexact->exact](#%28def._%28%28quote._~23~25kernel%29._inexact-~3eexact%29%29) z) → [exact?](#%28def._%28%28quote._~23~25kernel%29._exact~3f%29%29) |
> | z : [number?](#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Coerces z to an
exact number. If z is already exact, it is returned. If z
is +inf.0, -inf.0, +nan.0,
+inf.f, -inf.f, or +nan.f, then the
[exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised.

Examples:

> |  |
> | --- |
> | > ([inexact->exact](#%28def._%28%28quote._~23~25kernel%29._inexact-~3eexact%29%29) 1) |
> | 1 |
> | > ([inexact->exact](#%28def._%28%28quote._~23~25kernel%29._inexact-~3eexact%29%29) 1.0) |
> | 1 |

> |  |
> | --- |
> | procedure  ([exact->inexact](#%28def._%28%28quote._~23~25kernel%29._exact-~3einexact%29%29) z) → [inexact?](#%28def._%28%28quote._~23~25kernel%29._inexact~3f%29%29) |
> | z : [number?](#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Coerces z to an
inexact number. If z is already inexact, it is returned.

Examples:

> |  |
> | --- |
> | > ([exact->inexact](#%28def._%28%28quote._~23~25kernel%29._exact-~3einexact%29%29) 1) |
> | 1.0 |
> | > ([exact->inexact](#%28def._%28%28quote._~23~25kernel%29._exact-~3einexact%29%29) 1.0) |
> | 1.0 |

> |  |
> | --- |
> | procedure  ([real->single-flonum](#%28def._%28%28quote._~23~25kernel%29._real-~3esingle-flonum%29%29) x) → [single-flonum?](#%28def._%28%28quote._~23~25kernel%29._single-flonum~3f%29%29) |
> | x : [real?](#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Coerces x
to a single-precision floating-point number. If x is already
a single-precision floating-point number, it is returned.

> |  |
> | --- |
> | procedure  ([real->double-flonum](#%28def._%28%28quote._~23~25kernel%29._real-~3edouble-flonum%29%29) x) → [flonum?](#%28def._%28%28quote._~23~25kernel%29._flonum~3f%29%29) |
> | x : [real?](#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Coerces x
to a double-precision floating-point number. If x is already
a double-precision floating-point number, it is returned.

[top](../index.html "up to the documentation top")  contents  [← prev](numbers.html "backward to \"4.3 Numbers\"")  [up](numbers.html "up to \"4.3 Numbers\"")  [next →](generic-numbers.html "forward to \"4.3.2 Generic Numerics\"")