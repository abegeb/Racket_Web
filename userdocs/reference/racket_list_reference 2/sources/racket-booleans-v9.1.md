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
| ▼ | 4 | [Datatypes](data.html) |

|  |  |
| --- | --- |
| 4.1 | [Equality](Equality.html) |
| 4.2 | Booleans |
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
| ► | 4.2 | Booleans |

|  |  |
| --- | --- |
| 4.2.1 | [Boolean Aliases](#%28part._.Boolean_.Aliases%29) |
| 4.2.2 | [Mutability Predicates](#%28part._.Mutability_.Predicates%29) |

On this page:

|  |
| --- |
| [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
| [not](#%28def._%28%28quote._~23~25kernel%29._not%29%29) |
| [immutable?](#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29) |
| 4.2.1 [Boolean Aliases](#%28part._.Boolean_.Aliases%29) |
| [true](#%28def._%28%28lib._racket%2Fbool..rkt%29._true%29%29) |
| [false](#%28def._%28%28lib._racket%2Fbool..rkt%29._false%29%29) |
| [symbol=?](#%28def._%28%28lib._racket%2Fbool..rkt%29._symbol~3d~3f%29%29) |
| [boolean=?](#%28def._%28%28lib._racket%2Fbool..rkt%29._boolean~3d~3f%29%29) |
| [false?](#%28def._%28%28lib._racket%2Fbool..rkt%29._false~3f%29%29) |
| [nand](#%28form._%28%28lib._racket%2Fbool..rkt%29._nand%29%29) |
| [nor](#%28form._%28%28lib._racket%2Fbool..rkt%29._nor%29%29) |
| [implies](#%28form._%28%28lib._racket%2Fbool..rkt%29._implies%29%29) |
| [xor](#%28def._%28%28lib._racket%2Fbool..rkt%29._xor%29%29) |
| 4.2.2 [Mutability Predicates](#%28part._.Mutability_.Predicates%29) |
| [mutable-string?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._mutable-string~3f%29%29) |
| [immutable-string?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._immutable-string~3f%29%29) |
| [mutable-bytes?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._mutable-bytes~3f%29%29) |
| [immutable-bytes?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._immutable-bytes~3f%29%29) |
| [mutable-vector?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._mutable-vector~3f%29%29) |
| [immutable-vector?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._immutable-vector~3f%29%29) |
| [mutable-box?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._mutable-box~3f%29%29) |
| [immutable-box?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._immutable-box~3f%29%29) |
| [mutable-hash?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._mutable-hash~3f%29%29) |
| [immutable-hash?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._immutable-hash~3f%29%29) |

Racket

[top](../index.html "up to the documentation top")  contents  [← prev](Equality.html "backward to \"4.1 Equality\"")  [up](data.html "up to \"4 Datatypes\"")  [next ->](numbers.html "forward to \"4.3 Numbers\"")

### 4.2 Booleans[🔗](#(part._booleans) "Link to here")ℹ

True and false booleans are represented by the values
#t and #f, respectively, though operations that
depend on a boolean value typically treat anything other than
#f as true. The #t value is always [eq?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eq~3f%29%29) to
itself, and #f is always [eq?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eq~3f%29%29) to itself.

See [Reading Booleans](reader.html#%28part._parse-boolean%29)
for information on [read](Reading.html#%28def._%28%28quote._~23~25kernel%29._read%29%29)ing
booleans and [Printing Booleans](printing.html#%28part._print-booleans%29)
for information on [print](Writing.html#%28def._%28%28quote._~23~25kernel%29._print%29%29)ing booleans.

See also [and](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29), [or](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29), [andmap](pairs.html#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._andmap%29%29), and [ormap](pairs.html#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._ormap%29%29).

> |  |
> | --- |
> | procedure  ([boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) v) -> [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns #t if v is #t or #f,
#f otherwise.

Examples:

> |  |
> | --- |
> | > ([boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) #f) |
> | #t |
> | > ([boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) #t) |
> | #t |
> | > ([boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) 'true) |
> | #f |

> |  |
> | --- |
> | procedure  ([not](#%28def._%28%28quote._~23~25kernel%29._not%29%29) v) -> [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns #t if v is #f, #f otherwise.

Examples:

> |  |
> | --- |
> | > ([not](#%28def._%28%28quote._~23~25kernel%29._not%29%29) #f) |
> | #t |
> | > ([not](#%28def._%28%28quote._~23~25kernel%29._not%29%29) #t) |
> | #f |
> | > ([not](#%28def._%28%28quote._~23~25kernel%29._not%29%29) 'we-have-no-bananas) |
> | #f |

> |  |
> | --- |
> | procedure  ([immutable?](#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29) v) -> [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns #t if v is an immutable [string](strings.html#%28tech._string%29),
[byte string](bytestrings.html#%28tech._byte._string%29), [vector](vectors.html#%28tech._vector%29), [hash table](hashtables.html#%28tech._hash._table%29), or [box](boxes.html#%28tech._box%29),
#f otherwise.

Note that [immutable?](#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29) is not a general predicate for
immutability (despite its name). It works only for a handful of
datatypes for which a single predicate-[string?](strings.html#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29),
[vector?](vectors.html#%28def._%28%28quote._~23~25kernel%29._vector~3f%29%29), etc.-recognizes both mutable and immutable variants
of the datatype. In particular, [immutable?](#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29) produces
#f for a [pair](pairs.html#%28tech._pair%29), even though pairs are immutable, since
[pair?](pairs.html#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) implies immutability.

See also [immutable-string?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._immutable-string~3f%29%29), [mutable-string?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._mutable-string~3f%29%29), etc.

Examples:

> |  |
> | --- |
> | > ([immutable?](#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29) 'hello) |
> | #f |
> | > ([immutable?](#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29) "a string") |
> | #t |
> | > ([immutable?](#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29) ([box](boxes.html#%28def._%28%28quote._~23~25kernel%29._box%29%29) 5)) |
> | #f |
> | > ([immutable?](#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29) #(0 1 2 3)) |
> | #t |
> | > ([immutable?](#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29) ([make-hash](hashtables.html#%28def._%28%28quote._~23~25kernel%29._make-hash%29%29))) |
> | #f |
> | > ([immutable?](#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29) ([make-immutable-hash](hashtables.html#%28def._%28%28quote._~23~25kernel%29._make-immutable-hash%29%29) '([a b]))) |
> | #t |
> | > ([immutable?](#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29) #t) |
> | #f |

#### 4.2.1 Boolean Aliases[🔗](#(part._.Boolean_.Aliases) "Link to here")ℹ

|  |  |
| --- | --- |
| ([require](require.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._require%29%29) [racket/bool](#%28mod-path._racket%2Fbool%29)) | package: [base](https://pkgs.racket-lang.org/package/base "Install this package using `raco pkg install base`") |

The bindings documented in this section are provided by the [racket/bool](#%28mod-path._racket%2Fbool%29) and [racket](index.html) libraries, but not [racket/base](index.html).

> |  |
> | --- |
> | value  [true](#%28def._%28%28lib._racket%2Fbool..rkt%29._true%29%29) : [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |

An alias for #t.

> |  |
> | --- |
> | value  [false](#%28def._%28%28lib._racket%2Fbool..rkt%29._false%29%29) : [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |

An alias for #f.

> |  |
> | --- |
> | procedure  ([symbol=?](#%28def._%28%28lib._racket%2Fbool..rkt%29._symbol~3d~3f%29%29) a b) -> [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | a : [symbol?](symbols.html#%28def._%28%28quote._~23~25kernel%29._symbol~3f%29%29) |
> | b : [symbol?](symbols.html#%28def._%28%28quote._~23~25kernel%29._symbol~3f%29%29) |

Returns ([equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) a b) (if a and b are symbols).

> |  |
> | --- |
> | procedure  ([boolean=?](#%28def._%28%28lib._racket%2Fbool..rkt%29._boolean~3d~3f%29%29) a b) -> [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | a : [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | b : [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |

Returns ([equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) a b) (if a and b are booleans).

> |  |
> | --- |
> | procedure  ([false?](#%28def._%28%28lib._racket%2Fbool..rkt%29._false~3f%29%29) v) -> [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns ([not](#%28def._%28%28quote._~23~25kernel%29._not%29%29) v).

> |  |
> | --- |
> | syntax  ([nand](#%28form._%28%28lib._racket%2Fbool..rkt%29._nand%29%29) expr ...) |

Same as ([not](#%28def._%28%28quote._~23~25kernel%29._not%29%29) ([and](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29) expr [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29))).

Examples:

> |  |
> | --- |
> | > ([nand](#%28form._%28%28lib._racket%2Fbool..rkt%29._nand%29%29) #f #t) |
> | #t |
> | > ([nand](#%28form._%28%28lib._racket%2Fbool..rkt%29._nand%29%29) #f ([error](exns.html#%28def._%28%28quote._~23~25kernel%29._error%29%29) 'ack "we don't get here")) |
> | #t |

> |  |
> | --- |
> | syntax  ([nor](#%28form._%28%28lib._racket%2Fbool..rkt%29._nor%29%29) expr ...) |

Same as ([not](#%28def._%28%28quote._~23~25kernel%29._not%29%29) ([or](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) expr [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29))).

In the two argument case, returns #t if neither of the
arguments is a true value.

Examples:

> |  |
> | --- |
> | > ([nor](#%28form._%28%28lib._racket%2Fbool..rkt%29._nor%29%29) #f #t) |
> | #f |
> | > ([nor](#%28form._%28%28lib._racket%2Fbool..rkt%29._nor%29%29) #t ([error](exns.html#%28def._%28%28quote._~23~25kernel%29._error%29%29) 'ack "we don't get here")) |
> | #f |

> |  |
> | --- |
> | syntax  ([implies](#%28form._%28%28lib._racket%2Fbool..rkt%29._implies%29%29) expr1 expr2) |

Checks to be sure that the first
expression implies the second.

Same as ([if](if.html#%28form._%28%28quote._~23~25kernel%29._if%29%29) expr1 expr2 #t).

Examples:

> |  |
> | --- |
> | > ([implies](#%28form._%28%28lib._racket%2Fbool..rkt%29._implies%29%29) #f #t) |
> | #t |
> | > ([implies](#%28form._%28%28lib._racket%2Fbool..rkt%29._implies%29%29) #f #f) |
> | #t |
> | > ([implies](#%28form._%28%28lib._racket%2Fbool..rkt%29._implies%29%29) #t #f) |
> | #f |
> | > ([implies](#%28form._%28%28lib._racket%2Fbool..rkt%29._implies%29%29) #f ([error](exns.html#%28def._%28%28quote._~23~25kernel%29._error%29%29) 'ack "we don't get here")) |
> | #t |

> |  |
> | --- |
> | procedure  ([xor](#%28def._%28%28lib._racket%2Fbool..rkt%29._xor%29%29) b1 b2) -> [any](data-structure-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%29%29) |
> | b1 : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | b2 : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns the exclusive or of b1 and b2.

If exactly one of b1 and b2 is
not #f, then return it. Otherwise, returns
#f.

Examples:

> |  |
> | --- |
> | > ([xor](#%28def._%28%28lib._racket%2Fbool..rkt%29._xor%29%29) 11 #f) |
> | 11 |
> | > ([xor](#%28def._%28%28lib._racket%2Fbool..rkt%29._xor%29%29) #f 22) |
> | 22 |
> | > ([xor](#%28def._%28%28lib._racket%2Fbool..rkt%29._xor%29%29) 11 22) |
> | #f |
> | > ([xor](#%28def._%28%28lib._racket%2Fbool..rkt%29._xor%29%29) #f #f) |
> | #f |

#### 4.2.2 Mutability Predicates[🔗](#(part._.Mutability_.Predicates) "Link to here")ℹ

|  |  |
| --- | --- |
| ([require](require.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._require%29%29) [racket/mutability](#%28mod-path._racket%2Fmutability%29)) | package: [base](https://pkgs.racket-lang.org/package/base "Install this package using `raco pkg install base`") |

The bindings documented in this section are provided by the [racket/mutability](#%28mod-path._racket%2Fmutability%29) library, not [racket/base](index.html) or [racket](index.html).

Added in version 8.9.0.3 of package base.

> |  |  |  |
> | --- | --- | --- |
> | |  | | --- | | procedure  ([mutable-string?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._mutable-string~3f%29%29) v) -> [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) | | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | |
> | |  | | --- | | procedure  ([immutable-string?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._immutable-string~3f%29%29) v) -> [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) | | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | |
> | |  | | --- | | procedure  ([mutable-bytes?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._mutable-bytes~3f%29%29) v) -> [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) | | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | |
> | |  | | --- | | procedure  ([immutable-bytes?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._immutable-bytes~3f%29%29) v) -> [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) | | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | |
> | |  | | --- | | procedure  ([mutable-vector?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._mutable-vector~3f%29%29) v) -> [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) | | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | |
> | |  | | --- | | procedure  ([immutable-vector?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._immutable-vector~3f%29%29) v) -> [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) | | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | |
> | |  | | --- | | procedure  ([mutable-box?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._mutable-box~3f%29%29) v) -> [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) | | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | |
> | |  | | --- | | procedure  ([immutable-box?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._immutable-box~3f%29%29) v) -> [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) | | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | |
> | |  | | --- | | procedure  ([mutable-hash?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._mutable-hash~3f%29%29) v) -> [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) | | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | |
> | |  | | --- | | procedure  ([immutable-hash?](#%28def._%28%28lib._racket%2Fmutability..rkt%29._immutable-hash~3f%29%29) v) -> [boolean?](#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) | | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | |

Predicates that combine [string?](strings.html#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29), [bytes?](bytestrings.html#%28def._%28%28quote._~23~25kernel%29._bytes~3f%29%29),
[vector?](vectors.html#%28def._%28%28quote._~23~25kernel%29._vector~3f%29%29), [box?](boxes.html#%28def._%28%28quote._~23~25kernel%29._box~3f%29%29), and [hash?](hashtables.html#%28def._%28%28quote._~23~25kernel%29._hash~3f%29%29) with
[immutable?](#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29) or its inverse. The predicates are potentially
faster than using [immutable?](#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29) and other predicates separately.

[top](../index.html "up to the documentation top")  contents  [← prev](Equality.html "backward to \"4.1 Equality\"")  [up](data.html "up to \"4 Datatypes\"")  [next ->](numbers.html "forward to \"4.3 Numbers\"")