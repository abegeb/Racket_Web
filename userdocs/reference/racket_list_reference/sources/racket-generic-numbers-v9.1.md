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
| 4.3.1 | [Number Types](number-types.html) |
| 4.3.2 | Generic Numerics |
| 4.3.3 | [Flonums](flonums.html) |
| 4.3.4 | [Fixnums](fixnums.html) |
| 4.3.5 | [Extflonums](extflonums.html) |

|  |  |  |
| --- | --- | --- |
| ► | 4.3.2 | Generic Numerics |

|  |  |
| --- | --- |
| 4.3.2.1 | [Arithmetic](#%28part._.Arithmetic%29) |
| 4.3.2.2 | [Number Comparison](#%28part._.Number_.Comparison%29) |
| 4.3.2.3 | [Powers and Roots](#%28part._.Powers_and_.Roots%29) |
| 4.3.2.4 | [Trigonometric Functions](#%28part._.Trigonometric_.Functions%29) |
| 4.3.2.5 | [Complex Numbers](#%28part._.Complex_.Numbers%29) |
| 4.3.2.6 | [Bitwise Operations](#%28part._.Bitwise_.Operations%29) |
| 4.3.2.7 | [Random Numbers](#%28part._.Random_.Numbers%29) |
| 4.3.2.8 | [Other Randomness Utilities](#%28part._.Other_.Randomness_.Utilities%29) |
| 4.3.2.9 | [Number–String Conversions](#%28part._.Number--.String_.Conversions%29) |
| 4.3.2.10 | [Extra Constants and Functions](#%28part._.Extra_.Constants_and_.Functions%29) |

On this page:

|  |
| --- |
| 4.3.2.1 [Arithmetic](#%28part._.Arithmetic%29) |
| [+](#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) |
| [-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) |
| [\*](#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) |
| [/](#%28def._%28%28quote._~23~25kernel%29._%2F%29%29) |
| [quotient](#%28def._%28%28quote._~23~25kernel%29._quotient%29%29) |
| [remainder](#%28def._%28%28quote._~23~25kernel%29._remainder%29%29) |
| [quotient/  remainder](#%28def._%28%28quote._~23~25kernel%29._quotient%2Fremainder%29%29) |
| [modulo](#%28def._%28%28quote._~23~25kernel%29._modulo%29%29) |
| [add1](#%28def._%28%28quote._~23~25kernel%29._add1%29%29) |
| [sub1](#%28def._%28%28quote._~23~25kernel%29._sub1%29%29) |
| [abs](#%28def._%28%28quote._~23~25kernel%29._abs%29%29) |
| [max](#%28def._%28%28quote._~23~25kernel%29._max%29%29) |
| [min](#%28def._%28%28quote._~23~25kernel%29._min%29%29) |
| [gcd](#%28def._%28%28quote._~23~25kernel%29._gcd%29%29) |
| [lcm](#%28def._%28%28quote._~23~25kernel%29._lcm%29%29) |
| [round](#%28def._%28%28quote._~23~25kernel%29._round%29%29) |
| [floor](#%28def._%28%28quote._~23~25kernel%29._floor%29%29) |
| [ceiling](#%28def._%28%28quote._~23~25kernel%29._ceiling%29%29) |
| [truncate](#%28def._%28%28quote._~23~25kernel%29._truncate%29%29) |
| [numerator](#%28def._%28%28quote._~23~25kernel%29._numerator%29%29) |
| [denominator](#%28def._%28%28quote._~23~25kernel%29._denominator%29%29) |
| [rationalize](#%28def._%28%28lib._racket%2Fprivate%2Fmisc..rkt%29._rationalize%29%29) |
| 4.3.2.2 [Number Comparison](#%28part._.Number_.Comparison%29) |
| [=](#%28def._%28%28quote._~23~25kernel%29._~3d%29%29) |
| [<](#%28def._%28%28quote._~23~25kernel%29._~3c%29%29) |
| [<=](#%28def._%28%28quote._~23~25kernel%29._~3c~3d%29%29) |
| [>](#%28def._%28%28quote._~23~25kernel%29._~3e%29%29) |
| [>=](#%28def._%28%28quote._~23~25kernel%29._~3e~3d%29%29) |
| 4.3.2.3 [Powers and Roots](#%28part._.Powers_and_.Roots%29) |
| [sqrt](#%28def._%28%28quote._~23~25kernel%29._sqrt%29%29) |
| [integer-sqrt](#%28def._%28%28quote._~23~25kernel%29._integer-sqrt%29%29) |
| [integer-sqrt/  remainder](#%28def._%28%28quote._~23~25kernel%29._integer-sqrt%2Fremainder%29%29) |
| [expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) |
| [exp](#%28def._%28%28quote._~23~25kernel%29._exp%29%29) |
| [log](#%28def._%28%28quote._~23~25kernel%29._log%29%29) |
| 4.3.2.4 [Trigonometric Functions](#%28part._.Trigonometric_.Functions%29) |
| [sin](#%28def._%28%28quote._~23~25kernel%29._sin%29%29) |
| [cos](#%28def._%28%28quote._~23~25kernel%29._cos%29%29) |
| [tan](#%28def._%28%28quote._~23~25kernel%29._tan%29%29) |
| [asin](#%28def._%28%28quote._~23~25kernel%29._asin%29%29) |
| [acos](#%28def._%28%28quote._~23~25kernel%29._acos%29%29) |
| [atan](#%28def._%28%28quote._~23~25kernel%29._atan%29%29) |
| 4.3.2.5 [Complex Numbers](#%28part._.Complex_.Numbers%29) |
| [make-rectangular](#%28def._%28%28quote._~23~25kernel%29._make-rectangular%29%29) |
| [make-polar](#%28def._%28%28quote._~23~25kernel%29._make-polar%29%29) |
| [real-part](#%28def._%28%28quote._~23~25kernel%29._real-part%29%29) |
| [imag-part](#%28def._%28%28quote._~23~25kernel%29._imag-part%29%29) |
| [magnitude](#%28def._%28%28quote._~23~25kernel%29._magnitude%29%29) |
| [angle](#%28def._%28%28quote._~23~25kernel%29._angle%29%29) |
| 4.3.2.6 [Bitwise Operations](#%28part._.Bitwise_.Operations%29) |
| [bitwise-ior](#%28def._%28%28quote._~23~25kernel%29._bitwise-ior%29%29) |
| [bitwise-and](#%28def._%28%28quote._~23~25kernel%29._bitwise-and%29%29) |
| [bitwise-xor](#%28def._%28%28quote._~23~25kernel%29._bitwise-xor%29%29) |
| [bitwise-not](#%28def._%28%28quote._~23~25kernel%29._bitwise-not%29%29) |
| [bitwise-bit-set?](#%28def._%28%28quote._~23~25kernel%29._bitwise-bit-set~3f%29%29) |
| [bitwise-first-bit-set](#%28def._%28%28quote._~23~25kernel%29._bitwise-first-bit-set%29%29) |
| [bitwise-bit-field](#%28def._%28%28quote._~23~25kernel%29._bitwise-bit-field%29%29) |
| [arithmetic-shift](#%28def._%28%28quote._~23~25kernel%29._arithmetic-shift%29%29) |
| [integer-length](#%28def._%28%28quote._~23~25kernel%29._integer-length%29%29) |
| 4.3.2.7 [Random Numbers](#%28part._.Random_.Numbers%29) |
| [random](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._random%29%29) |
| [random-seed](#%28def._%28%28quote._~23~25kernel%29._random-seed%29%29) |
| [make-pseudo-random-generator](#%28def._%28%28quote._~23~25kernel%29._make-pseudo-random-generator%29%29) |
| [pseudo-random-generator?](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator~3f%29%29) |
| [current-pseudo-random-generator](#%28def._%28%28quote._~23~25kernel%29._current-pseudo-random-generator%29%29) |
| [pseudo-random-generator->vector](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator-~3evector%29%29) |
| [vector->pseudo-random-generator](#%28def._%28%28quote._~23~25kernel%29._vector-~3epseudo-random-generator%29%29) |
| [vector->pseudo-random-generator!](#%28def._%28%28quote._~23~25kernel%29._vector-~3epseudo-random-generator%21%29%29) |
| [pseudo-random-generator-vector?](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator-vector~3f%29%29) |
| 4.3.2.8 [Other Randomness Utilities](#%28part._.Other_.Randomness_.Utilities%29) |
| [crypto-random-bytes](#%28def._%28%28lib._racket%2Frandom..rkt%29._crypto-random-bytes%29%29) |
| [random-ref](#%28def._%28%28lib._racket%2Frandom..rkt%29._random-ref%29%29) |
| [random-sample](#%28def._%28%28lib._racket%2Frandom..rkt%29._random-sample%29%29) |
| 4.3.2.9 [Number–String Conversions](#%28part._.Number--.String_.Conversions%29) |
| [number->string](#%28def._%28%28quote._~23~25kernel%29._number-~3estring%29%29) |
| [string->number](#%28def._%28%28quote._~23~25kernel%29._string-~3enumber%29%29) |
| [real->decimal-string](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._real-~3edecimal-string%29%29) |
| [integer-bytes->integer](#%28def._%28%28quote._~23~25kernel%29._integer-bytes-~3einteger%29%29) |
| [integer->integer-bytes](#%28def._%28%28quote._~23~25kernel%29._integer-~3einteger-bytes%29%29) |
| [floating-point-bytes->real](#%28def._%28%28quote._~23~25kernel%29._floating-point-bytes-~3ereal%29%29) |
| [real->floating-point-bytes](#%28def._%28%28quote._~23~25kernel%29._real-~3efloating-point-bytes%29%29) |
| [system-big-endian?](#%28def._%28%28quote._~23~25kernel%29._system-big-endian~3f%29%29) |
| 4.3.2.10 [Extra Constants and Functions](#%28part._.Extra_.Constants_and_.Functions%29) |
| [pi](#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29) |
| [pi.f](#%28def._%28%28lib._racket%2Fmath..rkt%29._pi..f%29%29) |
| [degrees->radians](#%28def._%28%28lib._racket%2Fmath..rkt%29._degrees-~3eradians%29%29) |
| [radians->degrees](#%28def._%28%28lib._racket%2Fmath..rkt%29._radians-~3edegrees%29%29) |
| [sqr](#%28def._%28%28lib._racket%2Fmath..rkt%29._sqr%29%29) |
| [sgn](#%28def._%28%28lib._racket%2Fmath..rkt%29._sgn%29%29) |
| [conjugate](#%28def._%28%28lib._racket%2Fmath..rkt%29._conjugate%29%29) |
| [sinh](#%28def._%28%28lib._racket%2Fmath..rkt%29._sinh%29%29) |
| [cosh](#%28def._%28%28lib._racket%2Fmath..rkt%29._cosh%29%29) |
| [tanh](#%28def._%28%28lib._racket%2Fmath..rkt%29._tanh%29%29) |
| [exact-round](#%28def._%28%28lib._racket%2Fmath..rkt%29._exact-round%29%29) |
| [exact-floor](#%28def._%28%28lib._racket%2Fmath..rkt%29._exact-floor%29%29) |
| [exact-ceiling](#%28def._%28%28lib._racket%2Fmath..rkt%29._exact-ceiling%29%29) |
| [exact-truncate](#%28def._%28%28lib._racket%2Fmath..rkt%29._exact-truncate%29%29) |
| [order-of-magnitude](#%28def._%28%28lib._racket%2Fmath..rkt%29._order-of-magnitude%29%29) |
| [nan?](#%28def._%28%28lib._racket%2Fmath..rkt%29._nan~3f%29%29) |
| [infinite?](#%28def._%28%28lib._racket%2Fmath..rkt%29._infinite~3f%29%29) |
| [positive-integer?](#%28def._%28%28lib._racket%2Fmath..rkt%29._positive-integer~3f%29%29) |
| [negative-integer?](#%28def._%28%28lib._racket%2Fmath..rkt%29._negative-integer~3f%29%29) |
| [nonpositive-integer?](#%28def._%28%28lib._racket%2Fmath..rkt%29._nonpositive-integer~3f%29%29) |
| [nonnegative-integer?](#%28def._%28%28lib._racket%2Fmath..rkt%29._nonnegative-integer~3f%29%29) |
| [natural?](#%28def._%28%28lib._racket%2Fmath..rkt%29._natural~3f%29%29) |

Racket

[top](../index.html "up to the documentation top")  contents  [← prev](number-types.html "backward to \"4.3.1 Number Types\"")  [up](numbers.html "up to \"4.3 Numbers\"")  [next →](flonums.html "forward to \"4.3.3 Flonums\"")

#### 4.3.2 Generic Numerics[🔗](#(part._generic-numbers) "Link to here")ℹ

Most Racket numeric operations work on any kind of number.

##### 4.3.2.1 Arithmetic[🔗](#(part._.Arithmetic) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([+](#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) z ...) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns the sum of the zs, adding pairwise from left to
right. If no arguments are provided, the result is 0.

Examples:

> |  |
> | --- |
> | > ([+](#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) 1 2) |
> | 3 |
> | > ([+](#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) 1.0 2+3i 5) |
> | 8.0+3.0i |
> | > ([+](#%28def._%28%28quote._~23~25kernel%29._%2B%29%29)) |
> | 0 |

> |  |
> | --- |
> | procedure  ([-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) z) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | ([-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) z w ...+) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | w : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

When no ws are supplied, returns ([-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) 0 z).
Otherwise, returns the subtraction of the ws from z
working pairwise from left to right.

Examples:

> |  |
> | --- |
> | > ([-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) 5 3.0) |
> | 2.0 |
> | > ([-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) 1) |
> | -1 |
> | > ([-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) 2+7i 1 3) |
> | -2+7i |

> |  |
> | --- |
> | procedure  ([\*](#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) z ...) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns the product of the zs, multiplying pairwise from left
to right. If no arguments are provided, the result is
1. Multiplying any number by exact 0 produces exact
0.

Examples:

> |  |
> | --- |
> | > ([\*](#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) 2 3) |
> | 6 |
> | > ([\*](#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) 8.0 9) |
> | 72.0 |
> | > ([\*](#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) 1+2i 3+4i) |
> | -5+10i |

> |  |
> | --- |
> | procedure  ([/](#%28def._%28%28quote._~23~25kernel%29._%2F%29%29) z) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | ([/](#%28def._%28%28quote._~23~25kernel%29._%2F%29%29) z w ...+) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | w : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

When no ws are supplied, returns ([/](#%28def._%28%28quote._~23~25kernel%29._%2F%29%29) 1 z).
Otherwise, returns the division of z by the ws working
pairwise from left to right.

If z is exact 0 and no w is exact
0, then the result is exact 0. If any w is
exact 0, the [exn:fail:contract:divide-by-zero](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract~3adivide-by-zero%29%29) exception is raised.

Examples:

> |  |
> | --- |
> | > ([/](#%28def._%28%28quote._~23~25kernel%29._%2F%29%29) 3 4) |
> | 3/4 |
> | > ([/](#%28def._%28%28quote._~23~25kernel%29._%2F%29%29) 81 3 3) |
> | 9 |
> | > ([/](#%28def._%28%28quote._~23~25kernel%29._%2F%29%29) 10.0) |
> | 0.1 |
> | > ([/](#%28def._%28%28quote._~23~25kernel%29._%2F%29%29) 1+2i 3+4i) |
> | 11/25+2/25i |

> |  |
> | --- |
> | procedure  ([quotient](#%28def._%28%28quote._~23~25kernel%29._quotient%29%29) n m) → [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) |
> | n : [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) |
> | m : [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) |

Returns ([truncate](#%28def._%28%28quote._~23~25kernel%29._truncate%29%29) ([/](#%28def._%28%28quote._~23~25kernel%29._%2F%29%29) n m)).

Examples:

> |  |
> | --- |
> | > ([quotient](#%28def._%28%28quote._~23~25kernel%29._quotient%29%29) 10 3) |
> | 3 |
> | > ([quotient](#%28def._%28%28quote._~23~25kernel%29._quotient%29%29) -10.0 3) |
> | -3.0 |
> | > ([quotient](#%28def._%28%28quote._~23~25kernel%29._quotient%29%29) +inf.0 3) |
> | quotient: contract violation |
> | expected: integer? |
> | given: +inf.0 |

> |  |
> | --- |
> | procedure  ([remainder](#%28def._%28%28quote._~23~25kernel%29._remainder%29%29) n m) → [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) |
> | n : [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) |
> | m : [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) |

Returns q with the same sign as n such that

* ([abs](#%28def._%28%28quote._~23~25kernel%29._abs%29%29) q) is between 0 (inclusive) and ([abs](#%28def._%28%28quote._~23~25kernel%29._abs%29%29) m) (exclusive), and
* ([+](#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) q ([\*](#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) m ([quotient](#%28def._%28%28quote._~23~25kernel%29._quotient%29%29) n m))) equals n.

If m is exact 0, the
[exn:fail:contract:divide-by-zero](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract~3adivide-by-zero%29%29) exception is raised.

Examples:

> |  |
> | --- |
> | > ([remainder](#%28def._%28%28quote._~23~25kernel%29._remainder%29%29) 10 3) |
> | 1 |
> | > ([remainder](#%28def._%28%28quote._~23~25kernel%29._remainder%29%29) -10.0 3) |
> | -1.0 |
> | > ([remainder](#%28def._%28%28quote._~23~25kernel%29._remainder%29%29) 10.0 -3) |
> | 1.0 |
> | > ([remainder](#%28def._%28%28quote._~23~25kernel%29._remainder%29%29) -10 -3) |
> | -1 |
> | > ([remainder](#%28def._%28%28quote._~23~25kernel%29._remainder%29%29) +inf.0 3) |
> | remainder: contract violation |
> | expected: integer? |
> | given: +inf.0 |

> |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | ([quotient/remainder](#%28def._%28%28quote._~23~25kernel%29._quotient%2Fremainder%29%29) n m) |  | → |  | |  |  |  | | --- | --- | --- | | [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) |  | [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) | | |
> | n : [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) |
> | m : [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) |

Returns ([values](values.html#%28def._%28%28quote._~23~25kernel%29._values%29%29) ([quotient](#%28def._%28%28quote._~23~25kernel%29._quotient%29%29) n m) ([remainder](#%28def._%28%28quote._~23~25kernel%29._remainder%29%29) n m)), but the
combination may be computed more efficiently than separate calls to
[quotient](#%28def._%28%28quote._~23~25kernel%29._quotient%29%29) and [remainder](#%28def._%28%28quote._~23~25kernel%29._remainder%29%29).

Example:

> |  |
> | --- |
> | > ([quotient/remainder](#%28def._%28%28quote._~23~25kernel%29._quotient%2Fremainder%29%29) 10 3) |
> | |  | | --- | | 3 | | 1 | |

> |  |
> | --- |
> | procedure  ([modulo](#%28def._%28%28quote._~23~25kernel%29._modulo%29%29) n m) → [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) |
> | n : [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) |
> | m : [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) |

Returns q with the same sign as m where

* ([abs](#%28def._%28%28quote._~23~25kernel%29._abs%29%29) q) is between 0 (inclusive) and ([abs](#%28def._%28%28quote._~23~25kernel%29._abs%29%29) m) (exclusive), and
* the difference between q and ([-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) n ([\*](#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) m ([quotient](#%28def._%28%28quote._~23~25kernel%29._quotient%29%29) n m))) is a multiple of m.

If m is exact 0, the
[exn:fail:contract:divide-by-zero](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract~3adivide-by-zero%29%29) exception is raised.

Examples:

> |  |
> | --- |
> | > ([modulo](#%28def._%28%28quote._~23~25kernel%29._modulo%29%29) 10 3) |
> | 1 |
> | > ([modulo](#%28def._%28%28quote._~23~25kernel%29._modulo%29%29) -10.0 3) |
> | 2.0 |
> | > ([modulo](#%28def._%28%28quote._~23~25kernel%29._modulo%29%29) 10.0 -3) |
> | -2.0 |
> | > ([modulo](#%28def._%28%28quote._~23~25kernel%29._modulo%29%29) -10 -3) |
> | -1 |
> | > ([modulo](#%28def._%28%28quote._~23~25kernel%29._modulo%29%29) +inf.0 3) |
> | modulo: contract violation |
> | expected: integer? |
> | given: +inf.0 |

> |  |
> | --- |
> | procedure  ([add1](#%28def._%28%28quote._~23~25kernel%29._add1%29%29) z) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns ([+](#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) z 1).

> |  |
> | --- |
> | procedure  ([sub1](#%28def._%28%28quote._~23~25kernel%29._sub1%29%29) z) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns ([-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) z 1).

> |  |
> | --- |
> | procedure  ([abs](#%28def._%28%28quote._~23~25kernel%29._abs%29%29) x) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Returns the absolute value of
x.

Examples:

> |  |
> | --- |
> | > ([abs](#%28def._%28%28quote._~23~25kernel%29._abs%29%29) 1.0) |
> | 1.0 |
> | > ([abs](#%28def._%28%28quote._~23~25kernel%29._abs%29%29) -1) |
> | 1 |

> |  |
> | --- |
> | procedure  ([max](#%28def._%28%28quote._~23~25kernel%29._max%29%29) x ...+) → [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Returns the largest of the xs, or +nan.0 if any
x is +nan.0. If any x is inexact, the
result is coerced to inexact. See also [argmax](pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._argmax%29%29).

Examples:

> |  |
> | --- |
> | > ([max](#%28def._%28%28quote._~23~25kernel%29._max%29%29) 1 3 2) |
> | 3 |
> | > ([max](#%28def._%28%28quote._~23~25kernel%29._max%29%29) 1 3 2.0) |
> | 3.0 |

> |  |
> | --- |
> | procedure  ([min](#%28def._%28%28quote._~23~25kernel%29._min%29%29) x ...+) → [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Returns the smallest of the xs, or +nan.0 if any
x is +nan.0. If any x is inexact, the
result is coerced to inexact. See also [argmin](pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._argmin%29%29).

Examples:

> |  |
> | --- |
> | > ([min](#%28def._%28%28quote._~23~25kernel%29._min%29%29) 1 3 2) |
> | 1 |
> | > ([min](#%28def._%28%28quote._~23~25kernel%29._min%29%29) 1 3 2.0) |
> | 1.0 |

> |  |
> | --- |
> | procedure  ([gcd](#%28def._%28%28quote._~23~25kernel%29._gcd%29%29) n ...) → [rational?](number-types.html#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29) |
> | n : [rational?](number-types.html#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29) |

Returns the greatest common divisor (a non-negative
number) of the ns; for non-integer ns, the result
is the [gcd](#%28def._%28%28quote._~23~25kernel%29._gcd%29%29) of the numerators divided
by the [lcm](#%28def._%28%28quote._~23~25kernel%29._lcm%29%29) of the denominators.
If no arguments are provided, the result
is 0. If all arguments are zero, the result is zero.

Examples:

> |  |
> | --- |
> | > ([gcd](#%28def._%28%28quote._~23~25kernel%29._gcd%29%29) 10) |
> | 10 |
> | > ([gcd](#%28def._%28%28quote._~23~25kernel%29._gcd%29%29) 12 81.0) |
> | 3.0 |
> | > ([gcd](#%28def._%28%28quote._~23~25kernel%29._gcd%29%29) 1/2 1/3) |
> | 1/6 |

> |  |
> | --- |
> | procedure  ([lcm](#%28def._%28%28quote._~23~25kernel%29._lcm%29%29) n ...) → ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [rational?](number-types.html#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29) +inf.0) |
> | n : [rational?](number-types.html#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29) |

Returns the least common multiple (a non-negative number)
of the ns. For two non-integer ns, the result is
the absolute value of the product divided by the
[gcd](#%28def._%28%28quote._~23~25kernel%29._gcd%29%29). If no arguments are provided, the result is
1. If any argument is zero, the result is zero; furthermore,
if any argument is exact 0, the result is exact 0.

Examples:

> |  |
> | --- |
> | > ([lcm](#%28def._%28%28quote._~23~25kernel%29._lcm%29%29) 10) |
> | 10 |
> | > ([lcm](#%28def._%28%28quote._~23~25kernel%29._lcm%29%29) 3 4.0) |
> | 12.0 |
> | > ([lcm](#%28def._%28%28quote._~23~25kernel%29._lcm%29%29) 1/2 2/3) |
> | 2 |

> |  |
> | --- |
> | procedure  ([round](#%28def._%28%28quote._~23~25kernel%29._round%29%29) x) → ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) +inf.0 -inf.0 +nan.0) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Returns the integer closest to x, resolving ties in favor of
an even number, but +inf.0, -inf.0, and +nan.0
round to themselves.

Examples:

> |  |
> | --- |
> | > ([round](#%28def._%28%28quote._~23~25kernel%29._round%29%29) 17/4) |
> | 4 |
> | > ([round](#%28def._%28%28quote._~23~25kernel%29._round%29%29) -17/4) |
> | -4 |
> | > ([round](#%28def._%28%28quote._~23~25kernel%29._round%29%29) 2.5) |
> | 2.0 |
> | > ([round](#%28def._%28%28quote._~23~25kernel%29._round%29%29) -2.5) |
> | -2.0 |
> | > ([round](#%28def._%28%28quote._~23~25kernel%29._round%29%29) +inf.0) |
> | +inf.0 |

> |  |
> | --- |
> | procedure  ([floor](#%28def._%28%28quote._~23~25kernel%29._floor%29%29) x) → ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) +inf.0 -inf.0 +nan.0) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Returns the largest integer that is no more than x, but
+inf.0, -inf.0, and +nan.0 floor to
themselves.

Examples:

> |  |
> | --- |
> | > ([floor](#%28def._%28%28quote._~23~25kernel%29._floor%29%29) 17/4) |
> | 4 |
> | > ([floor](#%28def._%28%28quote._~23~25kernel%29._floor%29%29) -17/4) |
> | -5 |
> | > ([floor](#%28def._%28%28quote._~23~25kernel%29._floor%29%29) 2.5) |
> | 2.0 |
> | > ([floor](#%28def._%28%28quote._~23~25kernel%29._floor%29%29) -2.5) |
> | -3.0 |
> | > ([floor](#%28def._%28%28quote._~23~25kernel%29._floor%29%29) +inf.0) |
> | +inf.0 |

> |  |
> | --- |
> | procedure  ([ceiling](#%28def._%28%28quote._~23~25kernel%29._ceiling%29%29) x) → ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) +inf.0 -inf.0 +nan.0) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Returns the smallest integer that is at least as large as x,
but +inf.0, -inf.0, and +nan.0 ceiling to
themselves.

Examples:

> |  |
> | --- |
> | > ([ceiling](#%28def._%28%28quote._~23~25kernel%29._ceiling%29%29) 17/4) |
> | 5 |
> | > ([ceiling](#%28def._%28%28quote._~23~25kernel%29._ceiling%29%29) -17/4) |
> | -4 |
> | > ([ceiling](#%28def._%28%28quote._~23~25kernel%29._ceiling%29%29) 2.5) |
> | 3.0 |
> | > ([ceiling](#%28def._%28%28quote._~23~25kernel%29._ceiling%29%29) -2.5) |
> | -2.0 |
> | > ([ceiling](#%28def._%28%28quote._~23~25kernel%29._ceiling%29%29) +inf.0) |
> | +inf.0 |

> |  |
> | --- |
> | procedure  ([truncate](#%28def._%28%28quote._~23~25kernel%29._truncate%29%29) x) → ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) +inf.0 -inf.0 +nan.0) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Returns the integer farthest from 0 that is not farther from
0 than x, but +inf.0, -inf.0, and
+nan.0 truncate to themselves.

Examples:

> |  |
> | --- |
> | > ([truncate](#%28def._%28%28quote._~23~25kernel%29._truncate%29%29) 17/4) |
> | 4 |
> | > ([truncate](#%28def._%28%28quote._~23~25kernel%29._truncate%29%29) -17/4) |
> | -4 |
> | > ([truncate](#%28def._%28%28quote._~23~25kernel%29._truncate%29%29) 2.5) |
> | 2.0 |
> | > ([truncate](#%28def._%28%28quote._~23~25kernel%29._truncate%29%29) -2.5) |
> | -2.0 |
> | > ([truncate](#%28def._%28%28quote._~23~25kernel%29._truncate%29%29) +inf.0) |
> | +inf.0 |

> |  |
> | --- |
> | procedure  ([numerator](#%28def._%28%28quote._~23~25kernel%29._numerator%29%29) q) → [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) |
> | q : [rational?](number-types.html#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29) |

Coerces q to an exact number, finds the numerator of the
number expressed in its simplest fractional form, and returns this
number coerced to the exactness of q.

Examples:

> |  |
> | --- |
> | > ([numerator](#%28def._%28%28quote._~23~25kernel%29._numerator%29%29) 5) |
> | 5 |
> | > ([numerator](#%28def._%28%28quote._~23~25kernel%29._numerator%29%29) 17/4) |
> | 17 |
> | > ([numerator](#%28def._%28%28quote._~23~25kernel%29._numerator%29%29) 2.3) |
> | 2589569785738035.0 |

> |  |
> | --- |
> | procedure  ([denominator](#%28def._%28%28quote._~23~25kernel%29._denominator%29%29) q) → ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) [positive?](number-types.html#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29)) |
> | q : [rational?](number-types.html#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29) |

Coerces q to an exact number, finds the denominator of the
number expressed in its simplest fractional form, and returns this
number coerced to the exactness of q.

Examples:

> |  |
> | --- |
> | > ([denominator](#%28def._%28%28quote._~23~25kernel%29._denominator%29%29) 5) |
> | 1 |
> | > ([denominator](#%28def._%28%28quote._~23~25kernel%29._denominator%29%29) 17/4) |
> | 4 |
> | > ([denominator](#%28def._%28%28quote._~23~25kernel%29._denominator%29%29) 2.3) |
> | 1125899906842624.0 |

> |  |
> | --- |
> | procedure  ([rationalize](#%28def._%28%28lib._racket%2Fprivate%2Fmisc..rkt%29._rationalize%29%29) x tolerance) → [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | tolerance : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Among the real numbers within ([abs](#%28def._%28%28quote._~23~25kernel%29._abs%29%29) tolerance) of x,
returns the one corresponding to an exact number whose
[denominator](#%28def._%28%28quote._~23~25kernel%29._denominator%29%29) is the smallest. If multiple integers are within
tolerance of x, the one closest to 0 is
used.

Examples:

> |  |
> | --- |
> | > ([rationalize](#%28def._%28%28lib._racket%2Fprivate%2Fmisc..rkt%29._rationalize%29%29) 1/4 1/10) |
> | 1/3 |
> | > ([rationalize](#%28def._%28%28lib._racket%2Fprivate%2Fmisc..rkt%29._rationalize%29%29) -1/4 1/10) |
> | -1/3 |
> | > ([rationalize](#%28def._%28%28lib._racket%2Fprivate%2Fmisc..rkt%29._rationalize%29%29) 1/4 1/4) |
> | 0 |
> | > ([rationalize](#%28def._%28%28lib._racket%2Fprivate%2Fmisc..rkt%29._rationalize%29%29) 11/40 1/4) |
> | 1/2 |

##### 4.3.2.2 Number Comparison[🔗](#(part._.Number_.Comparison) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([=](#%28def._%28%28quote._~23~25kernel%29._~3d%29%29) z w ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | w : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns
#t if all of the arguments are numerically equal,
#f otherwise. An inexact number is numerically equal to an
exact number when the exact coercion of the inexact number is the
exact number. Also, 0.0 and -0.0 are numerically
equal, but +nan.0 is not numerically equal to itself.

Examples:

> |  |
> | --- |
> | > ([=](#%28def._%28%28quote._~23~25kernel%29._~3d%29%29) 1 1.0) |
> | #t |
> | > ([=](#%28def._%28%28quote._~23~25kernel%29._~3d%29%29) 1 2) |
> | #f |
> | > ([=](#%28def._%28%28quote._~23~25kernel%29._~3d%29%29) 2+3i 2+3i 2+3i) |
> | #t |
> | > ([=](#%28def._%28%28quote._~23~25kernel%29._~3d%29%29) 1) |
> | #t |

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([<](#%28def._%28%28quote._~23~25kernel%29._~3c%29%29) x y ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | y : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Returns #t if
the arguments in the given order are strictly increasing,
#f otherwise.

Examples:

> |  |
> | --- |
> | > ([<](#%28def._%28%28quote._~23~25kernel%29._~3c%29%29) 1 1) |
> | #f |
> | > ([<](#%28def._%28%28quote._~23~25kernel%29._~3c%29%29) 1 2 3) |
> | #t |
> | > ([<](#%28def._%28%28quote._~23~25kernel%29._~3c%29%29) 1) |
> | #t |
> | > ([<](#%28def._%28%28quote._~23~25kernel%29._~3c%29%29) 1 +inf.0) |
> | #t |
> | > ([<](#%28def._%28%28quote._~23~25kernel%29._~3c%29%29) 1 +nan.0) |
> | #f |

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([<=](#%28def._%28%28quote._~23~25kernel%29._~3c~3d%29%29) x y ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | y : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Returns #t
if the arguments in the given order are non-decreasing,
#f otherwise.

Examples:

> |  |
> | --- |
> | > ([<=](#%28def._%28%28quote._~23~25kernel%29._~3c~3d%29%29) 1 1) |
> | #t |
> | > ([<=](#%28def._%28%28quote._~23~25kernel%29._~3c~3d%29%29) 1 2 1) |
> | #f |

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([>](#%28def._%28%28quote._~23~25kernel%29._~3e%29%29) x y ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | y : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Returns #t if
the arguments in the given order are strictly decreasing,
#f otherwise.

Examples:

> |  |
> | --- |
> | > ([>](#%28def._%28%28quote._~23~25kernel%29._~3e%29%29) 1 1) |
> | #f |
> | > ([>](#%28def._%28%28quote._~23~25kernel%29._~3e%29%29) 3 2 1) |
> | #t |
> | > ([>](#%28def._%28%28quote._~23~25kernel%29._~3e%29%29) +inf.0 1) |
> | #t |
> | > ([>](#%28def._%28%28quote._~23~25kernel%29._~3e%29%29) +nan.0 1) |
> | #f |

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([>=](#%28def._%28%28quote._~23~25kernel%29._~3e~3d%29%29) x y ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | y : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Returns #t
if the arguments in the given order are non-increasing,
#f otherwise.

Examples:

> |  |
> | --- |
> | > ([>=](#%28def._%28%28quote._~23~25kernel%29._~3e~3d%29%29) 1 1) |
> | #t |
> | > ([>=](#%28def._%28%28quote._~23~25kernel%29._~3e~3d%29%29) 1 2 1) |
> | #f |

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

##### 4.3.2.3 Powers and Roots[🔗](#(part._.Powers_and_.Roots) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([sqrt](#%28def._%28%28quote._~23~25kernel%29._sqrt%29%29) z) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns the principal square root of z. The
result is exact if z is exact and z’s square root
is rational. See also [integer-sqrt](#%28def._%28%28quote._~23~25kernel%29._integer-sqrt%29%29).

Examples:

> |  |
> | --- |
> | > ([sqrt](#%28def._%28%28quote._~23~25kernel%29._sqrt%29%29) 4/9) |
> | 2/3 |
> | > ([sqrt](#%28def._%28%28quote._~23~25kernel%29._sqrt%29%29) 2) |
> | 1.4142135623730951 |
> | > ([sqrt](#%28def._%28%28quote._~23~25kernel%29._sqrt%29%29) -1) |
> | 0+1i |

> |  |
> | --- |
> | procedure  ([integer-sqrt](#%28def._%28%28quote._~23~25kernel%29._integer-sqrt%29%29) n) → [complex?](number-types.html#%28def._%28%28quote._~23~25kernel%29._complex~3f%29%29) |
> | n : [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) |

Returns ([floor](#%28def._%28%28quote._~23~25kernel%29._floor%29%29) ([sqrt](#%28def._%28%28quote._~23~25kernel%29._sqrt%29%29) n)) for positive n. The
result is exact if n is exact. For
negative n, the result is ([\*](#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) ([integer-sqrt](#%28def._%28%28quote._~23~25kernel%29._integer-sqrt%29%29) ([-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) n)) 0+1i).

Examples:

> |  |
> | --- |
> | > ([integer-sqrt](#%28def._%28%28quote._~23~25kernel%29._integer-sqrt%29%29) 4.0) |
> | 2.0 |
> | > ([integer-sqrt](#%28def._%28%28quote._~23~25kernel%29._integer-sqrt%29%29) 5) |
> | 2 |
> | > ([integer-sqrt](#%28def._%28%28quote._~23~25kernel%29._integer-sqrt%29%29) -4.0) |
> | 0.0+2.0i |
> | > ([integer-sqrt](#%28def._%28%28quote._~23~25kernel%29._integer-sqrt%29%29) -4) |
> | 0+2i |

> |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | ([integer-sqrt/remainder](#%28def._%28%28quote._~23~25kernel%29._integer-sqrt%2Fremainder%29%29) n) |  | → |  | |  |  |  | | --- | --- | --- | | [complex?](number-types.html#%28def._%28%28quote._~23~25kernel%29._complex~3f%29%29) |  | [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) | | |
> | n : [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) |

Returns ([integer-sqrt](#%28def._%28%28quote._~23~25kernel%29._integer-sqrt%29%29) n) and ([-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) n ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) ([integer-sqrt](#%28def._%28%28quote._~23~25kernel%29._integer-sqrt%29%29) n) 2)).

Examples:

> |  |
> | --- |
> | > ([integer-sqrt/remainder](#%28def._%28%28quote._~23~25kernel%29._integer-sqrt%2Fremainder%29%29) 4.0) |
> | |  | | --- | | 2.0 | | 0.0 | |
> | > ([integer-sqrt/remainder](#%28def._%28%28quote._~23~25kernel%29._integer-sqrt%2Fremainder%29%29) 5) |
> | |  | | --- | | 2 | | 1 | |

> |  |
> | --- |
> | procedure  ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) z w) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | w : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns z raised to the power of w.

If w is
exact 0, the result is exact 1.
If w is 0.0 or -0.0 and z is a [real number](numbers.html#%28tech._real._number%29)
other than exact 1 or 0, the
result is 1.0 (even if z is +nan.0).

If z is exact 1, the result is exact 1.
If z is 1.0 and w is a [real number](numbers.html#%28tech._real._number%29), the
result is 1.0 (even if w is +nan.0).

If z is exact 0, the result is as follows:

* w is exact 0 — result is 1
* w is 0.0 or -0.0 — result is 1.0
* real part of w is negative — the [exn:fail:contract:divide-by-zero](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract~3adivide-by-zero%29%29) exception is raised
* w is nonreal with a nonpositive real part — the [exn:fail:contract:divide-by-zero](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract~3adivide-by-zero%29%29) exception is raised
* w is +nan.0 — result is +nan.0
* otherwise — result is 0

If w is exact 1/2, the result is the same as ([sqrt](#%28def._%28%28quote._~23~25kernel%29._sqrt%29%29) z),
which can be exact. Other fractional powers are not treated specially in this manner:

Examples:

> |  |
> | --- |
> | > ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) 9 1/2) |
> | 3 |
> | > ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) 9 0.5) |
> | 3.0 |
> | > ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) 16 1/4) |
> | 2.0 |
> | > ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) 16 0.25) |
> | 2.0 |

Further special cases when w is a [real number](numbers.html#%28tech._real._number%29):
These special cases correspond to pow in C99 [[C99](doc-bibliography.html#%28cite._.C99%29)],
except when z is negative and w is a not an
integer.

* ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) 0.0 w):

  + w is negative — result is +inf.0
  + w is positive — result is 0.0
* ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) -0.0 w):

  + w is negative:

    - w is an odd integer — result is -inf.0
    - w otherwise rational — result is +inf.0
  + w is positive:

    - w is an odd integer — result is -0.0
    - w otherwise rational — result is 0.0
* ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) z -inf.0) for positive z:

  + z is less than 1.0 — result is +inf.0
  + z is greater than 1.0 — result is 0.0
* ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) z +inf.0) for positive z:

  + z is less than 1.0 — result is 0.0
  + z is greater than 1.0 — result is +inf.0
* ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) -inf.0 w) for integer w:

  + w is negative:

    - w is odd — result is -0.0
    - w is even — result is 0.0
  + w is positive:

    - w is odd — result is -inf.0
    - w is even — result is +inf.0
* ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) +inf.0 w):

  + w is negative — result is 0.0
  + w is positive — result is +inf.0

Examples:

> |  |
> | --- |
> | > ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) 2 3) |
> | 8 |
> | > ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) 4 0.5) |
> | 2.0 |
> | > ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) +inf.0 0) |
> | 1 |

> |  |
> | --- |
> | procedure  ([exp](#%28def._%28%28quote._~23~25kernel%29._exp%29%29) z) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns Euler’s number raised to the power of z. The result
is normally inexact, but it is exact 1 when z is an
exact 0. See also [expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29).

Examples:

> |  |
> | --- |
> | > ([exp](#%28def._%28%28quote._~23~25kernel%29._exp%29%29) 1) |
> | 2.718281828459045 |
> | > ([exp](#%28def._%28%28quote._~23~25kernel%29._exp%29%29) 2+3i) |
> | -7.315110094901103+1.0427436562359045i |
> | > ([exp](#%28def._%28%28quote._~23~25kernel%29._exp%29%29) 0) |
> | 1 |

> |  |
> | --- |
> | procedure  ([log](#%28def._%28%28quote._~23~25kernel%29._log%29%29) z [b]) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | b : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) = ([exp](#%28def._%28%28quote._~23~25kernel%29._exp%29%29) 1) |

Returns the natural logarithm of z. The result is normally
inexact, but it is exact 0 when z is an exact
1. When z is exact 0,
[exn:fail:contract:divide-by-zero](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract~3adivide-by-zero%29%29) exception is raised.

If b is provided, it serves as an alternative
base. It is equivalent to ([/](#%28def._%28%28quote._~23~25kernel%29._%2F%29%29) ([log](#%28def._%28%28quote._~23~25kernel%29._log%29%29) z) ([log](#%28def._%28%28quote._~23~25kernel%29._log%29%29) b)), but
can potentially run faster. If b is exact
1, [exn:fail:contract:divide-by-zero](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract~3adivide-by-zero%29%29) exception is raised.

Consider using fllogb from [math/flonum](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?tag=%28mod-path._.%27math%2Fflonum.%27%29&version=9.1)
instead when accuracy is important.

Examples:

> |  |
> | --- |
> | > ([log](#%28def._%28%28quote._~23~25kernel%29._log%29%29) ([exp](#%28def._%28%28quote._~23~25kernel%29._exp%29%29) 1)) |
> | 1.0 |
> | > ([log](#%28def._%28%28quote._~23~25kernel%29._log%29%29) 2+3i) |
> | 1.2824746787307684+0.982793723247329i |
> | > ([log](#%28def._%28%28quote._~23~25kernel%29._log%29%29) 1) |
> | 0 |
> | > ([log](#%28def._%28%28quote._~23~25kernel%29._log%29%29) 100 10) |
> | 2.0 |
> | > ([log](#%28def._%28%28quote._~23~25kernel%29._log%29%29) 8 2) |
> | 3.0 |
> | > ([log](#%28def._%28%28quote._~23~25kernel%29._log%29%29) 5 5) |
> | 1.0 |

Changed in version 6.9.0.1 of package base: Added second argument for arbitrary bases.

##### 4.3.2.4 Trigonometric Functions[🔗](#(part._.Trigonometric_.Functions) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([sin](#%28def._%28%28quote._~23~25kernel%29._sin%29%29) z) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns the sine of z, where z is in radians. The
result is normally inexact, but it is exact 0 if z
is exact 0.

Examples:

> |  |
> | --- |
> | > ([sin](#%28def._%28%28quote._~23~25kernel%29._sin%29%29) 3.14159) |
> | 2.65358979335273e-6 |
> | > ([sin](#%28def._%28%28quote._~23~25kernel%29._sin%29%29) 1.0+5.0i) |
> | 62.44551846769654+40.0921657779984i |

> |  |
> | --- |
> | procedure  ([cos](#%28def._%28%28quote._~23~25kernel%29._cos%29%29) z) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns the cosine of z, where z is in radians.

Examples:

> |  |
> | --- |
> | > ([cos](#%28def._%28%28quote._~23~25kernel%29._cos%29%29) 3.14159) |
> | -0.9999999999964793 |
> | > ([cos](#%28def._%28%28quote._~23~25kernel%29._cos%29%29) 1.0+5.0i) |
> | 40.09580630629883-62.43984868079963i |

> |  |
> | --- |
> | procedure  ([tan](#%28def._%28%28quote._~23~25kernel%29._tan%29%29) z) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns the tangent of z, where z is in radians. The
result is normally inexact, but it is exact 0 if z
is exact 0.

Examples:

> |  |
> | --- |
> | > ([tan](#%28def._%28%28quote._~23~25kernel%29._tan%29%29) 0.7854) |
> | 1.0000036732118496 |
> | > ([tan](#%28def._%28%28quote._~23~25kernel%29._tan%29%29) 1.0+5.0i) |
> | 8.256719834229597e-5+1.0000377833796008i |

> |  |
> | --- |
> | procedure  ([asin](#%28def._%28%28quote._~23~25kernel%29._asin%29%29) z) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns the arcsine in radians of z. The result is normally
inexact, but it is exact 0 if z is exact 0.

Examples:

> |  |
> | --- |
> | > ([asin](#%28def._%28%28quote._~23~25kernel%29._asin%29%29) 0.25) |
> | 0.25268025514207865 |
> | > ([asin](#%28def._%28%28quote._~23~25kernel%29._asin%29%29) 1.0+5.0i) |
> | 0.1937931365549322+2.3309746530493123i |

> |  |
> | --- |
> | procedure  ([acos](#%28def._%28%28quote._~23~25kernel%29._acos%29%29) z) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns the arccosine in radians of z.

Examples:

> |  |
> | --- |
> | > ([acos](#%28def._%28%28quote._~23~25kernel%29._acos%29%29) 0.25) |
> | 1.318116071652818 |
> | > ([acos](#%28def._%28%28quote._~23~25kernel%29._acos%29%29) 1.0+5.0i) |
> | 1.3770031902399644-2.3309746530493123i |

> |  |
> | --- |
> | procedure  ([atan](#%28def._%28%28quote._~23~25kernel%29._atan%29%29) z) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | ([atan](#%28def._%28%28quote._~23~25kernel%29._atan%29%29) y x) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | y : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

In the one-argument case, returns the arctangent of the inexact
approximation of z, except that the result is an exact
0 for z as 0, and the [exn:fail:contract:divide-by-zero](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract~3adivide-by-zero%29%29) exception is raised
for z as exact 0+1i or exact 0-1i.

In the two-argument case, the result is roughly the same as ([atan](#%28def._%28%28quote._~23~25kernel%29._atan%29%29) ([/](#%28def._%28%28quote._~23~25kernel%29._%2F%29%29) ([exact->inexact](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-~3einexact%29%29) y)) ([exact->inexact](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-~3einexact%29%29) x)), but the signs of y
and x determine the quadrant of the result. Moreover, a
suitable angle is returned when y divided by x
produces +nan.0 in the case that neither y nor
x is +nan.0. Finally, if y is exact
0 and x is a positive number, the result is
exact 0. If both x and y are exact
0, the [exn:fail:contract:divide-by-zero](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract~3adivide-by-zero%29%29) exception is raised.

Examples:

> |  |
> | --- |
> | > ([atan](#%28def._%28%28quote._~23~25kernel%29._atan%29%29) 0.5) |
> | 0.4636476090008061 |
> | > ([atan](#%28def._%28%28quote._~23~25kernel%29._atan%29%29) 2 1) |
> | 1.1071487177940904 |
> | > ([atan](#%28def._%28%28quote._~23~25kernel%29._atan%29%29) -2 -1) |
> | -2.0344439357957027 |
> | > ([atan](#%28def._%28%28quote._~23~25kernel%29._atan%29%29) 1.0+5.0i) |
> | 1.530881333938778+0.19442614214700213i |
> | > ([atan](#%28def._%28%28quote._~23~25kernel%29._atan%29%29) +inf.0 -inf.0) |
> | 2.356194490192345 |

Changed in version 7.2.0.2 of package base: Changed to raise [exn:fail:contract:divide-by-zero](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract~3adivide-by-zero%29%29)
for 0+1i and 0-1i and to produce exact 0
for any positive x (not just exact values) when y is 0.

##### 4.3.2.5 Complex Numbers[🔗](#(part._.Complex_.Numbers) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([make-rectangular](#%28def._%28%28quote._~23~25kernel%29._make-rectangular%29%29) x y) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | y : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Creates a complex number with x as the real part
and y as the imaginary part. That is, returns ([+](#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) x ([\*](#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) y 0+1i)).

Example:

> |  |
> | --- |
> | > ([make-rectangular](#%28def._%28%28quote._~23~25kernel%29._make-rectangular%29%29) 3 4.0) |
> | 3.0+4.0i |

> |  |
> | --- |
> | procedure  ([make-polar](#%28def._%28%28quote._~23~25kernel%29._make-polar%29%29) magnitude angle) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | magnitude : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | angle : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Creates a complex number which, if thought of as a point,
is magnitude away from the origin and is rotated
angle radians counter clockwise from the positive x-axis.
That is, returns ([+](#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) ([\*](#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) magnitude ([cos](#%28def._%28%28quote._~23~25kernel%29._cos%29%29) angle)) ([\*](#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) magnitude ([sin](#%28def._%28%28quote._~23~25kernel%29._sin%29%29) angle) 0+1i)).

Examples:

> |  |
> | --- |
> | > ([make-polar](#%28def._%28%28quote._~23~25kernel%29._make-polar%29%29) 10 ([\*](#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) [pi](#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29) 1/2)) |
> | 6.123233995736766e-16+10.0i |
> | > ([make-polar](#%28def._%28%28quote._~23~25kernel%29._make-polar%29%29) 10 ([\*](#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) [pi](#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29) 1/4)) |
> | 7.0710678118654755+7.071067811865475i |

> |  |
> | --- |
> | procedure  ([real-part](#%28def._%28%28quote._~23~25kernel%29._real-part%29%29) z) → [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns the real part of the complex number z in rectangle
coordinates.

Examples:

> |  |
> | --- |
> | > ([real-part](#%28def._%28%28quote._~23~25kernel%29._real-part%29%29) 3+4i) |
> | 3 |
> | > ([real-part](#%28def._%28%28quote._~23~25kernel%29._real-part%29%29) 5.0) |
> | 5.0 |

> |  |
> | --- |
> | procedure  ([imag-part](#%28def._%28%28quote._~23~25kernel%29._imag-part%29%29) z) → [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns the imaginary part of the complex number z in
rectangle coordinates.

Examples:

> |  |
> | --- |
> | > ([imag-part](#%28def._%28%28quote._~23~25kernel%29._imag-part%29%29) 3+4i) |
> | 4 |
> | > ([imag-part](#%28def._%28%28quote._~23~25kernel%29._imag-part%29%29) 5.0) |
> | 0 |
> | > ([imag-part](#%28def._%28%28quote._~23~25kernel%29._imag-part%29%29) 5.0+0.0i) |
> | 0.0 |

> |  |
> | --- |
> | procedure  ([magnitude](#%28def._%28%28quote._~23~25kernel%29._magnitude%29%29) z) → ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) ([not/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._not%2Fc%29%29) [negative?](number-types.html#%28def._%28%28quote._~23~25kernel%29._negative~3f%29%29))) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns the magnitude of the complex number z in polar
coordinates. A complex number with +inf.0 or -inf.0
as a component has magnitude +inf.0, even if the other
component is +nan.0.

Examples:

> |  |
> | --- |
> | > ([magnitude](#%28def._%28%28quote._~23~25kernel%29._magnitude%29%29) -3) |
> | 3 |
> | > ([magnitude](#%28def._%28%28quote._~23~25kernel%29._magnitude%29%29) 3.0) |
> | 3.0 |
> | > ([magnitude](#%28def._%28%28quote._~23~25kernel%29._magnitude%29%29) 3+4i) |
> | 5 |

Changed in version 7.2.0.2 of package base: Changed to always return +inf.0
for a complex number with a +inf.0
or -inf.0 component.

> |  |
> | --- |
> | procedure  ([angle](#%28def._%28%28quote._~23~25kernel%29._angle%29%29) z) → [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns the angle of
the complex number z in polar coordinates.

The result is guaranteed to be between ([-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) [pi](#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29)) and
[pi](#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29), possibly equal to [pi](#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29) (but never equal
to ([-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) [pi](#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29))).

Examples:

> |  |
> | --- |
> | > ([angle](#%28def._%28%28quote._~23~25kernel%29._angle%29%29) -3) |
> | 3.141592653589793 |
> | > ([angle](#%28def._%28%28quote._~23~25kernel%29._angle%29%29) 3.0) |
> | 0 |
> | > ([angle](#%28def._%28%28quote._~23~25kernel%29._angle%29%29) 3+4i) |
> | 0.9272952180016122 |
> | > ([angle](#%28def._%28%28quote._~23~25kernel%29._angle%29%29) +inf.0+inf.0i) |
> | 0.7853981633974483 |
> | > ([angle](#%28def._%28%28quote._~23~25kernel%29._angle%29%29) -1) |
> | 3.141592653589793 |

##### 4.3.2.6 Bitwise Operations[🔗](#(part._.Bitwise_.Operations) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([bitwise-ior](#%28def._%28%28quote._~23~25kernel%29._bitwise-ior%29%29) n ...) → [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
> | n : [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |

Returns
the bitwise “inclusive or” of the ns in their (semi-infinite)
two’s complement representation. If no arguments are provided, the
result is 0.

Examples:

> |  |
> | --- |
> | > ([bitwise-ior](#%28def._%28%28quote._~23~25kernel%29._bitwise-ior%29%29) 1 2) |
> | 3 |
> | > ([bitwise-ior](#%28def._%28%28quote._~23~25kernel%29._bitwise-ior%29%29) -32 1) |
> | -31 |

> |  |
> | --- |
> | procedure  ([bitwise-and](#%28def._%28%28quote._~23~25kernel%29._bitwise-and%29%29) n ...) → [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
> | n : [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |

Returns
the bitwise “and” of the ns in their (semi-infinite) two’s
complement representation. If no arguments are provided, the result
is -1.

Examples:

> |  |
> | --- |
> | > ([bitwise-and](#%28def._%28%28quote._~23~25kernel%29._bitwise-and%29%29) 1 2) |
> | 0 |
> | > ([bitwise-and](#%28def._%28%28quote._~23~25kernel%29._bitwise-and%29%29) -32 -1) |
> | -32 |

> |  |
> | --- |
> | procedure  ([bitwise-xor](#%28def._%28%28quote._~23~25kernel%29._bitwise-xor%29%29) n ...) → [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
> | n : [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |

Returns
the bitwise “exclusive or” of the ns in their (semi-infinite)
two’s complement representation. If no arguments are provided, the
result is 0.

Examples:

> |  |
> | --- |
> | > ([bitwise-xor](#%28def._%28%28quote._~23~25kernel%29._bitwise-xor%29%29) 1 5) |
> | 4 |
> | > ([bitwise-xor](#%28def._%28%28quote._~23~25kernel%29._bitwise-xor%29%29) -32 -1) |
> | 31 |

> |  |
> | --- |
> | procedure  ([bitwise-not](#%28def._%28%28quote._~23~25kernel%29._bitwise-not%29%29) n) → [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
> | n : [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |

Returns the
bitwise “not” of n in its (semi-infinite) two’s complement
representation.

Examples:

> |  |
> | --- |
> | > ([bitwise-not](#%28def._%28%28quote._~23~25kernel%29._bitwise-not%29%29) 5) |
> | -6 |
> | > ([bitwise-not](#%28def._%28%28quote._~23~25kernel%29._bitwise-not%29%29) -1) |
> | 0 |

> |  |
> | --- |
> | procedure  ([bitwise-bit-set?](#%28def._%28%28quote._~23~25kernel%29._bitwise-bit-set~3f%29%29) n m) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | n : [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
> | m : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |

Returns #t when the mth bit of n is set in n’s
(semi-infinite) two’s complement representation.

This operation is equivalent to
([not](booleans.html#%28def._%28%28quote._~23~25kernel%29._not%29%29) ([zero?](number-types.html#%28def._%28%28quote._~23~25kernel%29._zero~3f%29%29) ([bitwise-and](#%28def._%28%28quote._~23~25kernel%29._bitwise-and%29%29) n ([arithmetic-shift](#%28def._%28%28quote._~23~25kernel%29._arithmetic-shift%29%29) 1 m)))),
but it is faster and runs in constant time when n is positive.

Examples:

> |  |
> | --- |
> | > ([bitwise-bit-set?](#%28def._%28%28quote._~23~25kernel%29._bitwise-bit-set~3f%29%29) 5 0) |
> | #t |
> | > ([bitwise-bit-set?](#%28def._%28%28quote._~23~25kernel%29._bitwise-bit-set~3f%29%29) 5 2) |
> | #t |
> | > ([bitwise-bit-set?](#%28def._%28%28quote._~23~25kernel%29._bitwise-bit-set~3f%29%29) -5 ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) 2 700)) |
> | #t |

> |  |
> | --- |
> | procedure  ([bitwise-first-bit-set](#%28def._%28%28quote._~23~25kernel%29._bitwise-first-bit-set%29%29) n) → [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
> | n : [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |

Returns -1 if n is 0, otherwise returns the
smallest m for which ([bitwise-bit-set?](#%28def._%28%28quote._~23~25kernel%29._bitwise-bit-set~3f%29%29) n m)
produces #t.

Example:

> |  |
> | --- |
> | > ([bitwise-first-bit-set](#%28def._%28%28quote._~23~25kernel%29._bitwise-first-bit-set%29%29) 128) |
> | 7 |

Added in version 8.16.0.4 of package base.

> |  |
> | --- |
> | procedure  ([bitwise-bit-field](#%28def._%28%28quote._~23~25kernel%29._bitwise-bit-field%29%29) n start end) → [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
> | n : [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
> | start : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | |  | end |  | : |  | |  | | --- | | ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) | | ([>=/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._~3e~3d%2Fc%29%29) start)) | | |

Extracts the bits between position start and ([-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) end 1) (inclusive)
from n and shifts them down to the least significant portion of the number.

This operation is equivalent to the computation

> |  |
> | --- |
> | ([bitwise-and](#%28def._%28%28quote._~23~25kernel%29._bitwise-and%29%29) ([sub1](#%28def._%28%28quote._~23~25kernel%29._sub1%29%29) ([arithmetic-shift](#%28def._%28%28quote._~23~25kernel%29._arithmetic-shift%29%29) 1 ([-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) end start))) |
> | ([arithmetic-shift](#%28def._%28%28quote._~23~25kernel%29._arithmetic-shift%29%29) n ([-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) start))) |

but it runs in constant time when n is positive, start and
end are fixnums, and ([-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) end start) is no more than
the maximum width of a fixnum.

Each pair of examples below uses the same numbers, showing the result
both in binary and as integers.

Examples:

> |  |
> | --- |
> | > ([format](Writing.html#%28def._%28%28quote._~23~25kernel%29._format%29%29) "~b" ([bitwise-bit-field](#%28def._%28%28quote._~23~25kernel%29._bitwise-bit-field%29%29) ([string->number](#%28def._%28%28quote._~23~25kernel%29._string-~3enumber%29%29) "1101" 2) 1 1)) |
> | "0" |
> | > ([bitwise-bit-field](#%28def._%28%28quote._~23~25kernel%29._bitwise-bit-field%29%29) 13 1 1) |
> | 0 |
> | > ([format](Writing.html#%28def._%28%28quote._~23~25kernel%29._format%29%29) "~b" ([bitwise-bit-field](#%28def._%28%28quote._~23~25kernel%29._bitwise-bit-field%29%29) ([string->number](#%28def._%28%28quote._~23~25kernel%29._string-~3enumber%29%29) "1101" 2) 1 3)) |
> | "10" |
> | > ([bitwise-bit-field](#%28def._%28%28quote._~23~25kernel%29._bitwise-bit-field%29%29) 13 1 3) |
> | 2 |
> | > ([format](Writing.html#%28def._%28%28quote._~23~25kernel%29._format%29%29) "~b" ([bitwise-bit-field](#%28def._%28%28quote._~23~25kernel%29._bitwise-bit-field%29%29) ([string->number](#%28def._%28%28quote._~23~25kernel%29._string-~3enumber%29%29) "1101" 2) 1 4)) |
> | "110" |
> | > ([bitwise-bit-field](#%28def._%28%28quote._~23~25kernel%29._bitwise-bit-field%29%29) 13 1 4) |
> | 6 |

> |  |
> | --- |
> | procedure  ([arithmetic-shift](#%28def._%28%28quote._~23~25kernel%29._arithmetic-shift%29%29) n m) → [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
> | n : [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
> | m : [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |

Returns the bitwise “shift” of n in its
(semi-infinite) two’s complement representation. If m is
non-negative, the integer n is shifted left by m bits;
i.e., m new zeros are introduced as rightmost digits. If
m is negative, n is shifted right by ([-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) m)
bits; i.e., the rightmost m digits are dropped.

Examples:

> |  |
> | --- |
> | > ([arithmetic-shift](#%28def._%28%28quote._~23~25kernel%29._arithmetic-shift%29%29) 1 10) |
> | 1024 |
> | > ([arithmetic-shift](#%28def._%28%28quote._~23~25kernel%29._arithmetic-shift%29%29) 255 -3) |
> | 31 |

> |  |
> | --- |
> | procedure  ([integer-length](#%28def._%28%28quote._~23~25kernel%29._integer-length%29%29) n) → [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
> | n : [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |

Returns
the number of bits in the (semi-infinite) two’s complement
representation of n after removing all leading zeros (for
non-negative n) or ones (for negative n).

Examples:

> |  |
> | --- |
> | > ([integer-length](#%28def._%28%28quote._~23~25kernel%29._integer-length%29%29) 8) |
> | 4 |
> | > ([integer-length](#%28def._%28%28quote._~23~25kernel%29._integer-length%29%29) -8) |
> | 3 |

##### 4.3.2.7 Random Numbers[🔗](#(part._.Random_.Numbers) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([random](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._random%29%29) k [rand-gen]) → [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | k : ([integer-in](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._integer-in%29%29) 1 4294967087) |
> | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | rand-gen |  | : |  | [pseudo-random-generator?](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator~3f%29%29) | |  |  |  | = |  | ([current-pseudo-random-generator](#%28def._%28%28quote._~23~25kernel%29._current-pseudo-random-generator%29%29)) | |
> | ([random](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._random%29%29) min max [rand-gen]) → [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
> | min : [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
> | max : ([integer-in](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._integer-in%29%29) ([+](#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) 1 min) ([+](#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) 4294967087 min)) |
> | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | rand-gen |  | : |  | [pseudo-random-generator?](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator~3f%29%29) | |  |  |  | = |  | ([current-pseudo-random-generator](#%28def._%28%28quote._~23~25kernel%29._current-pseudo-random-generator%29%29)) | |
> | ([random](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._random%29%29) [rand-gen]) → ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) [inexact?](number-types.html#%28def._%28%28quote._~23~25kernel%29._inexact~3f%29%29) ([>/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._~3e%2Fc%29%29) 0) ([</c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._~3c%2Fc%29%29) 1)) |
> | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | rand-gen |  | : |  | [pseudo-random-generator?](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator~3f%29%29) | |  |  |  | = |  | ([current-pseudo-random-generator](#%28def._%28%28quote._~23~25kernel%29._current-pseudo-random-generator%29%29)) | |

When called with an integer argument k, returns a random
exact integer in the range 0 to k-1.

When called with two integer arguments min and max, returns a
random exact integer in the range min to max-1.

When called with zero arguments, returns a random inexact number between
0 and 1, exclusive.

In each case, the number is provided by the given pseudo-random number
generator (which defaults to the current one, as produced by
[current-pseudo-random-generator](#%28def._%28%28quote._~23~25kernel%29._current-pseudo-random-generator%29%29)). The generator maintains an
internal state for generating numbers. The random number generator
uses L’Ecuyer’s MRG32k3a algorithm [[L'Ecuyer02](doc-bibliography.html#%28cite._.L%27.Ecuyer02%29)] that has a
state space of practically 192 bits.

When security is a concern, use [crypto-random-bytes](#%28def._%28%28lib._racket%2Frandom..rkt%29._crypto-random-bytes%29%29)
instead of [random](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._random%29%29).

The [math/base](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?tag=%28mod-path._.%27math%2Fbase.%27%29&version=9.1) library provides [additional functions for random number generation](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?tag=%28part._%28.%27%28lib._math%2Fscribblings%2Fmath..scrbl%29.%27._.%27.Random_.Number_.Generation.%27%29%29&version=9.1)
without the limit of 4294967087.

Changed in version 6.4 of package base: Added support for ranges.

> |  |
> | --- |
> | procedure  ([random-seed](#%28def._%28%28quote._~23~25kernel%29._random-seed%29%29) k) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | k : ([integer-in](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._integer-in%29%29) 0 ([sub1](#%28def._%28%28quote._~23~25kernel%29._sub1%29%29) ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) 2 31))) |

Seeds the current pseudo-random number generator with
k. Seeding a generator sets its internal state
deterministically; that is, seeding a generator with a particular
number forces it to produce a sequence of pseudo-random numbers that
is the same across runs and across platforms.

The [random-seed](#%28def._%28%28quote._~23~25kernel%29._random-seed%29%29) function is convenient for some purposes, but
note that the space of states for a pseudo-random number generator is
much larger that the space of allowed values for k. Use
[vector->pseudo-random-generator!](#%28def._%28%28quote._~23~25kernel%29._vector-~3epseudo-random-generator%21%29%29) to set a pseudo-random
number generator to any of its possible states.

> |  |
> | --- |
> | procedure  ([make-pseudo-random-generator](#%28def._%28%28quote._~23~25kernel%29._make-pseudo-random-generator%29%29)) → [pseudo-random-generator?](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator~3f%29%29) |

Returns a new pseudo-random number generator. The new generator is
seeded with a number derived from ([current-milliseconds](time.html#%28def._%28%28quote._~23~25kernel%29._current-milliseconds%29%29)).

> |  |
> | --- |
> | procedure  ([pseudo-random-generator?](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator~3f%29%29) v) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns #t if v is a pseudo-random number generator,
#f otherwise.

> |  |
> | --- |
> | parameter  ([current-pseudo-random-generator](#%28def._%28%28quote._~23~25kernel%29._current-pseudo-random-generator%29%29)) → [pseudo-random-generator?](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator~3f%29%29) |
> | ([current-pseudo-random-generator](#%28def._%28%28quote._~23~25kernel%29._current-pseudo-random-generator%29%29) rand-gen) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | rand-gen : [pseudo-random-generator?](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator~3f%29%29) |

A [parameter](eval-model.html#%28tech._parameter%29) that determines the pseudo-random number generator
used by [random](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._random%29%29).

> |  |
> | --- |
> | procedure  ([pseudo-random-generator->vector](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator-~3evector%29%29) rand-gen) |
> | → [pseudo-random-generator-vector?](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator-vector~3f%29%29) |
> | rand-gen : [pseudo-random-generator?](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator~3f%29%29) |

Produces a vector that represents the complete internal state of
rand-gen. The vector is suitable as an argument to
[vector->pseudo-random-generator](#%28def._%28%28quote._~23~25kernel%29._vector-~3epseudo-random-generator%29%29) to recreate the generator in
its current state (across runs and across platforms).

> |  |
> | --- |
> | procedure  ([vector->pseudo-random-generator](#%28def._%28%28quote._~23~25kernel%29._vector-~3epseudo-random-generator%29%29) vec) |
> | → [pseudo-random-generator?](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator~3f%29%29) |
> | vec : [pseudo-random-generator-vector?](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator-vector~3f%29%29) |

Produces a pseudo-random number generator whose internal state
corresponds to vec.

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([vector->pseudo-random-generator!](#%28def._%28%28quote._~23~25kernel%29._vector-~3epseudo-random-generator%21%29%29) |  | rand-gen |  |  |  |  | |  |  | vec) |  | → |  | [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) | |
> | rand-gen : [pseudo-random-generator?](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator~3f%29%29) |
> | vec : [pseudo-random-generator-vector?](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator-vector~3f%29%29) |

Like [vector->pseudo-random-generator](#%28def._%28%28quote._~23~25kernel%29._vector-~3epseudo-random-generator%29%29), but changes
rand-gen to the given state, instead of creating a new
generator.

> |  |
> | --- |
> | procedure  ([pseudo-random-generator-vector?](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator-vector~3f%29%29) v) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns #t if v is a vector of six exact integers,
where the first three integers are in the range 0 to
4294967086, inclusive; the last three integers are in the
range 0 to 4294944442, inclusive; at least one of
the first three integers is non-zero; and at least one of the last
three integers is non-zero. Otherwise, the result is #f.

##### 4.3.2.8 Other Randomness Utilities[🔗](#(part._.Other_.Randomness_.Utilities) "Link to here")ℹ

|  |  |
| --- | --- |
| ([require](require.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._require%29%29) [racket/random](#%28mod-path._racket%2Frandom%29)) | package: [base](https://pkgs.racket-lang.org/package/base "Install this package using `raco pkg install base`") |

> |  |
> | --- |
> | procedure  ([crypto-random-bytes](#%28def._%28%28lib._racket%2Frandom..rkt%29._crypto-random-bytes%29%29) n) → [bytes?](bytestrings.html#%28def._%28%28quote._~23~25kernel%29._bytes~3f%29%29) |
> | n : [exact-positive-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-positive-integer~3f%29%29) |

Provides an interface to randomness from the underlying operating system. Use
[crypto-random-bytes](#%28def._%28%28lib._racket%2Frandom..rkt%29._crypto-random-bytes%29%29) instead of [random](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._random%29%29) wherever security is a
concern.

Returns n random bytes. On Unix systems, the bytes are
obtained from "/dev/urandom", while Windows uses
the RtlGenRand system function.

Example:

> |  |
> | --- |
> | > ([crypto-random-bytes](#%28def._%28%28lib._racket%2Frandom..rkt%29._crypto-random-bytes%29%29) 14) |
> | #"\0\1\1\2\3\5\b\r\25\"7Y\220\351" |

Added in version 6.3 of package base.

> |  |
> | --- |
> | procedure  ([random-ref](#%28def._%28%28lib._racket%2Frandom..rkt%29._random-ref%29%29) seq [rand-gen]) → [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | seq : [sequence?](sequences.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._sequence~3f%29%29) |
> | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | rand-gen |  | : |  | [pseudo-random-generator?](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator~3f%29%29) | |  |  |  | = |  | ([current-pseudo-random-generator](#%28def._%28%28quote._~23~25kernel%29._current-pseudo-random-generator%29%29)) | |

Returns a random element of the sequence. Like [sequence-length](sequences.html#%28def._%28%28lib._racket%2Fsequence..rkt%29._sequence-length%29%29), does
not terminate on infinite sequences, and evaluates the entire sequence.

Added in version 6.4 of package base.

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([random-sample](#%28def._%28%28lib._racket%2Frandom..rkt%29._random-sample%29%29) |  | seq |  |  |  |  | |  |  | n |  |  |  |  | |  | [ | rand-gen |  |  |  |  | |  |  | #:replacement? replacement?]) |  | → |  | ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) | |
> | seq : [sequence?](sequences.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._sequence~3f%29%29) |
> | n : [exact-positive-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-positive-integer~3f%29%29) |
> | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | rand-gen |  | : |  | [pseudo-random-generator?](#%28def._%28%28quote._~23~25kernel%29._pseudo-random-generator~3f%29%29) | |  |  |  | = |  | ([current-pseudo-random-generator](#%28def._%28%28quote._~23~25kernel%29._current-pseudo-random-generator%29%29)) | |
> | replacement? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) = #t |

Returns a list of n elements of seq, picked at random, listed
in any order.
If replacement? is non-false, elements are drawn with replacement,
which allows for duplicates.

Like [sequence-length](sequences.html#%28def._%28%28lib._racket%2Fsequence..rkt%29._sequence-length%29%29), does not terminate on infinite sequences, and
evaluates the entire sequence.

Added in version 6.4 of package base.

##### 4.3.2.9 Number–String Conversions[🔗](#(part._.Number--.String_.Conversions) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([number->string](#%28def._%28%28quote._~23~25kernel%29._number-~3estring%29%29) z [radix]) → [string?](strings.html#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | radix : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 2 8 10 16) = 10 |

Returns a string that is the printed form of z (see [Printing Numbers](printing.html#%28part._print-number%29))
in the base specified by radix. If z is inexact,
radix must be 10, otherwise the
[exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised.

Examples:

> |  |
> | --- |
> | > ([number->string](#%28def._%28%28quote._~23~25kernel%29._number-~3estring%29%29) 3.0) |
> | "3.0" |
> | > ([number->string](#%28def._%28%28quote._~23~25kernel%29._number-~3estring%29%29) 255 8) |
> | "377" |

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  | | --- | --- | --- | --- | | ([string->number](#%28def._%28%28quote._~23~25kernel%29._string-~3enumber%29%29) |  | s |  | |  | [ | radix |  | |  |  | convert-mode |  | |  |  | decimal-mode |  | |  |  | single-mode]) |  | |
> | → ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) #f [string?](strings.html#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) extflonum?) |
> | s : [string?](strings.html#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | radix : ([integer-in](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._integer-in%29%29) 2 16) = 10 |
> | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | convert-mode |  | : |  | ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 'number-or-false 'read) | |  |  |  | = |  | 'number-or-false | |
> | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | decimal-mode |  | : |  | ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 'decimal-as-inexact 'decimal-as-exact) | |  |  |  | = |  | |  | | --- | | ([if](if.html#%28form._%28%28quote._~23~25kernel%29._if%29%29) ([read-decimal-as-inexact](Reading.html#%28def._%28%28quote._~23~25kernel%29._read-decimal-as-inexact%29%29)) | | 'decimal-as-inexact | | 'decimal-as-exact) | | |
> | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | single-mode |  | : |  | ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 'single 'double) | |  |  |  | = |  | |  | | --- | | ([if](if.html#%28form._%28%28quote._~23~25kernel%29._if%29%29) ([read-single-flonum](Reading.html#%28def._%28%28quote._~23~25kernel%29._read-single-flonum%29%29)) | | 'single | | 'double) | | |

Reads and returns a number datum from s (see
[Reading Numbers](reader.html#%28part._parse-number%29)). The optional radix argument
specifies the default base for the number, which can be overridden by
#b, #o, #d, or #x in the
string.

If convert-mode is 'number-or-false, the result is
#f if s does not parse exactly as a number datum
(with no whitespace). If convert-mode is 'read, the
result can be an [extflonum](extflonums.html#%28tech._extflonum%29), and it can be a string that
contains an error message if [read](Reading.html#%28def._%28%28quote._~23~25kernel%29._read%29%29) of s would report
a reader exception (but the result can still be #f if
[read](Reading.html#%28def._%28%28quote._~23~25kernel%29._read%29%29) would report a symbol).

The decimal-mode argument controls number parsing the same
way that the [read-decimal-as-inexact](Reading.html#%28def._%28%28quote._~23~25kernel%29._read-decimal-as-inexact%29%29) parameter affects
[read](Reading.html#%28def._%28%28quote._~23~25kernel%29._read%29%29).

The single-mode argument controls number parsing the same way
that the [read-single-flonum](Reading.html#%28def._%28%28quote._~23~25kernel%29._read-single-flonum%29%29) parameter affects [read](Reading.html#%28def._%28%28quote._~23~25kernel%29._read%29%29).

Examples:

> |  |
> | --- |
> | > ([string->number](#%28def._%28%28quote._~23~25kernel%29._string-~3enumber%29%29) "3.0+2.5i") |
> | 3.0+2.5i |
> | > ([string->number](#%28def._%28%28quote._~23~25kernel%29._string-~3enumber%29%29) "hello") |
> | #f |
> | > ([string->number](#%28def._%28%28quote._~23~25kernel%29._string-~3enumber%29%29) "111" 7) |
> | 57 |
> | > ([string->number](#%28def._%28%28quote._~23~25kernel%29._string-~3enumber%29%29) "#b111" 7) |
> | 7 |
> | > ([string->number](#%28def._%28%28quote._~23~25kernel%29._string-~3enumber%29%29) "#e+inf.0" 10 'read) |
> | "no exact representation for +inf.0" |
> | > ([string->number](#%28def._%28%28quote._~23~25kernel%29._string-~3enumber%29%29) "10.3" 10 'read 'decimal-as-exact) |
> | 103/10 |

Changed in version 6.8.0.2 of package base: Added the convert-mode and
decimal-mode arguments.
Changed in version 7.3.0.5: Added the single-mode argument.

> |  |
> | --- |
> | procedure  ([real->decimal-string](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._real-~3edecimal-string%29%29) n [decimal-digits]) → [string?](strings.html#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | n : [rational?](number-types.html#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29) |
> | decimal-digits : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = 2 |

Prints n into a string and returns the string. The printed
form of n shows exactly decimal-digits digits after
the decimal point. The printed form uses a minus sign if n is
negative, and it does not use a plus sign if n is positive.

Before printing, n is converted to an exact number,
multiplied by ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) 10 decimal-digits), rounded, and then
divided again by ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) 10 decimal-digits). The result of this
process is an exact number whose decimal representation has no more
than decimal-digits digits after the decimal (and it is
padded with trailing zeros if necessary).

If n is a real number with no decimal representation (e.g.
+nan.0, +inf.0), then the [exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised.
(Any real number that is convertible to decimal notation is rational,
so n must be [rational?](number-types.html#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29), despite the name of the
function.)

Examples:

> |  |
> | --- |
> | > ([real->decimal-string](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._real-~3edecimal-string%29%29) [pi](#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29)) |
> | "3.14" |
> | > ([real->decimal-string](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._real-~3edecimal-string%29%29) [pi](#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29) 5) |
> | "3.14159" |

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([integer-bytes->integer](#%28def._%28%28quote._~23~25kernel%29._integer-bytes-~3einteger%29%29) |  | bstr |  |  |  |  | |  |  | signed? |  |  |  |  | |  | [ | big-endian? |  |  |  |  | |  |  | start |  |  |  |  | |  |  | end]) |  | → |  | [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) | |
> | bstr : [bytes?](bytestrings.html#%28def._%28%28quote._~23~25kernel%29._bytes~3f%29%29) |
> | signed? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | big-endian? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) = ([system-big-endian?](#%28def._%28%28quote._~23~25kernel%29._system-big-endian~3f%29%29)) |
> | start : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = 0 |
> | end : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = ([bytes-length](bytestrings.html#%28def._%28%28quote._~23~25kernel%29._bytes-length%29%29) bstr) |

Converts the machine-format number encoded in bstr to an
exact integer. The start and end arguments specify
the substring to decode, where ([-](#%28def._%28%28quote._~23~25kernel%29._-%29%29) end start) must be 1,
2, 4, or 8. If signed? is true,
then the bytes are decoded as a two’s-complement number, otherwise it
is decoded as an unsigned integer. If big-endian? is true,
then the first byte’s value provides the most significant
eight bits of the number, otherwise the first byte provides the
least-significant eight bits, and so on.

Changed in version 6.10.0.1 of package base: Added support for decoding a 1-byte string.

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([integer->integer-bytes](#%28def._%28%28quote._~23~25kernel%29._integer-~3einteger-bytes%29%29) |  | n |  |  |  |  | |  |  | size-n |  |  |  |  | |  |  | signed? |  |  |  |  | |  | [ | big-endian? |  |  |  |  | |  |  | dest-bstr |  |  |  |  | |  |  | start]) |  | → |  | [bytes?](bytestrings.html#%28def._%28%28quote._~23~25kernel%29._bytes~3f%29%29) | |
> | n : [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
> | size-n : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 1 2 4 8) |
> | signed? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | big-endian? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) = ([system-big-endian?](#%28def._%28%28quote._~23~25kernel%29._system-big-endian~3f%29%29)) |
> | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | dest-bstr |  | : |  | ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [bytes?](bytestrings.html#%28def._%28%28quote._~23~25kernel%29._bytes~3f%29%29) ([not/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._not%2Fc%29%29) [immutable?](booleans.html#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29))) | |  |  |  | = |  | ([make-bytes](bytestrings.html#%28def._%28%28quote._~23~25kernel%29._make-bytes%29%29) size-n) | |
> | start : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = 0 |

Converts the exact integer n to a machine-format number
encoded in a byte string of length size-n, which must be 1,
2, 4, or 8. If signed? is true,
then the number is encoded as two’s complement, otherwise it is
encoded as an unsigned bit stream. If big-endian? is true,
then the most significant eight bits of the number are encoded in the
first byte of the resulting byte string, otherwise the
least-significant bits are encoded in the first byte, and so on.

The dest-bstr argument must be a mutable byte string of
length size-n. The encoding of n is written into
dest-bstr starting at offset start, and
dest-bstr is returned as the result.

If n cannot be encoded in a byte string of the requested size and
format, the [exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised. If dest-bstr is not
of length size-n, the [exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised.

Changed in version 6.10.0.1 of package base: Added support for encoding a 1-byte value.

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([floating-point-bytes->real](#%28def._%28%28quote._~23~25kernel%29._floating-point-bytes-~3ereal%29%29) |  | bstr |  |  |  |  | |  | [ | big-endian? |  |  |  |  | |  |  | start |  |  |  |  | |  |  | end]) |  | → |  | [flonum?](number-types.html#%28def._%28%28quote._~23~25kernel%29._flonum~3f%29%29) | |
> | bstr : [bytes?](bytestrings.html#%28def._%28%28quote._~23~25kernel%29._bytes~3f%29%29) |
> | big-endian? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) = ([system-big-endian?](#%28def._%28%28quote._~23~25kernel%29._system-big-endian~3f%29%29)) |
> | start : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = 0 |
> | end : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = ([bytes-length](bytestrings.html#%28def._%28%28quote._~23~25kernel%29._bytes-length%29%29) bstr) |

Converts the IEEE floating-point number encoded in bstr from
position start (inclusive) to end (exclusive) to an
inexact real number. The difference between start an
end must be either 4 or 8 bytes. If big-endian? is
true, then the first byte’s ASCII value provides the most significant
eight bits of the IEEE representation, otherwise the first byte
provides the least-significant eight bits, and so on.

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([real->floating-point-bytes](#%28def._%28%28quote._~23~25kernel%29._real-~3efloating-point-bytes%29%29) |  | x |  |  |  |  | |  |  | size-n |  |  |  |  | |  | [ | big-endian? |  |  |  |  | |  |  | dest-bstr |  |  |  |  | |  |  | start]) |  | → |  | [bytes?](bytestrings.html#%28def._%28%28quote._~23~25kernel%29._bytes~3f%29%29) | |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | size-n : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 4 8) |
> | big-endian? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) = ([system-big-endian?](#%28def._%28%28quote._~23~25kernel%29._system-big-endian~3f%29%29)) |
> | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | dest-bstr |  | : |  | ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [bytes?](bytestrings.html#%28def._%28%28quote._~23~25kernel%29._bytes~3f%29%29) ([not/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._not%2Fc%29%29) [immutable?](booleans.html#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29))) | |  |  |  | = |  | ([make-bytes](bytestrings.html#%28def._%28%28quote._~23~25kernel%29._make-bytes%29%29) size-n) | |
> | start : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = 0 |

Converts the real number x to its IEEE representation in a
byte string of length size-n, which must be 4 or
8. If big-endian? is true, then the most significant
eight bits of the number are encoded in the first byte of the
resulting byte string, otherwise the least-significant bits are
encoded in the first character, and so on.

The dest-bstr argument must be a mutable byte string of
length size-n. The encoding of n is written into
dest-bstr starting with byte start, and
dest-bstr is returned as the result.

If dest-bstr is provided and it has less than start
plus size-n bytes, the [exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised.

> |  |
> | --- |
> | procedure  ([system-big-endian?](#%28def._%28%28quote._~23~25kernel%29._system-big-endian~3f%29%29)) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |

Returns #t if the native encoding of numbers is big-endian
for the machine running Racket, #f if the native encoding
is little-endian.

##### 4.3.2.10 Extra Constants and Functions[🔗](#(part._.Extra_.Constants_and_.Functions) "Link to here")ℹ

|  |  |
| --- | --- |
| ([require](require.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._require%29%29) [racket/math](#%28mod-path._racket%2Fmath%29)) | package: [base](https://pkgs.racket-lang.org/package/base "Install this package using `raco pkg install base`") |

The bindings documented in this section are provided by the [racket/math](#%28mod-path._racket%2Fmath%29) and [racket](index.html) libraries, but not [racket/base](index.html).

> |  |
> | --- |
> | value  [pi](#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29) : [flonum?](number-types.html#%28def._%28%28quote._~23~25kernel%29._flonum~3f%29%29) |

An approximation of π, the ratio of a circle’s circumference to its
diameter.

Examples:

> |  |
> | --- |
> | > [pi](#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29) |
> | 3.141592653589793 |
> | > ([cos](#%28def._%28%28quote._~23~25kernel%29._cos%29%29) [pi](#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29)) |
> | -1.0 |

> |  |
> | --- |
> | value  [pi.f](#%28def._%28%28lib._racket%2Fmath..rkt%29._pi..f%29%29) : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [single-flonum?](number-types.html#%28def._%28%28quote._~23~25kernel%29._single-flonum~3f%29%29) [flonum?](number-types.html#%28def._%28%28quote._~23~25kernel%29._flonum~3f%29%29)) |

The same value as [pi](#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29), but as a single-precision
floating-point number if the current platform supports it.

Changed in version 7.3.0.5 of package base: Allow value to be a double-precision flonum.

> |  |
> | --- |
> | procedure  ([degrees->radians](#%28def._%28%28lib._racket%2Fmath..rkt%29._degrees-~3eradians%29%29) x) → [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Converts an x-degree angle to radians.

Examples:

> |  |
> | --- |
> | > ([degrees->radians](#%28def._%28%28lib._racket%2Fmath..rkt%29._degrees-~3eradians%29%29) 180) |
> | 3.141592653589793 |
> | > ([sin](#%28def._%28%28quote._~23~25kernel%29._sin%29%29) ([degrees->radians](#%28def._%28%28lib._racket%2Fmath..rkt%29._degrees-~3eradians%29%29) 45)) |
> | 0.7071067811865475 |

> |  |
> | --- |
> | procedure  ([radians->degrees](#%28def._%28%28lib._racket%2Fmath..rkt%29._radians-~3edegrees%29%29) x) → [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Converts x radians to degrees.

Examples:

> |  |
> | --- |
> | > ([radians->degrees](#%28def._%28%28lib._racket%2Fmath..rkt%29._radians-~3edegrees%29%29) [pi](#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29)) |
> | 180.0 |
> | > ([radians->degrees](#%28def._%28%28lib._racket%2Fmath..rkt%29._radians-~3edegrees%29%29) ([\*](#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) 1/4 [pi](#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29))) |
> | 45.0 |

> |  |
> | --- |
> | procedure  ([sqr](#%28def._%28%28lib._racket%2Fmath..rkt%29._sqr%29%29) z) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns ([\*](#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) z z).

> |  |
> | --- |
> | procedure  ([sgn](#%28def._%28%28lib._racket%2Fmath..rkt%29._sgn%29%29) x) → ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) ([=/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._~3d%2Fc%29%29) -1) ([=/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._~3d%2Fc%29%29) 0) ([=/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._~3d%2Fc%29%29) 1) +nan.0 +nan.f) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Returns the sign of x as either -1, 0 (or a signed-zero variant, when
inexact), 1, or not-a-number.

Examples:

> |  |
> | --- |
> | > ([sgn](#%28def._%28%28lib._racket%2Fmath..rkt%29._sgn%29%29) 10) |
> | 1 |
> | > ([sgn](#%28def._%28%28lib._racket%2Fmath..rkt%29._sgn%29%29) -10.0) |
> | -1.0 |
> | > ([sgn](#%28def._%28%28lib._racket%2Fmath..rkt%29._sgn%29%29) 0) |
> | 0 |
> | > ([sgn](#%28def._%28%28lib._racket%2Fmath..rkt%29._sgn%29%29) -0.0) |
> | -0.0 |
> | > ([sgn](#%28def._%28%28lib._racket%2Fmath..rkt%29._sgn%29%29) 0.0) |
> | 0.0 |
> | > ([sgn](#%28def._%28%28lib._racket%2Fmath..rkt%29._sgn%29%29) +nan.0) |
> | +nan.0 |
> | > ([sgn](#%28def._%28%28lib._racket%2Fmath..rkt%29._sgn%29%29) +inf.0) |
> | 1.0 |
> | > ([sgn](#%28def._%28%28lib._racket%2Fmath..rkt%29._sgn%29%29) -inf.0) |
> | -1.0 |

> |  |
> | --- |
> | procedure  ([conjugate](#%28def._%28%28lib._racket%2Fmath..rkt%29._conjugate%29%29) z) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns the complex conjugate of z.

Examples:

> |  |
> | --- |
> | > ([conjugate](#%28def._%28%28lib._racket%2Fmath..rkt%29._conjugate%29%29) 1) |
> | 1 |
> | > ([conjugate](#%28def._%28%28lib._racket%2Fmath..rkt%29._conjugate%29%29) 3+4i) |
> | 3-4i |

> |  |
> | --- |
> | procedure  ([sinh](#%28def._%28%28lib._racket%2Fmath..rkt%29._sinh%29%29) z) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns the hyperbolic sine of z.

> |  |
> | --- |
> | procedure  ([cosh](#%28def._%28%28lib._racket%2Fmath..rkt%29._cosh%29%29) z) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns the hyperbolic cosine of z.

> |  |
> | --- |
> | procedure  ([tanh](#%28def._%28%28lib._racket%2Fmath..rkt%29._tanh%29%29) z) → [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |
> | z : [number?](number-types.html#%28def._%28%28quote._~23~25kernel%29._number~3f%29%29) |

Returns the hyperbolic tangent of z.

> |  |
> | --- |
> | procedure  ([exact-round](#%28def._%28%28lib._racket%2Fmath..rkt%29._exact-round%29%29) x) → [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
> | x : [rational?](number-types.html#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29) |

Equivalent to ([inexact->exact](number-types.html#%28def._%28%28quote._~23~25kernel%29._inexact-~3eexact%29%29) ([round](#%28def._%28%28quote._~23~25kernel%29._round%29%29) x)).

> |  |
> | --- |
> | procedure  ([exact-floor](#%28def._%28%28lib._racket%2Fmath..rkt%29._exact-floor%29%29) x) → [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
> | x : [rational?](number-types.html#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29) |

Equivalent to ([inexact->exact](number-types.html#%28def._%28%28quote._~23~25kernel%29._inexact-~3eexact%29%29) ([floor](#%28def._%28%28quote._~23~25kernel%29._floor%29%29) x)).

> |  |
> | --- |
> | procedure  ([exact-ceiling](#%28def._%28%28lib._racket%2Fmath..rkt%29._exact-ceiling%29%29) x) → [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
> | x : [rational?](number-types.html#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29) |

Equivalent to ([inexact->exact](number-types.html#%28def._%28%28quote._~23~25kernel%29._inexact-~3eexact%29%29) ([ceiling](#%28def._%28%28quote._~23~25kernel%29._ceiling%29%29) x)).

> |  |
> | --- |
> | procedure  ([exact-truncate](#%28def._%28%28lib._racket%2Fmath..rkt%29._exact-truncate%29%29) x) → [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) |
> | x : [rational?](number-types.html#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29) |

Equivalent to ([inexact->exact](number-types.html#%28def._%28%28quote._~23~25kernel%29._inexact-~3eexact%29%29) ([truncate](#%28def._%28%28quote._~23~25kernel%29._truncate%29%29) x)).

> |  |
> | --- |
> | procedure  ([order-of-magnitude](#%28def._%28%28lib._racket%2Fmath..rkt%29._order-of-magnitude%29%29) r) → ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [exact?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact~3f%29%29) [integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29)) |
> | r : ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) [positive?](number-types.html#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29)) |

Computes the greatest exact integer m such that:

> |  |
> | --- |
> | ([<=](#%28def._%28%28quote._~23~25kernel%29._~3c~3d%29%29) ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) 10 m) |
> | ([inexact->exact](number-types.html#%28def._%28%28quote._~23~25kernel%29._inexact-~3eexact%29%29) r)) |

Hence also:

> |  |
> | --- |
> | ([<](#%28def._%28%28quote._~23~25kernel%29._~3c%29%29) ([inexact->exact](number-types.html#%28def._%28%28quote._~23~25kernel%29._inexact-~3eexact%29%29) r) |
> | ([expt](#%28def._%28%28quote._~23~25kernel%29._expt%29%29) 10 ([add1](#%28def._%28%28quote._~23~25kernel%29._add1%29%29) m))) |

Examples:

> |  |
> | --- |
> | > ([order-of-magnitude](#%28def._%28%28lib._racket%2Fmath..rkt%29._order-of-magnitude%29%29) 999) |
> | 2 |
> | > ([order-of-magnitude](#%28def._%28%28lib._racket%2Fmath..rkt%29._order-of-magnitude%29%29) 1000) |
> | 3 |
> | > ([order-of-magnitude](#%28def._%28%28lib._racket%2Fmath..rkt%29._order-of-magnitude%29%29) 1/100) |
> | -2 |
> | > ([order-of-magnitude](#%28def._%28%28lib._racket%2Fmath..rkt%29._order-of-magnitude%29%29) 1/101) |
> | -3 |

> |  |
> | --- |
> | procedure  ([nan?](#%28def._%28%28lib._racket%2Fmath..rkt%29._nan~3f%29%29) x) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Returns #t if x is [eqv?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eqv~3f%29%29) to +nan.0 or +nan.f; otherwise #f.

> |  |
> | --- |
> | procedure  ([infinite?](#%28def._%28%28lib._racket%2Fmath..rkt%29._infinite~3f%29%29) x) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | x : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |

Returns #t if x is +inf.0, -inf.0, +inf.f, -inf.f; otherwise #f.

> |  |
> | --- |
> | procedure  ([positive-integer?](#%28def._%28%28lib._racket%2Fmath..rkt%29._positive-integer~3f%29%29) x) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | x : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Like [exact-positive-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-positive-integer~3f%29%29), but also returns
#t for positive [inexact?](number-types.html#%28def._%28%28quote._~23~25kernel%29._inexact~3f%29%29) integers.

Added in version 6.8.0.2 of package base.

> |  |
> | --- |
> | procedure  ([negative-integer?](#%28def._%28%28lib._racket%2Fmath..rkt%29._negative-integer~3f%29%29) x) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | x : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

The same as ([and](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29) ([integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) x) ([negative?](number-types.html#%28def._%28%28quote._~23~25kernel%29._negative~3f%29%29) x)).

Added in version 6.8.0.2 of package base.

> |  |
> | --- |
> | procedure  ([nonpositive-integer?](#%28def._%28%28lib._racket%2Fmath..rkt%29._nonpositive-integer~3f%29%29) x) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | x : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

The same as ([and](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29) ([integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._integer~3f%29%29) x) ([not](booleans.html#%28def._%28%28quote._~23~25kernel%29._not%29%29) ([positive?](number-types.html#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29) x))).

Added in version 6.8.0.2 of package base.

> |  |
> | --- |
> | procedure  ([nonnegative-integer?](#%28def._%28%28lib._racket%2Fmath..rkt%29._nonnegative-integer~3f%29%29) x) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | x : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Like [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29), but also returns
#t for non-negative [inexact?](number-types.html#%28def._%28%28quote._~23~25kernel%29._inexact~3f%29%29) integers.

Added in version 6.8.0.2 of package base.

> |  |
> | --- |
> | procedure  ([natural?](#%28def._%28%28lib._racket%2Fmath..rkt%29._natural~3f%29%29) x) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | x : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

An alias for [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29).

Added in version 6.8.0.2 of package base.

[top](../index.html "up to the documentation top")  contents  [← prev](number-types.html "backward to \"4.3.1 Number Types\"")  [up](numbers.html "up to \"4.3 Numbers\"")  [next →](flonums.html "forward to \"4.3.3 Flonums\"")