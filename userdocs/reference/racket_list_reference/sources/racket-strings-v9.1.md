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
| 4.2 | [Booleans](booleans.html) |
| 4.3 | [Numbers](numbers.html) |
| 4.4 | Strings |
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
| ► | 4.4 | Strings |

|  |  |
| --- | --- |
| 4.4.1 | [String Constructors, Selectors, and Mutators](#%28part._.String_.Constructors__.Selectors__and_.Mutators%29) |
| 4.4.2 | [String Comparisons](#%28part._.String_.Comparisons%29) |
| 4.4.3 | [String Conversions](#%28part._.String_.Conversions%29) |
| 4.4.4 | [Locale-Specific String Operations](#%28part._.Locale-.Specific_.String_.Operations%29) |
| 4.4.5 | [String Grapheme Clusters](#%28part._.String_.Grapheme_.Clusters%29) |
| 4.4.6 | [Additional String Functions](#%28part._.Additional_.String_.Functions%29) |
| 4.4.7 | [Converting Values to Strings](#%28part._format%29) |

On this page:

|  |
| --- |
| 4.4.1 [String Constructors, Selectors, and Mutators](#%28part._.String_.Constructors__.Selectors__and_.Mutators%29) |
| [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
| [make-string](#%28def._%28%28quote._~23~25kernel%29._make-string%29%29) |
| [string](#%28def._%28%28quote._~23~25kernel%29._string%29%29) |
| [string->immutable-string](#%28def._%28%28quote._~23~25kernel%29._string-~3eimmutable-string%29%29) |
| [string-length](#%28def._%28%28quote._~23~25kernel%29._string-length%29%29) |
| [string-ref](#%28def._%28%28quote._~23~25kernel%29._string-ref%29%29) |
| [string-set!](#%28def._%28%28quote._~23~25kernel%29._string-set%21%29%29) |
| [substring](#%28def._%28%28quote._~23~25kernel%29._substring%29%29) |
| [string-copy](#%28def._%28%28quote._~23~25kernel%29._string-copy%29%29) |
| [string-copy!](#%28def._%28%28quote._~23~25kernel%29._string-copy%21%29%29) |
| [string-fill!](#%28def._%28%28quote._~23~25kernel%29._string-fill%21%29%29) |
| [string-append](#%28def._%28%28quote._~23~25kernel%29._string-append%29%29) |
| [string-append-immutable](#%28def._%28%28quote._~23~25kernel%29._string-append-immutable%29%29) |
| [string->list](#%28def._%28%28quote._~23~25kernel%29._string-~3elist%29%29) |
| [list->string](#%28def._%28%28quote._~23~25kernel%29._list-~3estring%29%29) |
| [build-string](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._build-string%29%29) |
| 4.4.2 [String Comparisons](#%28part._.String_.Comparisons%29) |
| [string=?](#%28def._%28%28quote._~23~25kernel%29._string~3d~3f%29%29) |
| [string<?](#%28def._%28%28quote._~23~25kernel%29._string~3c~3f%29%29) |
| [string<=?](#%28def._%28%28quote._~23~25kernel%29._string~3c~3d~3f%29%29) |
| [string>?](#%28def._%28%28quote._~23~25kernel%29._string~3e~3f%29%29) |
| [string>=?](#%28def._%28%28quote._~23~25kernel%29._string~3e~3d~3f%29%29) |
| [string-ci=?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3d~3f%29%29) |
| [string-ci<?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3c~3f%29%29) |
| [string-ci<=?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3c~3d~3f%29%29) |
| [string-ci>?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3e~3f%29%29) |
| [string-ci>=?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3e~3d~3f%29%29) |
| 4.4.3 [String Conversions](#%28part._.String_.Conversions%29) |
| [string-upcase](#%28def._%28%28quote._~23~25kernel%29._string-upcase%29%29) |
| [string-downcase](#%28def._%28%28quote._~23~25kernel%29._string-downcase%29%29) |
| [string-titlecase](#%28def._%28%28quote._~23~25kernel%29._string-titlecase%29%29) |
| [string-foldcase](#%28def._%28%28quote._~23~25kernel%29._string-foldcase%29%29) |
| [string-normalize-nfd](#%28def._%28%28quote._~23~25kernel%29._string-normalize-nfd%29%29) |
| [string-normalize-nfkd](#%28def._%28%28quote._~23~25kernel%29._string-normalize-nfkd%29%29) |
| [string-normalize-nfc](#%28def._%28%28quote._~23~25kernel%29._string-normalize-nfc%29%29) |
| [string-normalize-nfkc](#%28def._%28%28quote._~23~25kernel%29._string-normalize-nfkc%29%29) |
| 4.4.4 [Locale-Specific String Operations](#%28part._.Locale-.Specific_.String_.Operations%29) |
| [string-locale=?](#%28def._%28%28quote._~23~25kernel%29._string-locale~3d~3f%29%29) |
| [string-locale<?](#%28def._%28%28quote._~23~25kernel%29._string-locale~3c~3f%29%29) |
| [string-locale>?](#%28def._%28%28quote._~23~25kernel%29._string-locale~3e~3f%29%29) |
| [string-locale-ci=?](#%28def._%28%28quote._~23~25kernel%29._string-locale-ci~3d~3f%29%29) |
| [string-locale-ci<?](#%28def._%28%28quote._~23~25kernel%29._string-locale-ci~3c~3f%29%29) |
| [string-locale-ci>?](#%28def._%28%28quote._~23~25kernel%29._string-locale-ci~3e~3f%29%29) |
| [string-locale-upcase](#%28def._%28%28quote._~23~25kernel%29._string-locale-upcase%29%29) |
| [string-locale-downcase](#%28def._%28%28quote._~23~25kernel%29._string-locale-downcase%29%29) |
| 4.4.5 [String Grapheme Clusters](#%28part._.String_.Grapheme_.Clusters%29) |
| [string-grapheme-span](#%28def._%28%28quote._~23~25kernel%29._string-grapheme-span%29%29) |
| [string-grapheme-count](#%28def._%28%28quote._~23~25kernel%29._string-grapheme-count%29%29) |
| 4.4.6 [Additional String Functions](#%28part._.Additional_.String_.Functions%29) |
| [string-append\*](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-append%2A%29%29) |
| [string-join](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-join%29%29) |
| [string-normalize-spaces](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-normalize-spaces%29%29) |
| [string-replace](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-replace%29%29) |
| [string-split](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-split%29%29) |
| [string-trim](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-trim%29%29) |
| [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) |
| [string-find](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-find%29%29) |
| [string-contains?](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-contains~3f%29%29) |
| [string-prefix?](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-prefix~3f%29%29) |
| [string-suffix?](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-suffix~3f%29%29) |
| 4.4.7 [Converting Values to Strings](#%28part._format%29) |
| [~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) |
| [~v](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ev%29%29) |
| [~s](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7es%29%29) |
| [~e](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ee%29%29) |
| [~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) |
| [~.a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7e..a%29%29) |
| [~.v](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7e..v%29%29) |
| [~.s](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7e..s%29%29) |

Racket

[top](../index.html "up to the documentation top")  contents  [← prev](extflonums.html "backward to \"4.3.5 Extflonums\"")  [up](data.html "up to \"4 Datatypes\"")  [next →](bytestrings.html "forward to \"4.5 Byte Strings\"")

### 4.4 Strings[🔗](#(part._strings) "Link to here")ℹ

> > > ![+](finger.png)[Strings (Unicode)](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=strings.html&version=9.1) in [The Racket Guide](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=index.html&version=9.1) introduces strings.

A string is a fixed-length array of
[characters](characters.html).

A string can be mutable or
immutable. When an immutable string is provided to a
procedure like [string-set!](#%28def._%28%28quote._~23~25kernel%29._string-set%21%29%29), the
[exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised. String constants generated by the
default reader (see [Reading Strings](reader.html#%28part._parse-string%29)) are
immutable, and they are [interned](reader.html#%28tech._interned%29) in [read-syntax](Reading.html#%28def._%28%28quote._~23~25kernel%29._read-syntax%29%29) mode.
Use [immutable?](booleans.html#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29) to check whether a string is immutable.

Two strings are [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) when they have the same length and
contain the same sequence of characters.

A string can be used as a single-valued sequence (see
[Sequences](sequences.html)). The characters of the string serve as elements
of the sequence. See also [in-string](sequences.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._in-string%29%29).

See [Reading Strings](reader.html#%28part._parse-string%29)
for information on [read](Reading.html#%28def._%28%28quote._~23~25kernel%29._read%29%29)ing
strings and [Printing Strings](printing.html#%28part._print-string%29)
for information on [print](Writing.html#%28def._%28%28quote._~23~25kernel%29._print%29%29)ing strings.

See also: [immutable?](booleans.html#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29), [symbol->string](symbols.html#%28def._%28%28quote._~23~25kernel%29._symbol-~3estring%29%29),
[bytes->string/utf-8](bytestrings.html#%28def._%28%28quote._~23~25kernel%29._bytes-~3estring%2Futf-8%29%29).

#### 4.4.1 String Constructors, Selectors, and Mutators[🔗](#(part._.String_.Constructors__.Selectors__and_.Mutators) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) v) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns #t if v
is a string, #f otherwise.

See also [immutable-string?](booleans.html#%28def._%28%28lib._racket%2Fmutability..rkt%29._immutable-string~3f%29%29) and [mutable-string?](booleans.html#%28def._%28%28lib._racket%2Fmutability..rkt%29._mutable-string~3f%29%29).

Examples:

> |  |
> | --- |
> | > ([string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) "Apple") |
> | #t |
> | > ([string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) 'apple) |
> | #f |

> |  |
> | --- |
> | procedure  ([make-string](#%28def._%28%28quote._~23~25kernel%29._make-string%29%29) k [char]) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | k : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | char : [char?](characters.html#%28def._%28%28quote._~23~25kernel%29._char~3f%29%29) = #\nul |

Returns a new mutable string of length k where
each position in the string is initialized with the character
char.

Example:

> |  |
> | --- |
> | > ([make-string](#%28def._%28%28quote._~23~25kernel%29._make-string%29%29) 5 #\z) |
> | "zzzzz" |

> |  |
> | --- |
> | procedure  ([string](#%28def._%28%28quote._~23~25kernel%29._string%29%29) char ...) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | char : [char?](characters.html#%28def._%28%28quote._~23~25kernel%29._char~3f%29%29) |

Returns a new
mutable string whose length is the number of provided chars, and
whose positions are initialized with the given chars.

Example:

> |  |
> | --- |
> | > ([string](#%28def._%28%28quote._~23~25kernel%29._string%29%29) #\A #\p #\p #\l #\e) |
> | "Apple" |

> |  |
> | --- |
> | procedure  ([string->immutable-string](#%28def._%28%28quote._~23~25kernel%29._string-~3eimmutable-string%29%29) str) → ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) [immutable?](booleans.html#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29)) |
> | str : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Returns an immutable string with the same content as
str, returning str itself if str is
immutable.

Examples:

> |  |
> | --- |
> | > ([immutable?](booleans.html#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29) ([string](#%28def._%28%28quote._~23~25kernel%29._string%29%29) #\H #\e #\l #\l #\o)) |
> | #f |
> | > ([immutable?](booleans.html#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29) ([string->immutable-string](#%28def._%28%28quote._~23~25kernel%29._string-~3eimmutable-string%29%29) ([string](#%28def._%28%28quote._~23~25kernel%29._string%29%29) #\H #\e #\l #\l #\o))) |
> | #t |

> |  |
> | --- |
> | procedure  ([string-length](#%28def._%28%28quote._~23~25kernel%29._string-length%29%29) str) → [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | str : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Returns the length of str.

Example:

> |  |
> | --- |
> | > ([string-length](#%28def._%28%28quote._~23~25kernel%29._string-length%29%29) "Apple") |
> | 5 |

> |  |
> | --- |
> | procedure  ([string-ref](#%28def._%28%28quote._~23~25kernel%29._string-ref%29%29) str k) → [char?](characters.html#%28def._%28%28quote._~23~25kernel%29._char~3f%29%29) |
> | str : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | k : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |

Returns the character at position k in str.
The first position in the string corresponds to 0, so the
position k must be less than the length of the string,
otherwise the [exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised.

Example:

> |  |
> | --- |
> | > ([string-ref](#%28def._%28%28quote._~23~25kernel%29._string-ref%29%29) "Apple" 0) |
> | #\A |

> |  |
> | --- |
> | procedure  ([string-set!](#%28def._%28%28quote._~23~25kernel%29._string-set%21%29%29) str k char) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | str : ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) ([not/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._not%2Fc%29%29) [immutable?](booleans.html#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29))) |
> | k : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | char : [char?](characters.html#%28def._%28%28quote._~23~25kernel%29._char~3f%29%29) |

Changes the
character position k in str to char. The first
position in the string corresponds to 0, so the position
k must be less than the length of the string, otherwise the
[exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised.

Examples:

> |  |
> | --- |
> | > ([define](define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) s ([string](#%28def._%28%28quote._~23~25kernel%29._string%29%29) #\A #\p #\p #\l #\e)) |
> | > ([string-set!](#%28def._%28%28quote._~23~25kernel%29._string-set%21%29%29) s 4 #\y) |
> | > s |
> | "Apply" |

> |  |
> | --- |
> | procedure  ([substring](#%28def._%28%28quote._~23~25kernel%29._substring%29%29) str start [end]) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | start : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | end : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = ([string-length](#%28def._%28%28quote._~23~25kernel%29._string-length%29%29) str) |

Returns a new mutable string that is ([-](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._-%29%29) end start)
characters long, and that contains the same characters as
str from start inclusive to end exclusive.
The first position in a string corresponds to 0, so
the start and end arguments must be less than or
equal to the length of str, and end must be greater
than or equal to start, otherwise the
[exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised.

Examples:

> |  |
> | --- |
> | > ([substring](#%28def._%28%28quote._~23~25kernel%29._substring%29%29) "Apple" 1 3) |
> | "pp" |
> | > ([substring](#%28def._%28%28quote._~23~25kernel%29._substring%29%29) "Apple" 1) |
> | "pple" |

> |  |
> | --- |
> | procedure  ([string-copy](#%28def._%28%28quote._~23~25kernel%29._string-copy%29%29) str) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Returns
([substring](#%28def._%28%28quote._~23~25kernel%29._substring%29%29) str 0).

Examples:

> |  |
> | --- |
> | > ([define](define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) s1 "Yui") |
> | > ([define](define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) pilot ([string-copy](#%28def._%28%28quote._~23~25kernel%29._string-copy%29%29) s1)) |
> | > ([list](pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29) s1 pilot) |
> | '("Yui" "Yui") |
> | |  | | --- | | > ([for](for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%29%29) ([i ([in-naturals](sequences.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._in-naturals%29%29))] [ch '(#\R #\e #\i)]) | | ([string-set!](#%28def._%28%28quote._~23~25kernel%29._string-set%21%29%29) pilot i ch)) | |
> | > ([list](pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29) s1 pilot) |
> | '("Yui" "Rei") |

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([string-copy!](#%28def._%28%28quote._~23~25kernel%29._string-copy%21%29%29) |  | dest |  |  |  |  | |  |  | dest-start |  |  |  |  | |  |  | src |  |  |  |  | |  | [ | src-start |  |  |  |  | |  |  | src-end]) |  | → |  | [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) | |
> | dest : ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) ([not/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._not%2Fc%29%29) [immutable?](booleans.html#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29))) |
> | dest-start : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | src : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | src-start : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = 0 |
> | src-end : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = ([string-length](#%28def._%28%28quote._~23~25kernel%29._string-length%29%29) src) |

Changes the characters of dest starting at position
dest-start to match the characters in src from
src-start (inclusive) to src-end (exclusive),
where the first position in a string corresponds to 0. The
strings dest and src can be the same string, and in
that case the destination region can overlap with the source region;
the destination characters after the copy match the source characters
from before the copy. If any of dest-start,
src-start, or src-end are out of range (taking into
account the sizes of the strings and the source and destination
regions), the [exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised.

Examples:

> |  |
> | --- |
> | > ([define](define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) s ([string](#%28def._%28%28quote._~23~25kernel%29._string%29%29) #\A #\p #\p #\l #\e)) |
> | > ([string-copy!](#%28def._%28%28quote._~23~25kernel%29._string-copy%21%29%29) s 4 "y") |
> | > ([string-copy!](#%28def._%28%28quote._~23~25kernel%29._string-copy%21%29%29) s 0 s 3 4) |
> | > s |
> | "lpply" |

> |  |
> | --- |
> | procedure  ([string-fill!](#%28def._%28%28quote._~23~25kernel%29._string-fill%21%29%29) dest char) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | dest : ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) ([not/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._not%2Fc%29%29) [immutable?](booleans.html#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29))) |
> | char : [char?](characters.html#%28def._%28%28quote._~23~25kernel%29._char~3f%29%29) |

Changes dest so that every position in the
string is filled with char.

Examples:

> |  |
> | --- |
> | > ([define](define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) s ([string](#%28def._%28%28quote._~23~25kernel%29._string%29%29) #\A #\p #\p #\l #\e)) |
> | > ([string-fill!](#%28def._%28%28quote._~23~25kernel%29._string-fill%21%29%29) s #\q) |
> | > s |
> | "qqqqq" |

> |  |
> | --- |
> | procedure  ([string-append](#%28def._%28%28quote._~23~25kernel%29._string-append%29%29) str ...) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Returns a new mutable string that is
as long as the sum of the given strs’ lengths, and that
contains the concatenated characters of the given strs. If no
strs are provided, the result is a zero-length string.

Example:

> |  |
> | --- |
> | > ([string-append](#%28def._%28%28quote._~23~25kernel%29._string-append%29%29) "Apple" "Banana") |
> | "AppleBanana" |

> |  |
> | --- |
> | procedure  ([string-append-immutable](#%28def._%28%28quote._~23~25kernel%29._string-append-immutable%29%29) str ...) → ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) [immutable?](booleans.html#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29)) |
> | str : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

The same as [string-append](#%28def._%28%28quote._~23~25kernel%29._string-append%29%29), but the result is an immutable
string.

Examples:

> |  |
> | --- |
> | > ([string-append-immutable](#%28def._%28%28quote._~23~25kernel%29._string-append-immutable%29%29) "Apple" "Banana") |
> | "AppleBanana" |
> | > ([immutable?](booleans.html#%28def._%28%28quote._~23~25kernel%29._immutable~3f%29%29) ([string-append-immutable](#%28def._%28%28quote._~23~25kernel%29._string-append-immutable%29%29) "A" "B")) |
> | #t |

Added in version 7.5.0.14 of package base.

> |  |
> | --- |
> | procedure  ([string->list](#%28def._%28%28quote._~23~25kernel%29._string-~3elist%29%29) str) → ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [char?](characters.html#%28def._%28%28quote._~23~25kernel%29._char~3f%29%29)) |
> | str : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Returns a new
list of characters corresponding to the content of str. That is,
the length of the list is ([string-length](#%28def._%28%28quote._~23~25kernel%29._string-length%29%29) str), and the
sequence of characters in str is the same sequence in the
result list.

Example:

> |  |
> | --- |
> | > ([string->list](#%28def._%28%28quote._~23~25kernel%29._string-~3elist%29%29) "Apple") |
> | '(#\A #\p #\p #\l #\e) |

> |  |
> | --- |
> | procedure  ([list->string](#%28def._%28%28quote._~23~25kernel%29._list-~3estring%29%29) lst) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | lst : ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [char?](characters.html#%28def._%28%28quote._~23~25kernel%29._char~3f%29%29)) |

Returns a new
mutable string whose content is the list of characters in lst.
That is, the length of the string is ([length](pairs.html#%28def._%28%28quote._~23~25kernel%29._length%29%29) lst), and
the sequence of characters in lst is the same sequence in
the result string.

Example:

> |  |
> | --- |
> | > ([list->string](#%28def._%28%28quote._~23~25kernel%29._list-~3estring%29%29) ([list](pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29) #\A #\p #\p #\l #\e)) |
> | "Apple" |

> |  |
> | --- |
> | procedure  ([build-string](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._build-string%29%29) n proc) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | n : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | proc : ([exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [char?](characters.html#%28def._%28%28quote._~23~25kernel%29._char~3f%29%29)) |

Creates a string of n characters by applying proc to
the integers from 0 to ([sub1](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._sub1%29%29) n) in order. If
str is the resulting string, then ([string-ref](#%28def._%28%28quote._~23~25kernel%29._string-ref%29%29) str i) is the character produced by (proc i).

Example:

> |  |
> | --- |
> | > ([build-string](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._build-string%29%29) 5 ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (i) ([integer->char](characters.html#%28def._%28%28quote._~23~25kernel%29._integer-~3echar%29%29) ([+](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) i 97)))) |
> | "abcde" |

#### 4.4.2 String Comparisons[🔗](#(part._.String_.Comparisons) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([string=?](#%28def._%28%28quote._~23~25kernel%29._string~3d~3f%29%29) str1 str2 ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | str1 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str2 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Returns
#t if all of the arguments are [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29).

Examples:

> |  |
> | --- |
> | > ([string=?](#%28def._%28%28quote._~23~25kernel%29._string~3d~3f%29%29) "Apple" "apple") |
> | #f |
> | > ([string=?](#%28def._%28%28quote._~23~25kernel%29._string~3d~3f%29%29) "a" "as" "a") |
> | #f |

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([string<?](#%28def._%28%28quote._~23~25kernel%29._string~3c~3f%29%29) str1 str2 ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | str1 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str2 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Returns #t if the arguments are lexicographically sorted
increasing, where individual characters are ordered by
[char<?](characters.html#%28def._%28%28quote._~23~25kernel%29._char~3c~3f%29%29), #f otherwise.

Examples:

> |  |
> | --- |
> | > ([string<?](#%28def._%28%28quote._~23~25kernel%29._string~3c~3f%29%29) "Apple" "apple") |
> | #t |
> | > ([string<?](#%28def._%28%28quote._~23~25kernel%29._string~3c~3f%29%29) "apple" "Apple") |
> | #f |
> | > ([string<?](#%28def._%28%28quote._~23~25kernel%29._string~3c~3f%29%29) "a" "b" "c") |
> | #t |

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([string<=?](#%28def._%28%28quote._~23~25kernel%29._string~3c~3d~3f%29%29) str1 str2 ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | str1 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str2 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like [string<?](#%28def._%28%28quote._~23~25kernel%29._string~3c~3f%29%29), but checks whether the arguments are nondecreasing.

Examples:

> |  |
> | --- |
> | > ([string<=?](#%28def._%28%28quote._~23~25kernel%29._string~3c~3d~3f%29%29) "Apple" "apple") |
> | #t |
> | > ([string<=?](#%28def._%28%28quote._~23~25kernel%29._string~3c~3d~3f%29%29) "apple" "Apple") |
> | #f |
> | > ([string<=?](#%28def._%28%28quote._~23~25kernel%29._string~3c~3d~3f%29%29) "a" "b" "b") |
> | #t |

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([string>?](#%28def._%28%28quote._~23~25kernel%29._string~3e~3f%29%29) str1 str2 ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | str1 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str2 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like [string<?](#%28def._%28%28quote._~23~25kernel%29._string~3c~3f%29%29), but checks whether the arguments are decreasing.

Examples:

> |  |
> | --- |
> | > ([string>?](#%28def._%28%28quote._~23~25kernel%29._string~3e~3f%29%29) "Apple" "apple") |
> | #f |
> | > ([string>?](#%28def._%28%28quote._~23~25kernel%29._string~3e~3f%29%29) "apple" "Apple") |
> | #t |
> | > ([string>?](#%28def._%28%28quote._~23~25kernel%29._string~3e~3f%29%29) "c" "b" "a") |
> | #t |

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([string>=?](#%28def._%28%28quote._~23~25kernel%29._string~3e~3d~3f%29%29) str1 str2 ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | str1 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str2 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like [string<?](#%28def._%28%28quote._~23~25kernel%29._string~3c~3f%29%29), but checks whether the arguments are nonincreasing.

Examples:

> |  |
> | --- |
> | > ([string>=?](#%28def._%28%28quote._~23~25kernel%29._string~3e~3d~3f%29%29) "Apple" "apple") |
> | #f |
> | > ([string>=?](#%28def._%28%28quote._~23~25kernel%29._string~3e~3d~3f%29%29) "apple" "Apple") |
> | #t |
> | > ([string>=?](#%28def._%28%28quote._~23~25kernel%29._string~3e~3d~3f%29%29) "c" "b" "b") |
> | #t |

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([string-ci=?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3d~3f%29%29) str1 str2 ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | str1 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str2 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Returns #t if all of the arguments are [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) after
locale-insensitive case-folding via [string-foldcase](#%28def._%28%28quote._~23~25kernel%29._string-foldcase%29%29).

Examples:

> |  |
> | --- |
> | > ([string-ci=?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3d~3f%29%29) "Apple" "apple") |
> | #t |
> | > ([string-ci=?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3d~3f%29%29) "a" "a" "a") |
> | #t |

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([string-ci<?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3c~3f%29%29) str1 str2 ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | str1 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str2 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like [string<?](#%28def._%28%28quote._~23~25kernel%29._string~3c~3f%29%29), but checks whether the arguments would be in
increasing order if each was first case-folded using
[string-foldcase](#%28def._%28%28quote._~23~25kernel%29._string-foldcase%29%29) (which is locale-insensitive).

Examples:

> |  |
> | --- |
> | > ([string-ci<?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3c~3f%29%29) "Apple" "apple") |
> | #f |
> | > ([string-ci<?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3c~3f%29%29) "apple" "banana") |
> | #t |
> | > ([string-ci<?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3c~3f%29%29) "a" "b" "c") |
> | #t |

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([string-ci<=?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3c~3d~3f%29%29) str1 str2 ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | str1 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str2 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like [string-ci<?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3c~3f%29%29), but checks whether the arguments would be nondecreasing after case-folding.

Examples:

> |  |
> | --- |
> | > ([string-ci<=?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3c~3d~3f%29%29) "Apple" "apple") |
> | #t |
> | > ([string-ci<=?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3c~3d~3f%29%29) "apple" "Apple") |
> | #t |
> | > ([string-ci<=?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3c~3d~3f%29%29) "a" "b" "b") |
> | #t |

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([string-ci>?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3e~3f%29%29) str1 str2 ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | str1 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str2 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like [string-ci<?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3c~3f%29%29), but checks whether the arguments would be decreasing after case-folding.

Examples:

> |  |
> | --- |
> | > ([string-ci>?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3e~3f%29%29) "Apple" "apple") |
> | #f |
> | > ([string-ci>?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3e~3f%29%29) "banana" "Apple") |
> | #t |
> | > ([string-ci>?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3e~3f%29%29) "c" "b" "a") |
> | #t |

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([string-ci>=?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3e~3d~3f%29%29) str1 str2 ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | str1 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str2 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like [string-ci<?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3c~3f%29%29), but checks whether the arguments would be nonincreasing after case-folding.

Examples:

> |  |
> | --- |
> | > ([string-ci>=?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3e~3d~3f%29%29) "Apple" "apple") |
> | #t |
> | > ([string-ci>=?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3e~3d~3f%29%29) "apple" "Apple") |
> | #t |
> | > ([string-ci>=?](#%28def._%28%28quote._~23~25kernel%29._string-ci~3e~3d~3f%29%29) "c" "b" "b") |
> | #t |

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

#### 4.4.3 String Conversions[🔗](#(part._.String_.Conversions) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([string-upcase](#%28def._%28%28quote._~23~25kernel%29._string-upcase%29%29) str) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Returns
a string
whose characters are the upcase conversion of the characters in
str. The conversion uses Unicode’s locale-independent
conversion rules that map code-point sequences to code-point
sequences (instead of simply mapping a 1-to-1 function on code points
over the string), so the string produced by the conversion can be
longer than the input string.

Examples:

> |  |
> | --- |
> | > ([string-upcase](#%28def._%28%28quote._~23~25kernel%29._string-upcase%29%29) "abc!") |
> | "ABC!" |
> | > ([string-upcase](#%28def._%28%28quote._~23~25kernel%29._string-upcase%29%29) "Straße") |
> | "STRASSE" |

> |  |
> | --- |
> | procedure  ([string-downcase](#%28def._%28%28quote._~23~25kernel%29._string-downcase%29%29) string) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | string : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like
[string-upcase](#%28def._%28%28quote._~23~25kernel%29._string-upcase%29%29), but the downcase conversion.

Examples:

> |  |
> | --- |
> | > ([string-downcase](#%28def._%28%28quote._~23~25kernel%29._string-downcase%29%29) "aBC!") |
> | "abc!" |
> | > ([string-downcase](#%28def._%28%28quote._~23~25kernel%29._string-downcase%29%29) "Straße") |
> | "straße" |
> | > ([string-downcase](#%28def._%28%28quote._~23~25kernel%29._string-downcase%29%29) "ΚΑΟΣ") |
> | "καος" |
> | > ([string-downcase](#%28def._%28%28quote._~23~25kernel%29._string-downcase%29%29) "Σ") |
> | "σ" |

> |  |
> | --- |
> | procedure  ([string-titlecase](#%28def._%28%28quote._~23~25kernel%29._string-titlecase%29%29) string) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | string : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like
[string-upcase](#%28def._%28%28quote._~23~25kernel%29._string-upcase%29%29), but the titlecase conversion only for the
first character in each sequence of cased characters in str
(ignoring case-ignorable characters).

Examples:

> |  |
> | --- |
> | > ([string-titlecase](#%28def._%28%28quote._~23~25kernel%29._string-titlecase%29%29) "aBC  twO") |
> | "Abc  Two" |
> | > ([string-titlecase](#%28def._%28%28quote._~23~25kernel%29._string-titlecase%29%29) "y2k") |
> | "Y2k" |
> | > ([string-titlecase](#%28def._%28%28quote._~23~25kernel%29._string-titlecase%29%29) "main straße") |
> | "Main Straße" |
> | > ([string-titlecase](#%28def._%28%28quote._~23~25kernel%29._string-titlecase%29%29) "stra ße") |
> | "Stra Sse" |

> |  |
> | --- |
> | procedure  ([string-foldcase](#%28def._%28%28quote._~23~25kernel%29._string-foldcase%29%29) string) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | string : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like
[string-upcase](#%28def._%28%28quote._~23~25kernel%29._string-upcase%29%29), but the case-folding conversion.

Examples:

> |  |
> | --- |
> | > ([string-foldcase](#%28def._%28%28quote._~23~25kernel%29._string-foldcase%29%29) "aBC!") |
> | "abc!" |
> | > ([string-foldcase](#%28def._%28%28quote._~23~25kernel%29._string-foldcase%29%29) "Straße") |
> | "strasse" |
> | > ([string-foldcase](#%28def._%28%28quote._~23~25kernel%29._string-foldcase%29%29) "ΚΑΟΣ") |
> | "καοσ" |

> |  |
> | --- |
> | procedure  ([string-normalize-nfd](#%28def._%28%28quote._~23~25kernel%29._string-normalize-nfd%29%29) string) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | string : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Returns a
string that is the Unicode normalized form D of string. If
the given string is already in the corresponding Unicode normal form,
the string may be returned directly as the result (instead of a newly
allocated string).

Example:

> |  |
> | --- |
> | > ([equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) ([string-normalize-nfd](#%28def._%28%28quote._~23~25kernel%29._string-normalize-nfd%29%29) "Ç") "Ç") |
> | #t |

> |  |
> | --- |
> | procedure  ([string-normalize-nfkd](#%28def._%28%28quote._~23~25kernel%29._string-normalize-nfkd%29%29) string) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | string : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like
[string-normalize-nfd](#%28def._%28%28quote._~23~25kernel%29._string-normalize-nfd%29%29), but for normalized form KD.

Example:

> |  |
> | --- |
> | > ([equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) ([string-normalize-nfkd](#%28def._%28%28quote._~23~25kernel%29._string-normalize-nfkd%29%29) "ℌ") "H") |
> | #t |

> |  |
> | --- |
> | procedure  ([string-normalize-nfc](#%28def._%28%28quote._~23~25kernel%29._string-normalize-nfc%29%29) string) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | string : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like
[string-normalize-nfd](#%28def._%28%28quote._~23~25kernel%29._string-normalize-nfd%29%29), but for normalized form C.

Example:

> |  |
> | --- |
> | > ([equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) ([string-normalize-nfc](#%28def._%28%28quote._~23~25kernel%29._string-normalize-nfc%29%29) "Ç") "Ç") |
> | #t |

> |  |
> | --- |
> | procedure  ([string-normalize-nfkc](#%28def._%28%28quote._~23~25kernel%29._string-normalize-nfkc%29%29) string) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | string : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like
[string-normalize-nfd](#%28def._%28%28quote._~23~25kernel%29._string-normalize-nfd%29%29), but for normalized form KC.

Example:

> |  |
> | --- |
> | > ([equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) ([string-normalize-nfkc](#%28def._%28%28quote._~23~25kernel%29._string-normalize-nfkc%29%29) "ℋ̧") "Ḩ") |
> | #t |

#### 4.4.4 Locale-Specific String Operations[🔗](#(part._.Locale-.Specific_.String_.Operations) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([string-locale=?](#%28def._%28%28quote._~23~25kernel%29._string-locale~3d~3f%29%29) str1 str2 ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | str1 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str2 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like [string=?](#%28def._%28%28quote._~23~25kernel%29._string~3d~3f%29%29), but the strings are compared in a
locale-specific way, based on the value of [current-locale](encodings.html#%28def._%28%28quote._~23~25kernel%29._current-locale%29%29). See
[Encodings and Locales](encodings.html) for more information on locales.

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([string-locale<?](#%28def._%28%28quote._~23~25kernel%29._string-locale~3c~3f%29%29) str1 str2 ...+) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | str1 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str2 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like [string<?](#%28def._%28%28quote._~23~25kernel%29._string~3c~3f%29%29), but the sort order compares strings in a
locale-specific way, based on the value of [current-locale](encodings.html#%28def._%28%28quote._~23~25kernel%29._current-locale%29%29). In
particular, the sort order may not be simply a lexicographic
extension of character ordering.

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([string-locale>?](#%28def._%28%28quote._~23~25kernel%29._string-locale~3e~3f%29%29) str1 str2 ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | str1 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str2 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like [string>?](#%28def._%28%28quote._~23~25kernel%29._string~3e~3f%29%29), but locale-specific like
[string-locale<?](#%28def._%28%28quote._~23~25kernel%29._string-locale~3c~3f%29%29).

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([string-locale-ci=?](#%28def._%28%28quote._~23~25kernel%29._string-locale-ci~3d~3f%29%29) str1 str2 ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | str1 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str2 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like [string-locale=?](#%28def._%28%28quote._~23~25kernel%29._string-locale~3d~3f%29%29), but strings are compared
using rules that are both locale-specific and case-insensitive
(depending on what “case-insensitive” means for the current
locale).

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([string-locale-ci<?](#%28def._%28%28quote._~23~25kernel%29._string-locale-ci~3c~3f%29%29) str1 str2 ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | str1 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str2 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like [string<?](#%28def._%28%28quote._~23~25kernel%29._string~3c~3f%29%29), but both locale-sensitive and
case-insensitive like [string-locale-ci=?](#%28def._%28%28quote._~23~25kernel%29._string-locale-ci~3d~3f%29%29).

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([string-locale-ci>?](#%28def._%28%28quote._~23~25kernel%29._string-locale-ci~3e~3f%29%29) str1 str2 ...) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | str1 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str2 : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like [string>?](#%28def._%28%28quote._~23~25kernel%29._string~3e~3f%29%29), but both locale-sensitive and
case-insensitive like [string-locale-ci=?](#%28def._%28%28quote._~23~25kernel%29._string-locale-ci~3d~3f%29%29).

Changed in version 7.0.0.13 of package base: Allow one argument, in addition to allowing two or more.

> |  |
> | --- |
> | procedure  ([string-locale-upcase](#%28def._%28%28quote._~23~25kernel%29._string-locale-upcase%29%29) string) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | string : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like
[string-upcase](#%28def._%28%28quote._~23~25kernel%29._string-upcase%29%29), but using locale-specific case-conversion
rules based on the value of [current-locale](encodings.html#%28def._%28%28quote._~23~25kernel%29._current-locale%29%29).

> |  |
> | --- |
> | procedure  ([string-locale-downcase](#%28def._%28%28quote._~23~25kernel%29._string-locale-downcase%29%29) string) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | string : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |

Like
[string-downcase](#%28def._%28%28quote._~23~25kernel%29._string-downcase%29%29), but using locale-specific case-conversion
rules based on the value of [current-locale](encodings.html#%28def._%28%28quote._~23~25kernel%29._current-locale%29%29).

#### 4.4.5 String Grapheme Clusters[🔗](#(part._.String_.Grapheme_.Clusters) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([string-grapheme-span](#%28def._%28%28quote._~23~25kernel%29._string-grapheme-span%29%29) str start [end]) → [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | str : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | start : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | end : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = ([string-length](#%28def._%28%28quote._~23~25kernel%29._string-length%29%29) str) |

Returns the number of characters (i.e., code points) in the string
that form a Unicode grapheme cluster starting at start, assuming
that start is the start of a grapheme cluster and extending no
further than the character before end. The result is 0
if start equals end.

The start and end arguments must be valid indices as
for [substring](#%28def._%28%28quote._~23~25kernel%29._substring%29%29), otherwise the [exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised.

See also char-grapheme-cluster-step.

Examples:

> |  |
> | --- |
> | > ([string-grapheme-span](#%28def._%28%28quote._~23~25kernel%29._string-grapheme-span%29%29) "" 0) |
> | 0 |
> | > ([string-grapheme-span](#%28def._%28%28quote._~23~25kernel%29._string-grapheme-span%29%29) "a" 0) |
> | 1 |
> | > ([string-grapheme-span](#%28def._%28%28quote._~23~25kernel%29._string-grapheme-span%29%29) "ab" 0) |
> | 1 |
> | > ([string-grapheme-span](#%28def._%28%28quote._~23~25kernel%29._string-grapheme-span%29%29) "\r\n" 0) |
> | 2 |
> | > ([string-grapheme-span](#%28def._%28%28quote._~23~25kernel%29._string-grapheme-span%29%29) "\r\nx" 0) |
> | 2 |
> | > ([string-grapheme-span](#%28def._%28%28quote._~23~25kernel%29._string-grapheme-span%29%29) "\r\nx" 2) |
> | 1 |
> | > ([string-grapheme-span](#%28def._%28%28quote._~23~25kernel%29._string-grapheme-span%29%29) "\r\nx" 0 1) |
> | 1 |

Added in version 8.6.0.2 of package base.

> |  |
> | --- |
> | procedure  ([string-grapheme-count](#%28def._%28%28quote._~23~25kernel%29._string-grapheme-count%29%29) str start [end]) |
> | → [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | str : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | start : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | end : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = ([string-length](#%28def._%28%28quote._~23~25kernel%29._string-length%29%29) str) |

Returns the number of grapheme clusters in ([substring](#%28def._%28%28quote._~23~25kernel%29._substring%29%29) str start end).

The start and end arguments must be valid indices as
for [substring](#%28def._%28%28quote._~23~25kernel%29._substring%29%29), otherwise the [exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised.

Examples:

> |  |
> | --- |
> | > ([string-grapheme-count](#%28def._%28%28quote._~23~25kernel%29._string-grapheme-count%29%29) "") |
> | 0 |
> | > ([string-grapheme-count](#%28def._%28%28quote._~23~25kernel%29._string-grapheme-count%29%29) "a") |
> | 1 |
> | > ([string-grapheme-count](#%28def._%28%28quote._~23~25kernel%29._string-grapheme-count%29%29) "ab") |
> | 2 |
> | > ([string-grapheme-count](#%28def._%28%28quote._~23~25kernel%29._string-grapheme-count%29%29) "ab" 0 2) |
> | 2 |
> | > ([string-grapheme-count](#%28def._%28%28quote._~23~25kernel%29._string-grapheme-count%29%29) "ab" 0 1) |
> | 1 |
> | > ([string-grapheme-count](#%28def._%28%28quote._~23~25kernel%29._string-grapheme-count%29%29) "\r\n") |
> | 1 |
> | > ([string-grapheme-count](#%28def._%28%28quote._~23~25kernel%29._string-grapheme-count%29%29) "a\r\nb") |
> | 3 |

Added in version 8.6.0.2 of package base.

#### 4.4.6 Additional String Functions[🔗](#(part._.Additional_.String_.Functions) "Link to here")ℹ

|  |  |
| --- | --- |
| ([require](require.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._require%29%29) [racket/string](#%28mod-path._racket%2Fstring%29)) | package: [base](https://pkgs.racket-lang.org/package/base "Install this package using `raco pkg install base`") |

The bindings documented in this section are provided by the [racket/string](#%28mod-path._racket%2Fstring%29) and [racket](index.html) libraries, but not [racket/base](index.html).

> |  |
> | --- |
> | procedure  ([string-append\*](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-append%2A%29%29) str ... strs) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | strs : ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29)) |

Like [string-append](#%28def._%28%28quote._~23~25kernel%29._string-append%29%29), but the last argument is used as a list
of arguments for [string-append](#%28def._%28%28quote._~23~25kernel%29._string-append%29%29), so ([string-append\*](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-append%2A%29%29) str [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29) strs) is the same as ([apply](procedures.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._apply%29%29) [string-append](#%28def._%28%28quote._~23~25kernel%29._string-append%29%29) str [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29) strs). In other words, the relationship between
[string-append](#%28def._%28%28quote._~23~25kernel%29._string-append%29%29) and [string-append\*](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-append%2A%29%29) is similar to the
one between [list](pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29) and [list\*](pairs.html#%28def._%28%28quote._~23~25kernel%29._list%2A%29%29).

Examples:

> |  |
> | --- |
> | > ([string-append\*](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-append%2A%29%29) "a" "b" '("c" "d")) |
> | "abcd" |
> | |  | | --- | | > ([string-append\*](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-append%2A%29%29) ([cdr](pairs.html#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([append\*](pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._append%2A%29%29) ([map](pairs.html#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (x) ([list](pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29) ", " x)) | | '("Alpha" "Beta" "Gamma"))))) | |
> | "Alpha, Beta, Gamma" |

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([string-join](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-join%29%29) |  | strs |  |  |  |  | |  | [ | sep |  |  |  |  | |  |  | #:before-first before-first |  |  |  |  | |  |  | #:before-last before-last |  |  |  |  | |  |  | #:after-last after-last]) |  | → |  | [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | |
> | strs : ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29)) |
> | sep : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = " " |
> | before-first : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = "" |
> | before-last : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = sep |
> | after-last : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = "" |

Appends the strings in strs, inserting sep between
each pair of strings in strs. before-last,
before-first, and after-last are analogous to the
inputs of [add-between](pairs.html#%28def._%28%28lib._racket%2Flist..rkt%29._add-between%29%29): they specify an alternate separator
between the last two strings, a prefix string, and a suffix string
respectively.

Examples:

> |  |
> | --- |
> | > ([string-join](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-join%29%29) '("one" "two" "three" "four")) |
> | "one two three four" |
> | > ([string-join](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-join%29%29) '("one" "two" "three" "four") ", ") |
> | "one, two, three, four" |
> | > ([string-join](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-join%29%29) '("one" "two" "three" "four") " potato ") |
> | "one potato two potato three potato four" |
> | |  | | --- | | > ([string-join](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-join%29%29) '("x" "y" "z") ", " | | #:before-first "Todo: " | | #:before-last " and " | | #:after-last ".") | |
> | "Todo: x, y and z." |

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([string-normalize-spaces](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-normalize-spaces%29%29) |  | str |  |  |  |  | |  | [ | sep |  |  |  |  | |  |  | space |  |  |  |  | |  |  | #:trim? trim? |  |  |  |  | |  |  | #:repeat? repeat?]) |  | → |  | [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | |
> | str : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | sep : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) [regexp?](regexp.html#%28def._%28%28quote._~23~25kernel%29._regexp~3f%29%29)) = #px"\\s+" |
> | space : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = " " |
> | trim? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) = #t |
> | repeat? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) = #f |

Normalizes spaces in the input str by trimming it (using
[string-trim](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-trim%29%29) and sep) and replacing all whitespace
sequences in the result with space, which defaults to a
single space.

Example:

> |  |
> | --- |
> | > ([string-normalize-spaces](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-normalize-spaces%29%29) "  foo bar  baz \r\n\t") |
> | "foo bar baz" |

The result of ([string-normalize-spaces](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-normalize-spaces%29%29) str sep space) is the same
as ([string-join](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-join%29%29) ([string-split](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-split%29%29) str sep ....) space).

> |  |
> | --- |
> | procedure  ([string-replace](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-replace%29%29) str from to [#:all? all?]) → [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | str : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | from : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) [regexp?](regexp.html#%28def._%28%28quote._~23~25kernel%29._regexp~3f%29%29)) |
> | to : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | all? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) = #t |

Returns str with all occurrences of from replaced
with by to. If from is a string, it is matched
literally (as opposed to being used as a [regular expression](regexp.html#%28tech._regular._expression%29)).

By default, all occurrences are replaced, but only the first match is
replaced if all? is #f.

Example:

> |  |
> | --- |
> | > ([string-replace](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-replace%29%29) "foo bar baz" "bar" "blah") |
> | "foo blah baz" |

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([string-split](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-split%29%29) |  | str |  |  |  |  | |  | [ | sep |  |  |  |  | |  |  | #:trim? trim? |  |  |  |  | |  |  | #:repeat? repeat?]) |  | → |  | ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29)) | |
> | str : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | sep : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) [regexp?](regexp.html#%28def._%28%28quote._~23~25kernel%29._regexp~3f%29%29)) = #px"\\s+" |
> | trim? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) = #t |
> | repeat? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) = #f |

Splits the input str on sep, returning a list of
substrings of str that are separated by sep, defaulting
to splitting the input on whitespaces. The
input is first trimmed using sep (see [string-trim](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-trim%29%29)),
unless trim? is #f. Empty matches are handled in the
same way as for [regexp-split](regexp.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._regexp-split%29%29). As a special case, if
str is the empty string after trimming, the result is
'() instead of '("").

Like [string-trim](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-trim%29%29), provide sep to use a different separator,
and repeat? controls matching repeated sequences.

Examples:

> |  |
> | --- |
> | > ([string-split](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-split%29%29) "  foo bar  baz \r\n\t") |
> | '("foo" "bar" "baz") |
> | > ([string-split](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-split%29%29) "  ") |
> | '() |
> | > ([string-split](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-split%29%29) "  " #:trim? #f) |
> | '("" "") |

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([string-trim](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-trim%29%29) |  | str |  |  |  |  | |  | [ | sep |  |  |  |  | |  |  | #:left? left? |  |  |  |  | |  |  | #:right? right? |  |  |  |  | |  |  | #:repeat? repeat?]) |  | → |  | [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | |
> | str : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | sep : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) [regexp?](regexp.html#%28def._%28%28quote._~23~25kernel%29._regexp~3f%29%29)) = #px"\\s+" |
> | left? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) = #t |
> | right? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) = #t |
> | repeat? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) = #f |

Trims the input str by removing prefix and suffix matching sep,
where sep defaults to matching whitespace. A string sep is matched literally
(as opposed to being used as a [regular expression](regexp.html#%28tech._regular._expression%29)).

Use #:left? #f or #:right? #f to suppress trimming
the corresponding side. When repeat? is #f (the
default), only one match is removed from each side; when
repeat? is true, all initial or trailing matches are
trimmed (which is an alternative to using a [regular expression](regexp.html#%28tech._regular._expression%29)
sep that contains +).

When trimming both left and right ends of the string, both matches are
performed on the original string, as opposed to first trimming on the
left and then trimming on the right. If the left and right matches
overlap, then the trimmed result string is empty.

Examples:

> |  |
> | --- |
> | > ([string-trim](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-trim%29%29) "  foo bar  baz \r\n\t") |
> | "foo bar  baz" |
> | > ([string-trim](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-trim%29%29) "  foo bar  baz \r\n\t" " " #:repeat? #t) |
> | "foo bar  baz \r\n\t" |
> | > ([string-trim](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-trim%29%29) "aaaxaayaa" "aa") |
> | "axaay" |

> |  |
> | --- |
> | procedure  ([non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) x) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | x : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns #t if x is a string and is not empty;
returns #f otherwise.

Added in version 6.3 of package base.

> |  |  |  |  |
> | --- | --- | --- | --- |
> | |  | | --- | | procedure  ([string-find](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-find%29%29) s contained) → ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) #f) | | s : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | | contained : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | |
> | |  | | --- | | procedure  ([string-contains?](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-contains~3f%29%29) s contained) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) | | s : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | | contained : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | |
> | |  | | --- | | procedure  ([string-prefix?](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-prefix~3f%29%29) s prefix) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) | | s : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | | prefix : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | |
> | |  | | --- | | procedure  ([string-suffix?](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-suffix~3f%29%29) s suffix) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) | | s : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | | suffix : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | |

Checks whether s includes at any location, starts with, or ends with
the second argument, respectively. The [string-find](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-find%29%29) function returns the
first position within s where contained is found, if any,
while [string-contains?](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-contains~3f%29%29) reports only whether it was found.

Examples:

> |  |
> | --- |
> | > ([string-prefix?](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-prefix~3f%29%29) "Racket" "R") |
> | #t |
> | > ([string-prefix?](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-prefix~3f%29%29) "Jacket" "R") |
> | #f |
> | > ([string-suffix?](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-suffix~3f%29%29) "Racket" "et") |
> | #t |
> | > ([string-find](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-find%29%29) "Racket" "ack") |
> | 1 |
> | > ([string-contains?](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-contains~3f%29%29) "Racket" "ack") |
> | #t |

Added in version 6.3 of package base.
Changed in version 8.15.0.7: Added [string-find](#%28def._%28%28lib._racket%2Fstring..rkt%29._string-find%29%29).

#### 4.4.7 Converting Values to Strings[🔗](#(part._format) "Link to here")ℹ

|  |  |
| --- | --- |
| ([require](require.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._require%29%29) [racket/format](#%28mod-path._racket%2Fformat%29)) | package: [base](https://pkgs.racket-lang.org/package/base "Install this package using `raco pkg install base`") |

The bindings documented in this section are provided by the [racket/format](#%28mod-path._racket%2Fformat%29) and [racket](index.html) libraries, but not [racket/base](index.html).

The [racket/format](#%28mod-path._racket%2Fformat%29) library provides functions for
converting Racket values to strings. In addition to features like
padding and numeric formatting, the functions have the virtue of being
shorter than [format](Writing.html#%28def._%28%28quote._~23~25kernel%29._format%29%29) (with format string),
[number->string](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._number-~3estring%29%29), or [string-append](#%28def._%28%28quote._~23~25kernel%29._string-append%29%29).

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) |  | v |  |  |  |  | |  |  | ... |  |  |  |  | |  | [ | #:separator separator |  |  |  |  | |  |  | #:width width |  |  |  |  | |  |  | #:max-width max-width |  |  |  |  | |  |  | #:min-width min-width |  |  |  |  | |  |  | #:limit-marker limit-marker |  |  |  |  | |  |  | #:limit-prefix? limit-prefix? |  |  |  |  | |  |  | #:align align |  |  |  |  | |  |  | #:pad-string pad-string |  |  |  |  | |  |  | #:left-pad-string left-pad-string |  |  |  |  | |  |  | #:right-pad-string right-pad-string]) |  | → |  | [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | separator : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = "" |
> | width : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) #f) = #f |
> | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | max-width |  | : |  | ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) +inf.0) | |  |  |  | = |  | ([or](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) width +inf.0) | |
> | min-width : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = ([or](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) width 0) |
> | limit-marker : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = "" |
> | limit-prefix? : [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) = #f |
> | align : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 'left 'center 'right) = 'left |
> | pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = " " |
> | left-pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = pad-string |
> | right-pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = pad-string |

Converts each v to a string in [display](Writing.html#%28def._%28%28quote._~23~25kernel%29._display%29%29) mode—that
is, like ([format](Writing.html#%28def._%28%28quote._~23~25kernel%29._format%29%29) "~a" v)—then concatenates the results
with separator between consecutive items, and then pads or
truncates the string to be at least min-width characters and
at most max-width characters.

Examples:

> |  |
> | --- |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) "north") |
> | "north" |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) 'south) |
> | "south" |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) #"east") |
> | "east" |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) #\w "e" 'st) |
> | "west" |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) ([list](pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29) "red" 'green #"blue")) |
> | "(red green blue)" |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) 17) |
> | "17" |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) #e1e20) |
> | "100000000000000000000" |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) [pi](generic-numbers.html#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29)) |
> | "3.141592653589793" |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) ([expt](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._expt%29%29) 6.1 87)) |
> | "2.1071509386211452e+68" |

The [~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) function is primarily useful for strings, numbers, and other
atomic data. The [~v](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ev%29%29) and [~s](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7es%29%29) functions are better suited to
compound data.

Let s be the concatenated string forms of the vs
plus separators. If s is longer than max-width
characters, it is truncated to exactly max-width
characters. If s is shorter than min-width
characters, it is padded to exactly min-width
characters. Otherwise s is returned unchanged. If
min-width is greater than max-width, an exception is
raised.

If s is longer than max-width characters, it is
truncated and the end of the string is replaced with
limit-marker. If limit-marker is longer than
max-width, an exception is raised.
If limit-prefix? is #t, the beginning of the string
is truncated instead of the end.

Examples:

> |  |
> | --- |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) "abcde" #:max-width 5) |
> | "abcde" |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) "abcde" #:max-width 4) |
> | "abcd" |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) "abcde" #:max-width 4 #:limit-marker "\*") |
> | "abc\*" |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) "abcde" #:max-width 4 #:limit-marker "...") |
> | "a..." |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) "The quick brown fox" #:max-width 15 #:limit-marker "") |
> | "The quick brown" |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) "The quick brown fox" #:max-width 15 #:limit-marker "...") |
> | "The quick br..." |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) "The quick brown fox" #:max-width 15 #:limit-marker "..." #:limit-prefix? #f) |
> | "The quick br..." |

If s is shorter than min-width, it is padded to at
least min-width characters. If align is
'left, then only right padding is added; if align
is 'right, then only left padding is added; and if
align is 'center, then roughly equal amounts of
left padding and right padding are added.

Padding is specified as a non-empty string. Left padding consists of
left-pad-string repeated in its entirety as many times as
possible followed by a prefix of left-pad-string to fill
the remaining space. In contrast, right padding consists of a
suffix of right-pad-string followed by a number of copies
of right-pad-string in its entirety. Thus left padding starts
with the start of left-pad-string and right padding ends with
the end of right-pad-string.

Examples:

> |  |
> | --- |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) "apple" #:min-width 20 #:align 'left) |
> | "apple               " |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) "pear" #:min-width 20 #:align 'left #:right-pad-string " .") |
> | "pear . . . . . . . ." |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) "plum" #:min-width 20 #:align 'right #:left-pad-string ". ") |
> | ". . . . . . . . plum" |
> | |  | | --- | | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) "orange" #:min-width 20 #:align 'center | | #:left-pad-string "- " #:right-pad-string " -") | |
> | "- - - -orange- - - -" |

Use width to set both max-width and min-width
simultaneously, ensuring that the resulting string is exactly
width characters long:

> |  |
> | --- |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) "terse" #:width 6) |
> | "terse " |
> | > ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) "loquacious" #:width 6) |
> | "loquac" |

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([~v](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ev%29%29) |  | v |  |  |  |  | |  |  | ... |  |  |  |  | |  | [ | #:separator separator |  |  |  |  | |  |  | #:width width |  |  |  |  | |  |  | #:max-width max-width |  |  |  |  | |  |  | #:min-width min-width |  |  |  |  | |  |  | #:limit-marker limit-marker |  |  |  |  | |  |  | #:limit-prefix? limit-prefix? |  |  |  |  | |  |  | #:align align |  |  |  |  | |  |  | #:pad-string pad-string |  |  |  |  | |  |  | #:left-pad-string left-pad-string |  |  |  |  | |  |  | #:right-pad-string right-pad-string]) |  | → |  | [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | separator : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = " " |
> | width : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) #f) = #f |
> | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | max-width |  | : |  | ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) +inf.0) | |  |  |  | = |  | ([or](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) width +inf.0) | |
> | min-width : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = ([or](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) width 0) |
> | limit-marker : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = "..." |
> | limit-prefix? : [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) = #f |
> | align : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 'left 'center 'right) = 'left |
> | pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = " " |
> | left-pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = pad-string |
> | right-pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = pad-string |

Like [~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29), but each value is converted like ([format](Writing.html#%28def._%28%28quote._~23~25kernel%29._format%29%29) "~v" v), the default separator is " ", and the default limit
marker is "...".

Examples:

> |  |
> | --- |
> | > ([~v](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ev%29%29) "north") |
> | "\"north\"" |
> | > ([~v](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ev%29%29) 'south) |
> | "'south" |
> | > ([~v](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ev%29%29) #"east") |
> | "#\"east\"" |
> | > ([~v](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ev%29%29) #\w) |
> | "#\\w" |
> | > ([~v](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ev%29%29) ([list](pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29) "red" 'green #"blue")) |
> | "'(\"red\" green #\"blue\")" |

Use [~v](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ev%29%29) to produce text that talks about Racket values.

Example:

> |  |  |  |  |
> | --- | --- | --- | --- |
> | |  | | --- | | > ([let](let.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._let%29%29) ([nums ([for/list](for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%2Flist%29%29) ([i 10]) i)]) | | ([~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29) "The even numbers in " ([~v](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ev%29%29) nums) | | " are " ([~v](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ev%29%29) ([filter](pairs.html#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._filter%29%29) [even?](number-types.html#%28def._%28%28quote._~23~25kernel%29._even~3f%29%29) nums)) ".")) | |
> | "The even numbers in '(0 1 2 3 4 5 6 7 8 9) are '(0 2 4 6 8)." |

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([~s](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7es%29%29) |  | v |  |  |  |  | |  |  | ... |  |  |  |  | |  | [ | #:separator separator |  |  |  |  | |  |  | #:width width |  |  |  |  | |  |  | #:max-width max-width |  |  |  |  | |  |  | #:min-width min-width |  |  |  |  | |  |  | #:limit-marker limit-marker |  |  |  |  | |  |  | #:limit-prefix? limit-prefix? |  |  |  |  | |  |  | #:align align |  |  |  |  | |  |  | #:pad-string pad-string |  |  |  |  | |  |  | #:left-pad-string left-pad-string |  |  |  |  | |  |  | #:right-pad-string right-pad-string]) |  | → |  | [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | separator : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = " " |
> | width : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) #f) = #f |
> | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | max-width |  | : |  | ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) +inf.0) | |  |  |  | = |  | ([or](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) width +inf.0) | |
> | min-width : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = ([or](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) width 0) |
> | limit-marker : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = "..." |
> | limit-prefix? : [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) = #f |
> | align : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 'left 'center 'right) = 'left |
> | pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = " " |
> | left-pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = pad-string |
> | right-pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = pad-string |

Like [~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29), but each value is converted like ([format](Writing.html#%28def._%28%28quote._~23~25kernel%29._format%29%29) "~s" v), the default separator is " ", and the default limit
marker is "...".

Examples:

> |  |
> | --- |
> | > ([~s](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7es%29%29) "north") |
> | "\"north\"" |
> | > ([~s](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7es%29%29) 'south) |
> | "south" |
> | > ([~s](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7es%29%29) #"east") |
> | "#\"east\"" |
> | > ([~s](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7es%29%29) #\w) |
> | "#\\w" |
> | > ([~s](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7es%29%29) ([list](pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29) "red" 'green #"blue")) |
> | "(\"red\" green #\"blue\")" |

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([~e](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ee%29%29) |  | v |  |  |  |  | |  |  | ... |  |  |  |  | |  | [ | #:separator separator |  |  |  |  | |  |  | #:width width |  |  |  |  | |  |  | #:max-width max-width |  |  |  |  | |  |  | #:min-width min-width |  |  |  |  | |  |  | #:limit-marker limit-marker |  |  |  |  | |  |  | #:limit-prefix? limit-prefix? |  |  |  |  | |  |  | #:align align |  |  |  |  | |  |  | #:pad-string pad-string |  |  |  |  | |  |  | #:left-pad-string left-pad-string |  |  |  |  | |  |  | #:right-pad-string right-pad-string]) |  | → |  | [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | separator : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = " " |
> | width : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) #f) = #f |
> | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | max-width |  | : |  | ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) +inf.0) | |  |  |  | = |  | ([or](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) width +inf.0) | |
> | min-width : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = ([or](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) width 0) |
> | limit-marker : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = "..." |
> | limit-prefix? : [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) = #f |
> | align : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 'left 'center 'right) = 'left |
> | pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = " " |
> | left-pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = pad-string |
> | right-pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = pad-string |

Like [~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29), but each value is converted like ([format](Writing.html#%28def._%28%28quote._~23~25kernel%29._format%29%29) "~e" v), the default separator is " ", and the default limit
marker is "...".

Examples:

> |  |
> | --- |
> | > ([~e](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ee%29%29) "north") |
> | "\"north\"" |
> | > ([~e](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ee%29%29) 'south) |
> | "'south" |
> | > ([~e](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ee%29%29) #"east") |
> | "#\"east\"" |
> | > ([~e](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ee%29%29) #\w) |
> | "#\\w" |
> | > ([~e](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ee%29%29) ([list](pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29) "red" 'green #"blue")) |
> | "'(\"red\" green #\"blue\")" |

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) |  | x |  |  |  |  | |  | [ | #:sign sign |  |  |  |  | |  |  | #:base base |  |  |  |  | |  |  | #:precision precision |  |  |  |  | |  |  | #:notation notation |  |  |  |  | |  |  | #:format-exponent format-exponent |  |  |  |  | |  |  | #:min-width min-width |  |  |  |  | |  |  | #:pad-string pad-string |  |  |  |  | |  |  | #:groups groups |  |  |  |  | |  |  | #:group-sep group-sep |  |  |  |  | |  |  | #:decimal-sep decimal-sep]) |  | → |  | [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | |
> | x : [rational?](number-types.html#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29) |
> | |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | |  | sign |  | : |  | |  | | --- | | ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) #f '+ '++ 'parens | | ([let](let.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._let%29%29) ([ind ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) ([list/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._list%2Fc%29%29) [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29)))]) | | ([list/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._list%2Fc%29%29) ind ind ind))) | | |  |  |  | = |  | #f | |
> | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | base |  | : |  | ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) ([integer-in](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._integer-in%29%29) 2 36) ([list/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._list%2Fc%29%29) 'up ([integer-in](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._integer-in%29%29) 2 36))) | |  |  |  | = |  | 10 | |
> | |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | |  | precision |  | : |  | |  | | --- | | ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) | | ([list/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._list%2Fc%29%29) '= [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29))) | |  | = |  | 6 | |
> | |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | |  | notation |  | : |  | |  | | --- | | ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 'positional 'exponential | | ([->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) [rational?](number-types.html#%28def._%28%28quote._~23~25kernel%29._rational~3f%29%29) ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 'positional 'exponential))) | | |  |  |  | = |  | 'positional | |
> | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | format-exponent |  | : |  | ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) #f [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) ([->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29))) | |  |  |  | = |  | #f | |
> | min-width : [exact-positive-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-positive-integer~3f%29%29) = 1 |
> | pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = " " |
> | groups : ([non-empty-listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._non-empty-listof%29%29) [exact-positive-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-positive-integer~3f%29%29)) = '(3) |
> | group-sep : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = "" |
> | decimal-sep : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = "." |

Converts the rational number x to a string in either
positional or exponential notation, depending on
notation. The exactness or inexactness of x does not
affect its formatting.

The optional arguments control number formatting:

* notation — determines whether the number is printed
  in positional or exponential notation. If notation is a
  function, it is applied to x to get the notation to be used.

  Examples:

  > |  |
  > | --- |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 12345) |
  > | "12345" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 12345 #:notation 'exponential) |
  > | "1.2345e+04" |
  > | |  | | --- | | > ([let](let.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._let%29%29) ([pick-notation | | ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (x) | | ([if](if.html#%28form._%28%28quote._~23~25kernel%29._if%29%29) ([or](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) ([<](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3c%29%29) ([abs](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._abs%29%29) x) 0.001) ([>](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3e%29%29) ([abs](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._abs%29%29) x) 1000)) | | 'exponential | | 'positional))]) | | ([for/list](for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%2Flist%29%29) ([i ([in-range](sequences.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._in-range%29%29) 1 5)]) | | ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) ([expt](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._expt%29%29) 17 i) #:notation pick-notation))) | |
  > | '("17" "289" "4.913e+03" "8.3521e+04") |
* precision — controls the number of digits after the
  decimal point (or more accurately, the
  [radix point](https://en.wikipedia.org/wiki/Radix_point)).
  When x is formatted in exponential form, precision
  applies to the significand.

  If precision is a natural number, then up to precision digits are
  displayed, but trailing zeroes are dropped, and if all digits after the decimal
  point are dropped the decimal point is also dropped. If precision is
  ([list](pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29) '= digits), then exactly digits digits after the
  decimal point are used, and the decimal point is never dropped.

  Examples:

  > |  |
  > | --- |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) [pi](generic-numbers.html#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29)) |
  > | "3.141593" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) [pi](generic-numbers.html#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29) #:precision 4) |
  > | "3.1416" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) [pi](generic-numbers.html#%28def._%28%28lib._racket%2Fmath..rkt%29._pi%29%29) #:precision 0) |
  > | "3" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 1.5 #:precision 4) |
  > | "1.5" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 1.5 #:precision '(= 4)) |
  > | "1.5000" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 50 #:precision 2) |
  > | "50" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 50 #:precision '(= 2)) |
  > | "50.00" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 50 #:precision '(= 0)) |
  > | "50." |
* decimal-sep specifies what decimal separator is printed.

  Examples:

  > |  |
  > | --- |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 123.456) |
  > | "123.456" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 123.456 #:decimal-sep ",") |
  > | "123,456" |
* groups controls how digits of the integral part of the number
  are separated into groups.
  Rightmost numbers of groups are used to group rightmost digits of the integral part.
  The leftmost number of groups is used repeatedly to group leftmost digits.
  The group-sep argument specifies which separator to use between digit groups.

  Examples:

  > |  |
  > | --- |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 1234567890 #:groups '(3) #:group-sep ",") |
  > | "1,234,567,890" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 1234567890 #:groups '(3 2) #:group-sep ",") |
  > | "12,345,678,90" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 1234567890 #:groups '(1 3 2) #:group-sep "\_") |
  > | "1\_2\_3\_4\_5\_678\_90" |
* min-width — if x would normally be printed
  with fewer than min-width digits (including the decimal
  point but not including the sign indicator), the digits are left-padded
  using pad-string.

  Examples:

  > |  |
  > | --- |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 17) |
  > | "17" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 17 #:min-width 4) |
  > | "  17" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) -42 #:min-width 4) |
  > | "-  42" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 1.5 #:min-width 4) |
  > | " 1.5" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 1.5 #:precision 4 #:min-width 10) |
  > | "       1.5" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 1.5 #:precision '(= 4) #:min-width 10) |
  > | "    1.5000" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) #e1e10 #:min-width 6) |
  > | "10000000000" |
* pad-string — specifies the string used to pad the
  number to at least min-width characters (not including the
  sign indicator). The padding is placed between the sign and the normal
  digits of x.

  Examples:

  > |  |
  > | --- |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 17 #:min-width 4 #:pad-string "0") |
  > | "0017" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) -42 #:min-width 4 #:pad-string "0") |
  > | "-0042" |
* sign — controls how the sign of the number is
  indicated:

  + If sign is #f (the default), no sign output is
    generated if x is either positive or zero, and a minus sign is
    prefixed if x is negative.

    Example:

    > |  |
    > | --- |
    > | > ([for/list](for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%2Flist%29%29) ([x '(17 0 -42)]) ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) x)) |
    > | '("17" "0" "-42") |
  + If sign is '+, no sign output is generated if
    x is zero, a plus sign is prefixed if x is positive, and a
    minus sign is prefixed if x is negative.

    Example:

    > |  |
    > | --- |
    > | > ([for/list](for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%2Flist%29%29) ([x '(17 0 -42)]) ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) x #:sign '+)) |
    > | '("+17" "0" "-42") |
  + If sign is '++, a plus sign is prefixed if x
    is zero or positive, and a minus sign is prefixed if x is negative.

    Example:

    > |  |
    > | --- |
    > | > ([for/list](for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%2Flist%29%29) ([x '(17 0 -42)]) ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) x #:sign '++)) |
    > | '("+17" "+0" "-42") |
  + If sign is 'parens, no sign output is generated if
    x is zero or positive, and the number is enclosed in parentheses if
    x is negative.

    Example:

    > |  |
    > | --- |
    > | > ([for/list](for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%2Flist%29%29) ([x '(17 0 -42)]) ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) x #:sign 'parens)) |
    > | '("17" "0" "(42)") |
  + If sign is ([list](pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29) pos-ind zero-ind neg-ind), then
    pos-ind, zero-ind, and neg-ind are used to
    indicate positive, zero, and negative numbers, respectively. Each indicator is
    either a string to be used as a prefix or a list containing two strings: a
    prefix and a suffix.

    Example:

    > |  |  |  |
    > | --- | --- | --- |
    > | |  | | --- | | > ([let](let.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._let%29%29) ([sign-table '(("" " up") "an even " ("" " down"))]) | | ([for/list](for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%2Flist%29%29) ([x '(17 0 -42)]) ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) x #:sign sign-table))) | |
    > | '("17 up" "an even 0" "42 down") |

    The default behavior is equivalent to '("" "" "-"); the
    'parens mode is equivalent to '("" "" ("(" ")")).
* base — controls the base that x is formatted in. If
  base is a number greater than 10, then lower-case letters are
  used. If base is ([list](pairs.html#%28def._%28%28quote._~23~25kernel%29._list%29%29) 'up base\*) and base\* is
  greater than 10, then upper-case letters are used.

  Examples:

  > |  |
  > | --- |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 100 #:base 7) |
  > | "202" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 4.5 #:base 2) |
  > | "100.1" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 3735928559 #:base 16) |
  > | "deadbeef" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 3735928559 #:base '(up 16)) |
  > | "DEADBEEF" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 3735928559 #:base '(up 16) #:notation 'exponential) |
  > | "D.EADBEF\*16^+07" |
* format-exponent — determines how the exponent is displayed.

  If format-exponent is a string, the exponent is displayed with an
  explicit sign (as with a sign of '++) and at least two
  digits, separated from the significand by the “exponent marker”
  format-exponent:

  > |  |
  > | --- |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 1234 #:notation 'exponential #:format-exponent "E") |
  > | "1.234E+03" |

  If format-exponent is #f, the “exponent marker” is
  "e" if base is 10 and a string involving
  base otherwise:

  > |  |
  > | --- |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 1234 #:notation 'exponential) |
  > | "1.234e+03" |
  > | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 1234 #:notation 'exponential #:base 8) |
  > | "2.322\*8^+03" |

  If format-exponent is a procedure, it is applied to the exponent and
  the resulting string is appended to the significand:

  > |  |  |  |
  > | --- | --- | --- |
  > | |  | | --- | | > ([~r](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7er%29%29) 1234 #:notation 'exponential | | #:format-exponent ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (e) ([format](Writing.html#%28def._%28%28quote._~23~25kernel%29._format%29%29) "E~a" e))) | |
  > | "1.234E3" |

Changed in version 8.5.0.5 of package base: Added #:groups, #:group-sep and #:decimal-sep.

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([~.a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7e..a%29%29) |  | v |  |  |  |  | |  |  | ... |  |  |  |  | |  | [ | #:separator separator |  |  |  |  | |  |  | #:width width |  |  |  |  | |  |  | #:max-width max-width |  |  |  |  | |  |  | #:min-width min-width |  |  |  |  | |  |  | #:limit-marker limit-marker |  |  |  |  | |  |  | #:limit-prefix? limit-prefix? |  |  |  |  | |  |  | #:align align |  |  |  |  | |  |  | #:pad-string pad-string |  |  |  |  | |  |  | #:left-pad-string left-pad-string |  |  |  |  | |  |  | #:right-pad-string right-pad-string]) |  | → |  | [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | | | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | | separator : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = "" | | width : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) #f) = #f | | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | max-width |  | : |  | ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) +inf.0) | |  |  |  | = |  | ([or](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) width +inf.0) | | | min-width : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = ([or](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) width 0) | | limit-marker : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = "" | | limit-prefix? : [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) = #f | | align : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 'left 'center 'right) = 'left | | pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = " " | | left-pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = pad-string | | right-pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = pad-string | |
> | |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([~.v](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7e..v%29%29) |  | v |  |  |  |  | |  |  | ... |  |  |  |  | |  | [ | #:separator separator |  |  |  |  | |  |  | #:width width |  |  |  |  | |  |  | #:max-width max-width |  |  |  |  | |  |  | #:min-width min-width |  |  |  |  | |  |  | #:limit-marker limit-marker |  |  |  |  | |  |  | #:limit-prefix? limit-prefix? |  |  |  |  | |  |  | #:align align |  |  |  |  | |  |  | #:pad-string pad-string |  |  |  |  | |  |  | #:left-pad-string left-pad-string |  |  |  |  | |  |  | #:right-pad-string right-pad-string]) |  | → |  | [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | | | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | | separator : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = " " | | width : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) #f) = #f | | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | max-width |  | : |  | ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) +inf.0) | |  |  |  | = |  | ([or](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) width +inf.0) | | | min-width : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = ([or](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) width 0) | | limit-marker : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = "..." | | limit-prefix? : [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) = #f | | align : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 'left 'center 'right) = 'left | | pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = " " | | left-pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = pad-string | | right-pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = pad-string | |
> | |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([~.s](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7e..s%29%29) |  | v |  |  |  |  | |  |  | ... |  |  |  |  | |  | [ | #:separator separator |  |  |  |  | |  |  | #:width width |  |  |  |  | |  |  | #:max-width max-width |  |  |  |  | |  |  | #:min-width min-width |  |  |  |  | |  |  | #:limit-marker limit-marker |  |  |  |  | |  |  | #:limit-prefix? limit-prefix? |  |  |  |  | |  |  | #:align align |  |  |  |  | |  |  | #:pad-string pad-string |  |  |  |  | |  |  | #:left-pad-string left-pad-string |  |  |  |  | |  |  | #:right-pad-string right-pad-string]) |  | → |  | [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) | | | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | | separator : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = " " | | width : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) #f) = #f | | |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | |  | max-width |  | : |  | ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) +inf.0) | |  |  |  | = |  | ([or](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) width +inf.0) | | | min-width : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) = ([or](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) width 0) | | limit-marker : [string?](#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) = "..." | | limit-prefix? : [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) = #f | | align : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 'left 'center 'right) = 'left | | pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = " " | | left-pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = pad-string | | right-pad-string : [non-empty-string?](#%28def._%28%28lib._racket%2Fstring..rkt%29._non-empty-string~3f%29%29) = pad-string | |

Like [~a](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ea%29%29), [~v](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7ev%29%29), and [~s](#%28def._%28%28lib._racket%2Fformat..rkt%29._~7es%29%29), but each v is
formatted like ([format](Writing.html#%28def._%28%28quote._~23~25kernel%29._format%29%29) "~.a" v), ([format](Writing.html#%28def._%28%28quote._~23~25kernel%29._format%29%29) "~.v" v),
and ([format](Writing.html#%28def._%28%28quote._~23~25kernel%29._format%29%29) "~.s" v), respectively.

[top](../index.html "up to the documentation top")  contents  [← prev](extflonums.html "backward to \"4.3.5 Extflonums\"")  [up](data.html "up to \"4 Datatypes\"")  [next →](bytestrings.html "forward to \"4.5 Byte Strings\"")