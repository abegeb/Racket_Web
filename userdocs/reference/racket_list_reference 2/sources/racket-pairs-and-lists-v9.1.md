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
| 4.4 | [Strings](strings.html) |
| 4.5 | [Byte Strings](bytestrings.html) |
| 4.6 | [Characters](characters.html) |
| 4.7 | [Symbols](symbols.html) |
| 4.8 | [Regular Expressions](regexp.html) |
| 4.9 | [Keywords](keywords.html) |
| 4.10 | Pairs and Lists |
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
| ► | 4.10 | Pairs and Lists |

|  |  |
| --- | --- |
| 4.10.1 | [Pair Constructors and Selectors](#%28part._.Pair_.Constructors_and_.Selectors%29) |
| 4.10.2 | [List Operations](#%28part._.List_.Operations%29) |
| 4.10.3 | [List Iteration](#%28part._.List_.Iteration%29) |
| 4.10.4 | [More List Iteration](#%28part._.More_.List_.Iteration%29) |
| 4.10.5 | [List Filtering](#%28part._.List_.Filtering%29) |
| 4.10.6 | [List Searching](#%28part._.List_.Searching%29) |
| 4.10.7 | [Pair Accessor Shorthands](#%28part._.Pair_.Accessor_.Shorthands%29) |
| 4.10.8 | [Additional List Functions and Synonyms](#%28part._.Additional_.List_.Functions_and_.Synonyms%29) |
| 4.10.9 | [More List Grouping](#%28part._.More_.List_.Grouping%29) |
| 4.10.10 | [Immutable Cyclic Data](#%28part._.Immutable_.Cyclic_.Data%29) |

On this page:

|  |
| --- |
| 4.10.1 [Pair Constructors and Selectors](#%28part._.Pair_.Constructors_and_.Selectors%29) |
| [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) |
| [null?](#%28def._%28%28quote._~23~25kernel%29._null~3f%29%29) |
| [cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) |
| [car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) |
| [cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) |
| [null](#%28def._%28%28quote._~23~25kernel%29._null%29%29) |
| [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
| [list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) |
| [list\*](#%28def._%28%28quote._~23~25kernel%29._list%2A%29%29) |
| [build-list](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._build-list%29%29) |
| 4.10.2 [List Operations](#%28part._.List_.Operations%29) |
| [length](#%28def._%28%28quote._~23~25kernel%29._length%29%29) |
| [list-ref](#%28def._%28%28quote._~23~25kernel%29._list-ref%29%29) |
| [list-tail](#%28def._%28%28quote._~23~25kernel%29._list-tail%29%29) |
| [append](#%28def._%28%28quote._~23~25kernel%29._append%29%29) |
| [reverse](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._reverse%29%29) |
| 4.10.3 [List Iteration](#%28part._.List_.Iteration%29) |
| [map](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29) |
| [andmap](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._andmap%29%29) |
| [ormap](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._ormap%29%29) |
| [for-each](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._for-each%29%29) |
| [foldl](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldl%29%29) |
| [foldr](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldr%29%29) |
| 4.10.4 [More List Iteration](#%28part._.More_.List_.Iteration%29) |
| [running-foldl](#%28def._%28%28lib._racket%2Flist%2Fiteration..rkt%29._running-foldl%29%29) |
| [running-foldr](#%28def._%28%28lib._racket%2Flist%2Fiteration..rkt%29._running-foldr%29%29) |
| 4.10.5 [List Filtering](#%28part._.List_.Filtering%29) |
| [filter](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._filter%29%29) |
| [remove](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%29%29) |
| [remq](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remq%29%29) |
| [remv](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remv%29%29) |
| [remw](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remw%29%29) |
| [remove\*](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%2A%29%29) |
| [remq\*](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remq%2A%29%29) |
| [remv\*](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remv%2A%29%29) |
| [remw\*](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remw%2A%29%29) |
| [sort](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._sort%29%29) |
| 4.10.6 [List Searching](#%28part._.List_.Searching%29) |
| [member](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29) |
| [memw](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._memw%29%29) |
| [memv](#%28def._%28%28quote._~23~25kernel%29._memv%29%29) |
| [memq](#%28def._%28%28quote._~23~25kernel%29._memq%29%29) |
| [memf](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._memf%29%29) |
| [findf](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._findf%29%29) |
| [assoc](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assoc%29%29) |
| [assw](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assw%29%29) |
| [assv](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assv%29%29) |
| [assq](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assq%29%29) |
| [assf](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assf%29%29) |
| 4.10.7 [Pair Accessor Shorthands](#%28part._.Pair_.Accessor_.Shorthands%29) |
| [caar](#%28def._%28%28quote._~23~25kernel%29._caar%29%29) |
| [cadr](#%28def._%28%28quote._~23~25kernel%29._cadr%29%29) |
| [cdar](#%28def._%28%28quote._~23~25kernel%29._cdar%29%29) |
| [cddr](#%28def._%28%28quote._~23~25kernel%29._cddr%29%29) |
| [caaar](#%28def._%28%28quote._~23~25kernel%29._caaar%29%29) |
| [caadr](#%28def._%28%28quote._~23~25kernel%29._caadr%29%29) |
| [cadar](#%28def._%28%28quote._~23~25kernel%29._cadar%29%29) |
| [caddr](#%28def._%28%28quote._~23~25kernel%29._caddr%29%29) |
| [cdaar](#%28def._%28%28quote._~23~25kernel%29._cdaar%29%29) |
| [cdadr](#%28def._%28%28quote._~23~25kernel%29._cdadr%29%29) |
| [cddar](#%28def._%28%28quote._~23~25kernel%29._cddar%29%29) |
| [cdddr](#%28def._%28%28quote._~23~25kernel%29._cdddr%29%29) |
| [caaaar](#%28def._%28%28quote._~23~25kernel%29._caaaar%29%29) |
| [caaadr](#%28def._%28%28quote._~23~25kernel%29._caaadr%29%29) |
| [caadar](#%28def._%28%28quote._~23~25kernel%29._caadar%29%29) |
| [caaddr](#%28def._%28%28quote._~23~25kernel%29._caaddr%29%29) |
| [cadaar](#%28def._%28%28quote._~23~25kernel%29._cadaar%29%29) |
| [cadadr](#%28def._%28%28quote._~23~25kernel%29._cadadr%29%29) |
| [caddar](#%28def._%28%28quote._~23~25kernel%29._caddar%29%29) |
| [cadddr](#%28def._%28%28quote._~23~25kernel%29._cadddr%29%29) |
| [cdaaar](#%28def._%28%28quote._~23~25kernel%29._cdaaar%29%29) |
| [cdaadr](#%28def._%28%28quote._~23~25kernel%29._cdaadr%29%29) |
| [cdadar](#%28def._%28%28quote._~23~25kernel%29._cdadar%29%29) |
| [cdaddr](#%28def._%28%28quote._~23~25kernel%29._cdaddr%29%29) |
| [cddaar](#%28def._%28%28quote._~23~25kernel%29._cddaar%29%29) |
| [cddadr](#%28def._%28%28quote._~23~25kernel%29._cddadr%29%29) |
| [cdddar](#%28def._%28%28quote._~23~25kernel%29._cdddar%29%29) |
| [cddddr](#%28def._%28%28quote._~23~25kernel%29._cddddr%29%29) |
| 4.10.8 [Additional List Functions and Synonyms](#%28part._.Additional_.List_.Functions_and_.Synonyms%29) |
| [empty](#%28def._%28%28lib._racket%2Flist..rkt%29._empty%29%29) |
| [cons?](#%28def._%28%28lib._racket%2Flist..rkt%29._cons~3f%29%29) |
| [empty?](#%28def._%28%28lib._racket%2Flist..rkt%29._empty~3f%29%29) |
| [first](#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29) |
| [rest](#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29) |
| [second](#%28def._%28%28lib._racket%2Flist..rkt%29._second%29%29) |
| [third](#%28def._%28%28lib._racket%2Flist..rkt%29._third%29%29) |
| [fourth](#%28def._%28%28lib._racket%2Flist..rkt%29._fourth%29%29) |
| [fifth](#%28def._%28%28lib._racket%2Flist..rkt%29._fifth%29%29) |
| [sixth](#%28def._%28%28lib._racket%2Flist..rkt%29._sixth%29%29) |
| [seventh](#%28def._%28%28lib._racket%2Flist..rkt%29._seventh%29%29) |
| [eighth](#%28def._%28%28lib._racket%2Flist..rkt%29._eighth%29%29) |
| [ninth](#%28def._%28%28lib._racket%2Flist..rkt%29._ninth%29%29) |
| [tenth](#%28def._%28%28lib._racket%2Flist..rkt%29._tenth%29%29) |
| [eleventh](#%28def._%28%28lib._racket%2Flist..rkt%29._eleventh%29%29) |
| [twelfth](#%28def._%28%28lib._racket%2Flist..rkt%29._twelfth%29%29) |
| [thirteenth](#%28def._%28%28lib._racket%2Flist..rkt%29._thirteenth%29%29) |
| [fourteenth](#%28def._%28%28lib._racket%2Flist..rkt%29._fourteenth%29%29) |
| [fifteenth](#%28def._%28%28lib._racket%2Flist..rkt%29._fifteenth%29%29) |
| [last](#%28def._%28%28lib._racket%2Flist..rkt%29._last%29%29) |
| [last-pair](#%28def._%28%28lib._racket%2Flist..rkt%29._last-pair%29%29) |
| [make-list](#%28def._%28%28lib._racket%2Flist..rkt%29._make-list%29%29) |
| [list-update](#%28def._%28%28lib._racket%2Flist..rkt%29._list-update%29%29) |
| [list-set](#%28def._%28%28lib._racket%2Flist..rkt%29._list-set%29%29) |
| [index-of](#%28def._%28%28lib._racket%2Flist..rkt%29._index-of%29%29) |
| [index-where](#%28def._%28%28lib._racket%2Flist..rkt%29._index-where%29%29) |
| [indexes-of](#%28def._%28%28lib._racket%2Flist..rkt%29._indexes-of%29%29) |
| [indexes-where](#%28def._%28%28lib._racket%2Flist..rkt%29._indexes-where%29%29) |
| [take](#%28def._%28%28lib._racket%2Flist..rkt%29._take%29%29) |
| [drop](#%28def._%28%28lib._racket%2Flist..rkt%29._drop%29%29) |
| [split-at](#%28def._%28%28lib._racket%2Flist..rkt%29._split-at%29%29) |
| [takef](#%28def._%28%28lib._racket%2Flist..rkt%29._takef%29%29) |
| [dropf](#%28def._%28%28lib._racket%2Flist..rkt%29._dropf%29%29) |
| [splitf-at](#%28def._%28%28lib._racket%2Flist..rkt%29._splitf-at%29%29) |
| [take-right](#%28def._%28%28lib._racket%2Flist..rkt%29._take-right%29%29) |
| [drop-right](#%28def._%28%28lib._racket%2Flist..rkt%29._drop-right%29%29) |
| [split-at-right](#%28def._%28%28lib._racket%2Flist..rkt%29._split-at-right%29%29) |
| [takef-right](#%28def._%28%28lib._racket%2Flist..rkt%29._takef-right%29%29) |
| [dropf-right](#%28def._%28%28lib._racket%2Flist..rkt%29._dropf-right%29%29) |
| [splitf-at-right](#%28def._%28%28lib._racket%2Flist..rkt%29._splitf-at-right%29%29) |
| [list-prefix?](#%28def._%28%28lib._racket%2Flist..rkt%29._list-prefix~3f%29%29) |
| [take-common-prefix](#%28def._%28%28lib._racket%2Flist..rkt%29._take-common-prefix%29%29) |
| [drop-common-prefix](#%28def._%28%28lib._racket%2Flist..rkt%29._drop-common-prefix%29%29) |
| [split-common-prefix](#%28def._%28%28lib._racket%2Flist..rkt%29._split-common-prefix%29%29) |
| [add-between](#%28def._%28%28lib._racket%2Flist..rkt%29._add-between%29%29) |
| [append\*](#%28def._%28%28lib._racket%2Flist..rkt%29._append%2A%29%29) |
| [flatten](#%28def._%28%28lib._racket%2Flist..rkt%29._flatten%29%29) |
| [check-duplicates](#%28def._%28%28lib._racket%2Flist..rkt%29._check-duplicates%29%29) |
| [remove-duplicates](#%28def._%28%28lib._racket%2Flist..rkt%29._remove-duplicates%29%29) |
| [filter-map](#%28def._%28%28lib._racket%2Flist..rkt%29._filter-map%29%29) |
| [count](#%28def._%28%28lib._racket%2Flist..rkt%29._count%29%29) |
| [partition](#%28def._%28%28lib._racket%2Flist..rkt%29._partition%29%29) |
| [range](#%28def._%28%28lib._racket%2Flist..rkt%29._range%29%29) |
| [inclusive-range](#%28def._%28%28lib._racket%2Flist..rkt%29._inclusive-range%29%29) |
| [append-map](#%28def._%28%28lib._racket%2Flist..rkt%29._append-map%29%29) |
| [filter-not](#%28def._%28%28lib._racket%2Flist..rkt%29._filter-not%29%29) |
| [shuffle](#%28def._%28%28lib._racket%2Flist..rkt%29._shuffle%29%29) |
| [combinations](#%28def._%28%28lib._racket%2Flist..rkt%29._combinations%29%29) |
| [in-combinations](#%28def._%28%28lib._racket%2Flist..rkt%29._in-combinations%29%29) |
| [permutations](#%28def._%28%28lib._racket%2Flist..rkt%29._permutations%29%29) |
| [in-permutations](#%28def._%28%28lib._racket%2Flist..rkt%29._in-permutations%29%29) |
| [argmin](#%28def._%28%28lib._racket%2Flist..rkt%29._argmin%29%29) |
| [argmax](#%28def._%28%28lib._racket%2Flist..rkt%29._argmax%29%29) |
| [group-by](#%28def._%28%28lib._racket%2Flist..rkt%29._group-by%29%29) |
| [cartesian-product](#%28def._%28%28lib._racket%2Flist..rkt%29._cartesian-product%29%29) |
| [remf](#%28def._%28%28lib._racket%2Flist..rkt%29._remf%29%29) |
| [remf\*](#%28def._%28%28lib._racket%2Flist..rkt%29._remf%2A%29%29) |
| 4.10.9 [More List Grouping](#%28part._.More_.List_.Grouping%29) |
| [windows](#%28def._%28%28lib._racket%2Flist%2Fgrouping..rkt%29._windows%29%29) |
| [slice-by](#%28def._%28%28lib._racket%2Flist%2Fgrouping..rkt%29._slice-by%29%29) |
| 4.10.10 [Immutable Cyclic Data](#%28part._.Immutable_.Cyclic_.Data%29) |
| [make-reader-graph](#%28def._%28%28quote._~23~25kernel%29._make-reader-graph%29%29) |
| [placeholder?](#%28def._%28%28quote._~23~25kernel%29._placeholder~3f%29%29) |
| [make-placeholder](#%28def._%28%28quote._~23~25kernel%29._make-placeholder%29%29) |
| [placeholder-set!](#%28def._%28%28quote._~23~25kernel%29._placeholder-set%21%29%29) |
| [placeholder-get](#%28def._%28%28quote._~23~25kernel%29._placeholder-get%29%29) |
| [hash-placeholder?](#%28def._%28%28quote._~23~25kernel%29._hash-placeholder~3f%29%29) |
| [make-hash-placeholder](#%28def._%28%28quote._~23~25kernel%29._make-hash-placeholder%29%29) |
| [make-hasheq-placeholder](#%28def._%28%28quote._~23~25kernel%29._make-hasheq-placeholder%29%29) |
| [make-hasheqv-placeholder](#%28def._%28%28quote._~23~25kernel%29._make-hasheqv-placeholder%29%29) |
| [make-hashalw-placeholder](#%28def._%28%28quote._~23~25kernel%29._make-hashalw-placeholder%29%29) |

Racket

[top](../index.html "up to the documentation top")  contents  [← prev](keywords.html "backward to \"4.9 Keywords\"")  [up](data.html "up to \"4 Datatypes\"")  [next ->](mpairs.html "forward to \"4.11 Mutable Pairs and Lists\"")

### 4.10 Pairs and Lists[🔗](#(part._pairs) "Link to here")ℹ

> > > ![+](finger.png)[Pairs and Lists](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=pairs.html&version=9.1) in [The Racket Guide](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=index.html&version=9.1) introduces pairs and lists.

A pair combines exactly two values. The first value is
accessed with the [car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) procedure, and the second value is
accessed with the [cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) procedure. Pairs are not mutable (but
see [Mutable Pairs and Lists](mpairs.html)).

A list is recursively defined: it is either the constant
[null](#%28def._%28%28quote._~23~25kernel%29._null%29%29), or it is a pair whose second value is a list.

A list can be used as a single-valued sequence (see
[Sequences](sequences.html)). The elements of the list serve as elements
of the sequence. See also [in-list](sequences.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._in-list%29%29).

Cyclic data structures can be created using only immutable pairs via
[read](Reading.html#%28def._%28%28quote._~23~25kernel%29._read%29%29) or [make-reader-graph](#%28def._%28%28quote._~23~25kernel%29._make-reader-graph%29%29). If starting with a pair
and using some number of [cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29)s returns to the starting pair,
then the pair is not a list.

See [Reading Pairs and Lists](reader.html#%28part._parse-pair%29)
for information on [read](Reading.html#%28def._%28%28quote._~23~25kernel%29._read%29%29)ing
pairs and lists and [Printing Pairs and Lists](printing.html#%28part._print-pairs%29)
for information on [print](Writing.html#%28def._%28%28quote._~23~25kernel%29._print%29%29)ing pairs and lists.

#### 4.10.1 Pair Constructors and Selectors[🔗](#(part._.Pair_.Constructors_and_.Selectors) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) v) -> [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns #t if v is a pair, #f otherwise.

Examples:

> |  |
> | --- |
> | > ([pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) 1) |
> | #f |
> | > ([pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) ([cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) 1 2)) |
> | #t |
> | > ([pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2)) |
> | #t |
> | > ([pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) '(1 2)) |
> | #t |
> | > ([pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) '()) |
> | #f |

> |  |
> | --- |
> | procedure  ([null?](#%28def._%28%28quote._~23~25kernel%29._null~3f%29%29) v) -> [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns #t if v is the empty list, #f
otherwise.

Examples:

> |  |
> | --- |
> | > ([null?](#%28def._%28%28quote._~23~25kernel%29._null~3f%29%29) 1) |
> | #f |
> | > ([null?](#%28def._%28%28quote._~23~25kernel%29._null~3f%29%29) '(1 2)) |
> | #f |
> | > ([null?](#%28def._%28%28quote._~23~25kernel%29._null~3f%29%29) '()) |
> | #t |
> | > ([null?](#%28def._%28%28quote._~23~25kernel%29._null~3f%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1))) |
> | #t |

> |  |
> | --- |
> | procedure  ([cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) a d) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | a : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | d : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | ([cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) a d) -> [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) |
> | a : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | d : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns a newly allocated pair whose first element is a and
second element is d.
When d is a list, the allocated pair is also a list.

Examples:

> |  |
> | --- |
> | > ([cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) 1 2) |
> | '(1 . 2) |
> | > ([cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) 1 '()) |
> | '(1) |

> |  |
> | --- |
> | procedure  ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) p) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | p : [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) |

Returns the first element of the pair p.

Examples:

> |  |
> | --- |
> | > ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) '(1 2)) |
> | 1 |
> | > ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) '(2 . 3)) |
> | 2 |

> |  |
> | --- |
> | procedure  ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) p) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | p : [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) |

Returns the second element of the pair p.

Examples:

> |  |
> | --- |
> | > ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) '(1 2)) |
> | '(2) |
> | > ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) '(2 . 3)) |
> | 3 |

> |  |
> | --- |
> | value  [null](#%28def._%28%28quote._~23~25kernel%29._null%29%29) : [null?](#%28def._%28%28quote._~23~25kernel%29._null~3f%29%29) |

The empty list.

Examples:

> |  |
> | --- |
> | > [null](#%28def._%28%28quote._~23~25kernel%29._null%29%29) |
> | '() |
> | > '() |
> | '() |
> | > ([eq?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eq~3f%29%29) '() [null](#%28def._%28%28quote._~23~25kernel%29._null%29%29)) |
> | #t |

> |  |
> | --- |
> | procedure  ([list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) v) -> [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns #t if v is a list: either the empty list, or a
pair whose second element is a list. This procedure effectively takes
constant time due to internal caching (so that any necessary traversals
of pairs can in principle count as an extra cost of allocating the
pairs).

Examples:

> |  |
> | --- |
> | > ([list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) '(1 2)) |
> | #t |
> | > ([list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) ([cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) 1 ([cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) 2 '()))) |
> | #t |
> | > ([list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) ([cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) 1 2)) |
> | #f |

> |  |
> | --- |
> | procedure  ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) v ...) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns a newly allocated list containing the vs as its
elements.

Examples:

> |  |
> | --- |
> | > ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 4) |
> | '(1 2 3 4) |
> | > ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 3 4)) |
> | '((1 2) (3 4)) |

> |  |
> | --- |
> | procedure  ([list\*](#%28def._%28%28quote._~23~25kernel%29._list%2A%29%29) v ... tail) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | tail : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | ([list\*](#%28def._%28%28quote._~23~25kernel%29._list%2A%29%29) v ... tail) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | tail : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Like [list](#%28def._%28%28quote._~23~25kernel%29._list%29%29), but the last argument is used as the tail of the
result, instead of the final element. The result is a list only if the
last argument is a list.

Examples:

> |  |
> | --- |
> | > ([list\*](#%28def._%28%28quote._~23~25kernel%29._list%2A%29%29) 1 2 3) |
> | '(1 2 . 3) |
> | > ([list\*](#%28def._%28%28quote._~23~25kernel%29._list%2A%29%29) 1 2 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 3 4)) |
> | '(1 2 3 4) |

> |  |
> | --- |
> | procedure  ([build-list](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._build-list%29%29) n proc) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | n : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | proc : ([exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |

Creates a list of n elements by applying proc to the
integers from 0 to ([sub1](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._sub1%29%29) n) in order. If
lst is the resulting list, then ([list-ref](#%28def._%28%28quote._~23~25kernel%29._list-ref%29%29) lst i) is
the value produced by (proc i).

Examples:

> |  |
> | --- |
> | > ([build-list](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._build-list%29%29) 10 [values](values.html#%28def._%28%28quote._~23~25kernel%29._values%29%29)) |
> | '(0 1 2 3 4 5 6 7 8 9) |
> | > ([build-list](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._build-list%29%29) 5 ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (x) ([\*](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) x x))) |
> | '(0 1 4 9 16) |

#### 4.10.2 List Operations[🔗](#(part._.List_.Operations) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([length](#%28def._%28%28quote._~23~25kernel%29._length%29%29) lst) -> [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns the number of elements in lst. This function takes
time proportional to that length.

Examples:

> |  |
> | --- |
> | > ([length](#%28def._%28%28quote._~23~25kernel%29._length%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 4)) |
> | 4 |
> | > ([length](#%28def._%28%28quote._~23~25kernel%29._length%29%29) '()) |
> | 0 |

> |  |
> | --- |
> | procedure  ([list-ref](#%28def._%28%28quote._~23~25kernel%29._list-ref%29%29) lst pos) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | pos : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | ([list-ref](#%28def._%28%28quote._~23~25kernel%29._list-ref%29%29) lst pos) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) |
> | pos : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |

Returns the element of lst at position pos, where the
list's first element is position 0. If the list has
pos or fewer elements, then the [exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised.

The lst argument need not actually be a list; lst must
merely start with a chain of at least ([add1](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._add1%29%29) pos) pairs.

This function takes time proportional to pos.

Examples:

> |  |
> | --- |
> | > ([list-ref](#%28def._%28%28quote._~23~25kernel%29._list-ref%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 'a 'b 'c) 0) |
> | 'a |
> | > ([list-ref](#%28def._%28%28quote._~23~25kernel%29._list-ref%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 'a 'b 'c) 1) |
> | 'b |
> | > ([list-ref](#%28def._%28%28quote._~23~25kernel%29._list-ref%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 'a 'b 'c) 2) |
> | 'c |
> | > ([list-ref](#%28def._%28%28quote._~23~25kernel%29._list-ref%29%29) ([cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) 1 2) 0) |
> | 1 |
> | > ([list-ref](#%28def._%28%28quote._~23~25kernel%29._list-ref%29%29) ([cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) 1 2) 1) |
> | list-ref: index reaches a non-pair |
> | index: 1 |
> | in: '(1 . 2) |

> |  |
> | --- |
> | procedure  ([list-tail](#%28def._%28%28quote._~23~25kernel%29._list-tail%29%29) lst pos) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | pos : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | ([list-tail](#%28def._%28%28quote._~23~25kernel%29._list-tail%29%29) lst pos) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | pos : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |

Returns the list after the first pos elements of lst.
If the list has fewer than pos elements, then the
[exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised.

The lst argument need not actually be a list; lst
must merely start with a chain of at least pos pairs.

This function takes time proportional to pos.

Examples:

> |  |
> | --- |
> | > ([list-tail](#%28def._%28%28quote._~23~25kernel%29._list-tail%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 4 5) 2) |
> | '(3 4 5) |
> | > ([list-tail](#%28def._%28%28quote._~23~25kernel%29._list-tail%29%29) ([cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) 1 2) 1) |
> | 2 |
> | > ([list-tail](#%28def._%28%28quote._~23~25kernel%29._list-tail%29%29) ([cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) 1 2) 2) |
> | list-tail: index reaches a non-pair |
> | index: 2 |
> | in: '(1 . 2) |
> | > ([list-tail](#%28def._%28%28quote._~23~25kernel%29._list-tail%29%29) 'not-a-pair 0) |
> | 'not-a-pair |

> |  |
> | --- |
> | procedure  ([append](#%28def._%28%28quote._~23~25kernel%29._append%29%29) lst ...) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | ([append](#%28def._%28%28quote._~23~25kernel%29._append%29%29) lst ... v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

When given all list arguments, the result is a list that contains all of
the elements of the given lists in order. The last argument is used
directly in the tail of the result.

The last argument need not be a list, in which case the result is an
"improper list."

This function takes time proportional to the length of all arguments
(added together) except the last argument.

Examples:

> |  |
> | --- |
> | > ([append](#%28def._%28%28quote._~23~25kernel%29._append%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 3 4)) |
> | '(1 2 3 4) |
> | > ([append](#%28def._%28%28quote._~23~25kernel%29._append%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 3 4) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 5 6) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 7 8)) |
> | '(1 2 3 4 5 6 7 8) |

> |  |
> | --- |
> | procedure  ([reverse](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._reverse%29%29) lst) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns a list that has the same elements as lst, but in
reverse order.

This function takes time proportional to the length of lst.

Example:

> |  |
> | --- |
> | > ([reverse](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._reverse%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 4)) |
> | '(4 3 2 1) |

#### 4.10.3 List Iteration[🔗](#(part._.List_.Iteration) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([map](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29) proc lst ...+) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Applies proc to the elements of the lsts from the
first elements to the last. The proc argument must accept the
same number of arguments as the number of supplied lsts, and
all lsts must have the same number of elements. The result is
a list containing each result of proc in order.

Examples:

> |  |  |  |  |
> | --- | --- | --- | --- |
> | |  | | --- | | > ([map](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (number) | | ([+](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) 1 number)) | | '(1 2 3 4)) | |
> | '(2 3 4 5) |
> | |  | | --- | | > ([map](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (number1 number2) | | ([+](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) number1 number2)) | | '(1 2 3 4) | | '(10 100 1000 10000)) | |
> | '(11 102 1003 10004) |

> |  |
> | --- |
> | procedure  ([andmap](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._andmap%29%29) proc lst ...+) -> [any](data-structure-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%29%29) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Similar to [map](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29) in the sense that proc is applied to
each element of lst, but

> > > The [andmap](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._andmap%29%29) function is actually closer to
> > > [foldl](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldl%29%29) than [map](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29), since [andmap](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._andmap%29%29) doesn't
> > > produce a list. Still, ([andmap](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._andmap%29%29) f ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) x y z)) is equivalent
> > > to ([and](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29) (f x) (f y) (f z)) in the same way that
> > > ([map](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29) f ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) x y z)) is equivalent to
> > > ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) (f x) (f y) (f z)).

* the result is #f if any application of proc
  produces #f, in which case proc is not applied
  to later elements of the lsts; and
* the result is that of proc applied to the last elements
  of the lsts; more specifically, the application of
  proc to the last elements in the lsts is in tail
  position with respect to the [andmap](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._andmap%29%29) call.

If the lsts are empty, then #t is returned.

Examples:

> |  |
> | --- |
> | > ([andmap](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._andmap%29%29) [positive?](number-types.html#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29) '(1 2 3)) |
> | #t |
> | > ([andmap](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._andmap%29%29) [positive?](number-types.html#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29) '(1 2 a)) |
> | positive?: contract violation |
> | expected: real? |
> | given: 'a |
> | > ([andmap](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._andmap%29%29) [positive?](number-types.html#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29) '(1 -2 a)) |
> | #f |
> | > ([andmap](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._andmap%29%29) [+](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) '(1 2 3) '(4 5 6)) |
> | 9 |

> |  |
> | --- |
> | procedure  ([ormap](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._ormap%29%29) proc lst ...+) -> [any](data-structure-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%29%29) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Similar to [map](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29) in the sense that proc is applied to
each element of lst, but

> > > To continue the [andmap](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._andmap%29%29) note above,
> > > ([ormap](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._ormap%29%29) f ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) x y z)) is equivalent to
> > > ([or](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._or%29%29) (f x) (f y) (f z)).

* the result is #f if every application of proc
  produces #f; and
* the result is that of the first application of proc
  producing a value other than #f, in which case
  proc is not applied to later elements of the
  lsts; the application of proc to the last
  elements of the lsts is in tail position with respect to
  the [ormap](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._ormap%29%29) call.

If the lsts are empty, then #f is returned.

Examples:

> |  |
> | --- |
> | > ([ormap](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._ormap%29%29) [eq?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eq~3f%29%29) '(a b c) '(a b c)) |
> | #t |
> | > ([ormap](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._ormap%29%29) [positive?](number-types.html#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29) '(1 2 a)) |
> | #t |
> | > ([ormap](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._ormap%29%29) [+](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) '(1 2 3) '(4 5 6)) |
> | 5 |

> |  |
> | --- |
> | procedure  ([for-each](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._for-each%29%29) proc lst ...+) -> [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Similar to [map](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29), but proc is called only for its
effect, and its result (which can be any number of values) is ignored.

Example:

> |  |  |  |  |  |
> | --- | --- | --- | --- | --- |
> | |  | | --- | | > ([for-each](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._for-each%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (arg) | | ([printf](Writing.html#%28def._%28%28quote._~23~25kernel%29._printf%29%29) "Got ~a\n" arg) | | 23) | | '(1 2 3 4)) | |
> | |  | | --- | | Got 1 | | Got 2 | | Got 3 | | Got 4 | |

> |  |
> | --- |
> | procedure  ([foldl](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldl%29%29) proc init lst ...+) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | init : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Like [map](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29), [foldl](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldl%29%29) applies a procedure to the elements of
one or more lists. Whereas [map](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29) combines the return values into
a list, [foldl](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldl%29%29) combines the return values in an arbitrary way
that is determined by proc.

If [foldl](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldl%29%29) is called with n lists, then proc must
take n+1 arguments. The extra argument is the combined return
values so far. The proc is initially invoked with the first
item of each list, and the final argument is init. In
subsequent invocations of proc, the last argument is the return
value from the previous invocation of proc. The input
lsts are traversed from left to right, and the result of the
whole [foldl](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldl%29%29) application is the result of the last application
of proc. If the lsts are empty, the result is
init.

Unlike [foldr](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldr%29%29), [foldl](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldl%29%29) processes the lsts in
constant space (plus the space for each call to proc).

Examples:

> |  |
> | --- |
> | > ([foldl](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldl%29%29) [cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) '() '(1 2 3 4)) |
> | '(4 3 2 1) |
> | > ([foldl](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldl%29%29) [+](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) 0 '(1 2 3 4)) |
> | 10 |
> | |  | | --- | | > ([foldl](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldl%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (a b result) | | ([\*](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) result ([-](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._-%29%29) a b))) | | 1 | | '(1 2 3) | | '(4 5 6)) | |
> | -27 |

> |  |
> | --- |
> | procedure  ([foldr](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldr%29%29) proc init lst ...+) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | init : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Like [foldl](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldl%29%29), but the lists are traversed from right to left.
Unlike [foldl](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldl%29%29), [foldr](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldr%29%29) processes the lsts in
space proportional to the length of lsts (plus the space for
each call to proc).

Examples:

> |  |
> | --- |
> | > ([foldr](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldr%29%29) [cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) '() '(1 2 3 4)) |
> | '(1 2 3 4) |
> | > ([foldr](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldr%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (v l) ([cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) ([add1](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._add1%29%29) v) l)) '() '(1 2 3 4)) |
> | '(2 3 4 5) |

#### 4.10.4 More List Iteration[🔗](#(part._.More_.List_.Iteration) "Link to here")ℹ

|  |  |
| --- | --- |
| ([require](require.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._require%29%29) [racket/list/iteration](#%28mod-path._racket%2Flist%2Fiteration%29)) | |
|  | package: [sequence-tools-lib](https://pkgs.racket-lang.org/package/sequence-tools-lib "Install this package using `raco pkg install sequence-tools-lib`") |

The bindings documented in this section are provided by the [racket/list/iteration](#%28mod-path._racket%2Flist%2Fiteration%29) library, not [racket/base](index.html) or [racket](index.html).

The bindings in this section are provided by the sequence-tools-lib package,
which acts as an extension to the base sequence libraries.

> |  |
> | --- |
> | procedure  ([running-foldl](#%28def._%28%28lib._racket%2Flist%2Fiteration..rkt%29._running-foldl%29%29) proc init lst ...+) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | init : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Like [foldl](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldl%29%29), but produces a list containing all the results of applying
proc as well as the initial accumulator.

Examples:

> |  |
> | --- |
> | > ([running-foldl](#%28def._%28%28lib._racket%2Flist%2Fiteration..rkt%29._running-foldl%29%29) [+](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) 0 '(1 2 3)) |
> | '(0 1 3 6) |
> | > ([running-foldl](#%28def._%28%28lib._racket%2Flist%2Fiteration..rkt%29._running-foldl%29%29) [+](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) 0 '()) |
> | '(0) |
> | |  | | --- | | > ([running-foldl](#%28def._%28%28lib._racket%2Flist%2Fiteration..rkt%29._running-foldl%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (a b acc) | | ([\*](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) acc ([+](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) a b))) | | 1 | | '(1 2) | | '(3 4)) | |
> | '(1 4 24) |

> |  |
> | --- |
> | procedure  ([running-foldr](#%28def._%28%28lib._racket%2Flist%2Fiteration..rkt%29._running-foldr%29%29) proc init lst ...+) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | init : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Like [running-foldl](#%28def._%28%28lib._racket%2Flist%2Fiteration..rkt%29._running-foldl%29%29), but produces the intermediate results from the right
like [foldr](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._foldr%29%29).

Examples:

> |  |
> | --- |
> | > ([running-foldr](#%28def._%28%28lib._racket%2Flist%2Fiteration..rkt%29._running-foldr%29%29) [+](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) 0 '(1 2 3)) |
> | '(6 5 3 0) |
> | > ([running-foldr](#%28def._%28%28lib._racket%2Flist%2Fiteration..rkt%29._running-foldr%29%29) [+](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) 0 '()) |
> | '(0) |
> | |  | | --- | | > ([running-foldr](#%28def._%28%28lib._racket%2Flist%2Fiteration..rkt%29._running-foldr%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (a b acc) | | ([\*](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2A%29%29) acc ([+](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._%2B%29%29) a b))) | | 1 | | '(1 2) | | '(3 4)) | |
> | '(24 6 1) |

#### 4.10.5 List Filtering[🔗](#(part._.List_.Filtering) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([filter](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._filter%29%29) pred lst) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | pred : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns a list with the elements of lst for which pred
produces a true value. The pred procedure is applied to each
element from first to last.

Example:

> |  |
> | --- |
> | > ([filter](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._filter%29%29) [positive?](number-types.html#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29) '(1 -2 3 4 -5)) |
> | '(1 3 4) |

> |  |
> | --- |
> | procedure  ([remove](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%29%29) v lst [proc]) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) = [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) |

Returns a list that is like lst, omitting the first element of
lst that is equal to v using the comparison procedure
proc (which must accept two arguments),
with v as the first argument and an element in lst as the second argument.
If no element in lst is equal to v (according to proc),
lst is returned unchanged.

Examples:

> |  |
> | --- |
> | > ([remove](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%29%29) 2 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 2 4)) |
> | '(1 3 2 4) |
> | > ([remove](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%29%29) '(2) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) '(1) '(2) '(3))) |
> | '((1) (3)) |
> | > ([remove](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%29%29) "2" ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) "1" "2" "3")) |
> | '("1" "3") |
> | > ([remove](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%29%29) #\c ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) #\a #\b #\c)) |
> | '(#\a #\b) |
> | > ([remove](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%29%29) "B" ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) "a" "A" "b" "B") [string-ci=?](strings.html#%28def._%28%28quote._~23~25kernel%29._string-ci~3d~3f%29%29)) |
> | '("a" "A" "B") |
> | > ([remove](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%29%29) 5 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 2 4)) |
> | '(1 2 3 2 4) |

Changed in version 8.2.0.2 of package base: Guaranteed that the output is [eq?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eq~3f%29%29) to lst
if no removal occurs.

> |  |
> | --- |
> | procedure  ([remq](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remq%29%29) v lst) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns ([remove](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%29%29) v lst [eq?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eq~3f%29%29)).

Examples:

> |  |
> | --- |
> | > ([remq](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remq%29%29) 2 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 4 5)) |
> | '(1 3 4 5) |
> | > ([remq](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remq%29%29) '(2) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) '(1) '(2) '(3))) |
> | '((1) (2) (3)) |
> | > ([remq](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remq%29%29) "2" ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) "1" "2" "3")) |
> | '("1" "3") |
> | > ([remq](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remq%29%29) #\c ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) #\a #\b #\c)) |
> | '(#\a #\b) |

> |  |
> | --- |
> | procedure  ([remv](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remv%29%29) v lst) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns ([remove](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%29%29) v lst [eqv?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eqv~3f%29%29)).

Examples:

> |  |
> | --- |
> | > ([remv](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remv%29%29) 2 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 4 5)) |
> | '(1 3 4 5) |
> | > ([remv](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remv%29%29) '(2) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) '(1) '(2) '(3))) |
> | '((1) (2) (3)) |
> | > ([remv](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remv%29%29) "2" ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) "1" "2" "3")) |
> | '("1" "3") |
> | > ([remv](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remv%29%29) #\c ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) #\a #\b #\c)) |
> | '(#\a #\b) |

> |  |
> | --- |
> | procedure  ([remw](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remw%29%29) v lst) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns ([remove](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%29%29) v lst [equal-always?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal-always~3f%29%29)).

Examples:

> |  |
> | --- |
> | > ([remw](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remw%29%29) 2 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 4 5)) |
> | '(1 3 4 5) |
> | > ([remw](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remw%29%29) '(2) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) '(1) '(2) '(3))) |
> | '((1) (3)) |
> | > ([remw](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remw%29%29) "2" ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) "1" "2" "3")) |
> | '("1" "3") |
> | > ([remw](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remw%29%29) #\c ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) #\a #\b #\c)) |
> | '(#\a #\b) |
> | > ([define](define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) b1 ([box](boxes.html#%28def._%28%28quote._~23~25kernel%29._box%29%29) 5)) |
> | > ([define](define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) b2 ([box](boxes.html#%28def._%28%28quote._~23~25kernel%29._box%29%29) 5)) |
> | > ([remw](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remw%29%29) b2 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 0 b1 1 b2 2)) |
> | '(0 #&5 1 2) |

Added in version 8.5.0.3 of package base.

> |  |
> | --- |
> | procedure  ([remove\*](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%2A%29%29) v-lst lst [proc]) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | v-lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) = [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) |

Like [remove](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%29%29), but removes from lst every instance of
every element of v-lst.

Example:

> |  |
> | --- |
> | > ([remove\*](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%2A%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 2 4 5 2)) |
> | '(3 4 5) |

Changed in version 8.2.0.2 of package base: Guaranteed that the output is [eq?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eq~3f%29%29) to lst
if no removal occurs.

> |  |
> | --- |
> | procedure  ([remq\*](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remq%2A%29%29) v-lst lst) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | v-lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns ([remove\*](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%2A%29%29) v-lst lst [eq?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eq~3f%29%29)).

Example:

> |  |
> | --- |
> | > ([remq\*](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remq%2A%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 2 4 5 2)) |
> | '(3 4 5) |

> |  |
> | --- |
> | procedure  ([remv\*](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remv%2A%29%29) v-lst lst) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | v-lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns ([remove\*](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%2A%29%29) v-lst lst [eqv?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eqv~3f%29%29)).

Example:

> |  |
> | --- |
> | > ([remv\*](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remv%2A%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 2 4 5 2)) |
> | '(3 4 5) |

> |  |
> | --- |
> | procedure  ([remw\*](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remw%2A%29%29) v-lst lst) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | v-lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns ([remove\*](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remove%2A%29%29) v-lst lst [equal-always?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal-always~3f%29%29)).

Examples:

> |  |
> | --- |
> | > ([remw\*](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remw%2A%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 2 4 5 2)) |
> | '(3 4 5) |
> | > ([define](define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) b1 ([box](boxes.html#%28def._%28%28quote._~23~25kernel%29._box%29%29) 5)) |
> | > ([define](define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) b2 ([box](boxes.html#%28def._%28%28quote._~23~25kernel%29._box%29%29) 5)) |
> | > ([remw\*](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._remw%2A%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) b2) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 0 b1 1 b2 2 b2 3)) |
> | '(0 #&5 1 2 3) |

Added in version 8.5.0.3 of package base.

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([sort](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._sort%29%29) |  | lst |  |  |  |  | |  |  | less-than? |  |  |  |  | |  | [ | #:key extract-key |  |  |  |  | |  |  | #:cache-keys? cache-keys?]) |  | -> |  | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) | |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | less-than? : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |
> | extract-key : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) #f ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29))) = #f |
> | cache-keys? : [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) = #f |

Returns a list sorted according to the less-than? procedure,
which takes two elements of lst and returns a true value if the
first is less (i.e., should be sorted earlier) than the second.

The sort is stable; if two elements of lst are "equal"
(i.e., less-than? does not return a true value when given the pair in
either order), then the elements preserve their relative order from
lst in the output list. To preserve this guarantee, use
[sort](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._sort%29%29) with a strict comparison functions (e.g., [<](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3c%29%29) or
[string<?](strings.html#%28def._%28%28quote._~23~25kernel%29._string~3c~3f%29%29); not [<=](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3c~3d%29%29) or [string<=?](strings.html#%28def._%28%28quote._~23~25kernel%29._string~3c~3d~3f%29%29)).

> > > Because of the peculiar fact that the IEEE-754 number system
> > > specifies that +nan.0 is neither greater nor less than nor equal to any other
> > > number, sorting lists containing this value may produce a surprising result.

The #:key argument extract-key is used to extract a
key value for comparison from each list element, where #f
is replaced by ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (x) x) That is, the full
comparison procedure is essentially

> |  |
> | --- |
> | ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (x y) |
> | (less-than? (extract-key x) (extract-key y))) |

By default, extract-key is applied to two list elements for
every comparison, but if cache-keys? is true, then the
extract-key function is used exactly once for each list item.
Supply a true value for cache-keys? when extract-key
is an expensive operation; for example, if
[file-or-directory-modify-seconds](Filesystem.html#%28def._%28%28quote._~23~25kernel%29._file-or-directory-modify-seconds%29%29) is used to extract a timestamp
for every file in a list, then cache-keys? should be
#t to minimize file-system calls, but if extract-key
is [car](#%28def._%28%28quote._~23~25kernel%29._car%29%29), then cache-keys? should be #f. As
another example, providing extract-key as
([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (x) ([random](generic-numbers.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._random%29%29))) and #t for cache-keys?
effectively shuffles the list.

Examples:

> |  |
> | --- |
> | > ([sort](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._sort%29%29) '(1 3 4 2) [<](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3c%29%29)) |
> | '(1 2 3 4) |
> | > ([sort](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._sort%29%29) '("aardvark" "dingo" "cow" "bear") [string<?](strings.html#%28def._%28%28quote._~23~25kernel%29._string~3c~3f%29%29)) |
> | '("aardvark" "bear" "cow" "dingo") |
> | |  | | --- | | > ([sort](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._sort%29%29) '(("aardvark") ("dingo") ("cow") ("bear")) | | #:key [car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) [string<?](strings.html#%28def._%28%28quote._~23~25kernel%29._string~3c~3f%29%29)) | |
> | '(("aardvark") ("bear") ("cow") ("dingo")) |

#### 4.10.6 List Searching[🔗](#(part._.List_.Searching) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([member](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29) v lst [is-equal?]) -> ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) #f [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29)) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | is-equal? : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) = [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) |
> | ([member](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29) v lst [is-equal?]) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | is-equal? : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) = [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) |

Locates the first element of lst that is equal to
v according to is-equal?. If such an element exists, the tail of lst
starting with that element is returned. Otherwise, the result is
#f.

The lst argument need not actually be a list; lst
must merely start with a chain of pairs until a matching element is
found. If no matching element is found, then lst must be a
list (and not a cyclic list). The result can be a non-list in the case
that an element is found and the returned tail of lst is a
non-list.

Examples:

> |  |
> | --- |
> | > ([member](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29) 2 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 4)) |
> | '(2 3 4) |
> | > ([member](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29) 9 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 4)) |
> | #f |
> | > ([member](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29) #'x ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) #'x #'y) [free-identifier=?](stxcmp.html#%28def._%28%28quote._~23~25kernel%29._free-identifier~3d~3f%29%29)) |
> | '(#<syntax:eval:576:0 x> #<syntax:eval:576:0 y>) |
> | > ([member](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29) #'a ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) #'x #'y) [free-identifier=?](stxcmp.html#%28def._%28%28quote._~23~25kernel%29._free-identifier~3d~3f%29%29)) |
> | #f |
> | > ([member](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29) 'b '(a b . etc)) |
> | '(b . etc) |
> | > ([member](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29) 'c '(a b . etc)) |
> | member: not a proper list |
> | in: '(a b . etc) |

> |  |
> | --- |
> | procedure  ([memw](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._memw%29%29) v lst) -> ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) #f [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29)) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | ([memw](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._memw%29%29) v lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Like [member](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29), but finds an element using [equal-always?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal-always~3f%29%29).

Examples:

> |  |
> | --- |
> | > ([memw](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._memw%29%29) 2 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 4)) |
> | '(2 3 4) |
> | > ([memw](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._memw%29%29) 9 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 4)) |
> | #f |
> | > ([define](define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) b1 ([box](boxes.html#%28def._%28%28quote._~23~25kernel%29._box%29%29) 5)) |
> | > ([define](define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) b2 ([box](boxes.html#%28def._%28%28quote._~23~25kernel%29._box%29%29) 5)) |
> | > ([memw](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._memw%29%29) b2 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 0 b1 1 b2 2)) |
> | '(#&5 2) |

Added in version 8.5.0.3 of package base.

> |  |
> | --- |
> | procedure  ([memv](#%28def._%28%28quote._~23~25kernel%29._memv%29%29) v lst) -> ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) #f [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29)) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | ([memv](#%28def._%28%28quote._~23~25kernel%29._memv%29%29) v lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Like [member](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29), but finds an element using [eqv?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eqv~3f%29%29).

Examples:

> |  |
> | --- |
> | > ([memv](#%28def._%28%28quote._~23~25kernel%29._memv%29%29) 2 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 4)) |
> | '(2 3 4) |
> | > ([memv](#%28def._%28%28quote._~23~25kernel%29._memv%29%29) 9 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 4)) |
> | #f |

> |  |
> | --- |
> | procedure  ([memq](#%28def._%28%28quote._~23~25kernel%29._memq%29%29) v lst) -> ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) #f [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29)) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | ([memq](#%28def._%28%28quote._~23~25kernel%29._memq%29%29) v lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Like [member](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29), but finds an element using [eq?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eq~3f%29%29).

Examples:

> |  |
> | --- |
> | > ([memq](#%28def._%28%28quote._~23~25kernel%29._memq%29%29) 2 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 4)) |
> | '(2 3 4) |
> | > ([memq](#%28def._%28%28quote._~23~25kernel%29._memq%29%29) 9 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2 3 4)) |
> | #f |

> |  |
> | --- |
> | procedure  ([memf](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._memf%29%29) proc lst) -> ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) #f [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29)) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | ([memf](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._memf%29%29) proc lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Like [member](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29), but finds an element using the predicate
proc; an element is found when proc applied to the
element returns a true value.

Example:

> |  |  |  |  |
> | --- | --- | --- | --- |
> | |  | | --- | | > ([memf](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._memf%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (arg) | | ([>](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3e%29%29) arg 9)) | | '(7 8 9 10 11)) | |
> | '(10 11) |

> |  |
> | --- |
> | procedure  ([findf](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._findf%29%29) proc lst) -> ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) #f [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | ([findf](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._findf%29%29) proc lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Like [memf](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._memf%29%29), but returns the element or #f instead of a
tail of lst or #f.

Notably, if #f is an element of lst,
then the result of #f is ambiguous:
it may indicate that no element satisfies proc,
or may indicate that the element #f satisfies proc.

Example:

> |  |  |  |  |
> | --- | --- | --- | --- |
> | |  | | --- | | > ([findf](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._findf%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (arg) | | ([>](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3e%29%29) arg 9)) | | '(7 8 9 10 11)) | |
> | 10 |

> |  |
> | --- |
> | procedure  ([assoc](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assoc%29%29) v lst [is-equal?]) -> ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) #f) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)) |
> | is-equal? : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) = [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) |
> | ([assoc](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assoc%29%29) v lst [is-equal?]) -> [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : ([list\*of](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._list%2Aof%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) ([not/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._not%2Fc%29%29) '())) |
> | is-equal? : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) = [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) |

Locates the first element of lst whose [car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) is equal to
v according to is-equal?. If such an element exists,
the pair (i.e., an element of lst) is returned. Otherwise, the
result is #f.

The lst argument need not actually be a list of pairs;
lst must merely start with a chain of pairs contains pairs
until a matching element is found. If no matching element is found,
then lst must be a list of pairs (and not a cyclic list).

Examples:

> |  |
> | --- |
> | > ([assoc](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assoc%29%29) 3 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 3 4) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 5 6))) |
> | '(3 4) |
> | > ([assoc](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assoc%29%29) 9 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 3 4) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 5 6))) |
> | #f |
> | |  | | --- | | > ([assoc](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assoc%29%29) 3.5 | | ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 3 4) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 5 6)) | | ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (a b) ([<](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3c%29%29) ([abs](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._abs%29%29) ([-](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._-%29%29) a b)) 1))) | |
> | '(3 4) |

> |  |
> | --- |
> | procedure  ([assw](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assw%29%29) v lst) -> ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) #f) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)) |
> | ([assw](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assw%29%29) v lst) -> [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : ([list\*of](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._list%2Aof%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) ([not/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._not%2Fc%29%29) '())) |

Like [assoc](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assoc%29%29), but finds an element using [equal-always?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal-always~3f%29%29).

Examples:

> |  |
> | --- |
> | > ([assw](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assw%29%29) 3 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 3 4) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 5 6))) |
> | '(3 4) |
> | > ([define](define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) b1 ([box](boxes.html#%28def._%28%28quote._~23~25kernel%29._box%29%29) 0)) |
> | > ([define](define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) b2 ([box](boxes.html#%28def._%28%28quote._~23~25kernel%29._box%29%29) 0)) |
> | > ([assw](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assw%29%29) b2 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) ([cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) b1 1) ([cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) b2 2))) |
> | '(#&0 . 2) |

Added in version 8.5.0.3 of package base.

> |  |
> | --- |
> | procedure  ([assv](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assv%29%29) v lst) -> ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) #f) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)) |
> | ([assv](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assv%29%29) v lst) -> [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : ([list\*of](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._list%2Aof%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) ([not/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._not%2Fc%29%29) '())) |

Like [assoc](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assoc%29%29), but finds an element using [eqv?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eqv~3f%29%29).

Example:

> |  |
> | --- |
> | > ([assv](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assv%29%29) 3 ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 3 4) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 5 6))) |
> | '(3 4) |

> |  |
> | --- |
> | procedure  ([assq](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assq%29%29) v lst) -> ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) #f) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)) |
> | ([assq](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assq%29%29) v lst) -> [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : ([list\*of](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._list%2Aof%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) ([not/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._not%2Fc%29%29) '())) |

Like [assoc](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assoc%29%29), but finds an element using [eq?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eq~3f%29%29).

Example:

> |  |
> | --- |
> | > ([assq](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assq%29%29) 'c ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 'a 'b) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 'c 'd) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 'e 'f))) |
> | '(c d) |

> |  |
> | --- |
> | procedure  ([assf](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assf%29%29) proc lst) -> ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) #f) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | lst : ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)) |
> | ([assf](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assf%29%29) proc lst) -> [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | lst : ([list\*of](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._list%2Aof%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) ([not/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._not%2Fc%29%29) '())) |

Like [assoc](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assoc%29%29), but finds an element using the predicate
proc; an element is found when proc applied to the
[car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) of an lst element returns a true value.

Example:

> |  |  |  |  |
> | --- | --- | --- | --- |
> | |  | | --- | | > ([assf](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._assf%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (arg) | | ([>](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3e%29%29) arg 2)) | | ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 1 2) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 3 4) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) 5 6))) | |
> | '(3 4) |

#### 4.10.7 Pair Accessor Shorthands[🔗](#(part._.Pair_.Accessor_.Shorthands) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([caar](#%28def._%28%28quote._~23~25kernel%29._caar%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |

Returns ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) v)).

Example:

> |  |
> | --- |
> | > ([caar](#%28def._%28%28quote._~23~25kernel%29._caar%29%29) '((1 2) 3 4)) |
> | 1 |

> |  |
> | --- |
> | procedure  ([cadr](#%28def._%28%28quote._~23~25kernel%29._cadr%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)) |

Returns ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) v)).

Example:

> |  |
> | --- |
> | > ([cadr](#%28def._%28%28quote._~23~25kernel%29._cadr%29%29) '((1 2) 3 4)) |
> | 3 |

> |  |
> | --- |
> | procedure  ([cdar](#%28def._%28%28quote._~23~25kernel%29._cdar%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |

Returns ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) v)).

Example:

> |  |
> | --- |
> | > ([cdar](#%28def._%28%28quote._~23~25kernel%29._cdar%29%29) '((7 6 5 4 3 2 1) 8 9)) |
> | '(6 5 4 3 2 1) |

> |  |
> | --- |
> | procedure  ([cddr](#%28def._%28%28quote._~23~25kernel%29._cddr%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)) |

Returns ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) v)).

Example:

> |  |
> | --- |
> | > ([cddr](#%28def._%28%28quote._~23~25kernel%29._cddr%29%29) '(2 1)) |
> | '() |

> |  |
> | --- |
> | procedure  ([caaar](#%28def._%28%28quote._~23~25kernel%29._caaar%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |

Returns ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) v))).

Example:

> |  |
> | --- |
> | > ([caaar](#%28def._%28%28quote._~23~25kernel%29._caaar%29%29) '(((6 5 4 3 2 1) 7) 8 9)) |
> | 6 |

> |  |
> | --- |
> | procedure  ([caadr](#%28def._%28%28quote._~23~25kernel%29._caadr%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29))) |

Returns ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) v))).

Example:

> |  |
> | --- |
> | > ([caadr](#%28def._%28%28quote._~23~25kernel%29._caadr%29%29) '(9 (7 6 5 4 3 2 1) 8)) |
> | 7 |

> |  |
> | --- |
> | procedure  ([cadar](#%28def._%28%28quote._~23~25kernel%29._cadar%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |

Returns ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) v))).

Example:

> |  |
> | --- |
> | > ([cadar](#%28def._%28%28quote._~23~25kernel%29._cadar%29%29) '((7 6 5 4 3 2 1) 8 9)) |
> | 6 |

> |  |
> | --- |
> | procedure  ([caddr](#%28def._%28%28quote._~23~25kernel%29._caddr%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29))) |

Returns ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) v))).

Example:

> |  |
> | --- |
> | > ([caddr](#%28def._%28%28quote._~23~25kernel%29._caddr%29%29) '(3 2 1)) |
> | 1 |

> |  |
> | --- |
> | procedure  ([cdaar](#%28def._%28%28quote._~23~25kernel%29._cdaar%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |

Returns ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) v))).

Example:

> |  |
> | --- |
> | > ([cdaar](#%28def._%28%28quote._~23~25kernel%29._cdaar%29%29) '(((6 5 4 3 2 1) 7) 8 9)) |
> | '(5 4 3 2 1) |

> |  |
> | --- |
> | procedure  ([cdadr](#%28def._%28%28quote._~23~25kernel%29._cdadr%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29))) |

Returns ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) v))).

Example:

> |  |
> | --- |
> | > ([cdadr](#%28def._%28%28quote._~23~25kernel%29._cdadr%29%29) '(9 (7 6 5 4 3 2 1) 8)) |
> | '(6 5 4 3 2 1) |

> |  |
> | --- |
> | procedure  ([cddar](#%28def._%28%28quote._~23~25kernel%29._cddar%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |

Returns ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) v))).

Example:

> |  |
> | --- |
> | > ([cddar](#%28def._%28%28quote._~23~25kernel%29._cddar%29%29) '((7 6 5 4 3 2 1) 8 9)) |
> | '(5 4 3 2 1) |

> |  |
> | --- |
> | procedure  ([cdddr](#%28def._%28%28quote._~23~25kernel%29._cdddr%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29))) |

Returns ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) v))).

Example:

> |  |
> | --- |
> | > ([cdddr](#%28def._%28%28quote._~23~25kernel%29._cdddr%29%29) '(3 2 1)) |
> | '() |

> |  |
> | --- |
> | procedure  ([caaaar](#%28def._%28%28quote._~23~25kernel%29._caaaar%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |

Returns ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) v)))).

Example:

> |  |
> | --- |
> | > ([caaaar](#%28def._%28%28quote._~23~25kernel%29._caaaar%29%29) '((((5 4 3 2 1) 6) 7) 8 9)) |
> | 5 |

> |  |
> | --- |
> | procedure  ([caaadr](#%28def._%28%28quote._~23~25kernel%29._caaadr%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29))) |

Returns ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) v)))).

Example:

> |  |
> | --- |
> | > ([caaadr](#%28def._%28%28quote._~23~25kernel%29._caaadr%29%29) '(9 ((6 5 4 3 2 1) 7) 8)) |
> | 6 |

> |  |
> | --- |
> | procedure  ([caadar](#%28def._%28%28quote._~23~25kernel%29._caadar%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29))) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |

Returns ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) v)))).

Example:

> |  |
> | --- |
> | > ([caadar](#%28def._%28%28quote._~23~25kernel%29._caadar%29%29) '((7 (5 4 3 2 1) 6) 8 9)) |
> | 5 |

> |  |
> | --- |
> | procedure  ([caaddr](#%28def._%28%28quote._~23~25kernel%29._caaddr%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)))) |

Returns ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) v)))).

Example:

> |  |
> | --- |
> | > ([caaddr](#%28def._%28%28quote._~23~25kernel%29._caaddr%29%29) '(9 8 (6 5 4 3 2 1) 7)) |
> | 6 |

> |  |
> | --- |
> | procedure  ([cadaar](#%28def._%28%28quote._~23~25kernel%29._cadaar%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |

Returns ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) v)))).

Example:

> |  |
> | --- |
> | > ([cadaar](#%28def._%28%28quote._~23~25kernel%29._cadaar%29%29) '(((6 5 4 3 2 1) 7) 8 9)) |
> | 5 |

> |  |
> | --- |
> | procedure  ([cadadr](#%28def._%28%28quote._~23~25kernel%29._cadadr%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29))) |

Returns ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) v)))).

Example:

> |  |
> | --- |
> | > ([cadadr](#%28def._%28%28quote._~23~25kernel%29._cadadr%29%29) '(9 (7 6 5 4 3 2 1) 8)) |
> | 6 |

> |  |
> | --- |
> | procedure  ([caddar](#%28def._%28%28quote._~23~25kernel%29._caddar%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29))) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |

Returns ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) v)))).

Example:

> |  |
> | --- |
> | > ([caddar](#%28def._%28%28quote._~23~25kernel%29._caddar%29%29) '((7 6 5 4 3 2 1) 8 9)) |
> | 5 |

> |  |
> | --- |
> | procedure  ([cadddr](#%28def._%28%28quote._~23~25kernel%29._cadddr%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)))) |

Returns ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) v)))).

Example:

> |  |
> | --- |
> | > ([cadddr](#%28def._%28%28quote._~23~25kernel%29._cadddr%29%29) '(4 3 2 1)) |
> | 1 |

> |  |
> | --- |
> | procedure  ([cdaaar](#%28def._%28%28quote._~23~25kernel%29._cdaaar%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |

Returns ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) v)))).

Example:

> |  |
> | --- |
> | > ([cdaaar](#%28def._%28%28quote._~23~25kernel%29._cdaaar%29%29) '((((5 4 3 2 1) 6) 7) 8 9)) |
> | '(4 3 2 1) |

> |  |
> | --- |
> | procedure  ([cdaadr](#%28def._%28%28quote._~23~25kernel%29._cdaadr%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29))) |

Returns ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) v)))).

Example:

> |  |
> | --- |
> | > ([cdaadr](#%28def._%28%28quote._~23~25kernel%29._cdaadr%29%29) '(9 ((6 5 4 3 2 1) 7) 8)) |
> | '(5 4 3 2 1) |

> |  |
> | --- |
> | procedure  ([cdadar](#%28def._%28%28quote._~23~25kernel%29._cdadar%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29))) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |

Returns ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) v)))).

Example:

> |  |
> | --- |
> | > ([cdadar](#%28def._%28%28quote._~23~25kernel%29._cdadar%29%29) '((7 (5 4 3 2 1) 6) 8 9)) |
> | '(4 3 2 1) |

> |  |
> | --- |
> | procedure  ([cdaddr](#%28def._%28%28quote._~23~25kernel%29._cdaddr%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)))) |

Returns ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) v)))).

Example:

> |  |
> | --- |
> | > ([cdaddr](#%28def._%28%28quote._~23~25kernel%29._cdaddr%29%29) '(9 8 (6 5 4 3 2 1) 7)) |
> | '(5 4 3 2 1) |

> |  |
> | --- |
> | procedure  ([cddaar](#%28def._%28%28quote._~23~25kernel%29._cddaar%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |

Returns ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) v)))).

Example:

> |  |
> | --- |
> | > ([cddaar](#%28def._%28%28quote._~23~25kernel%29._cddaar%29%29) '(((6 5 4 3 2 1) 7) 8 9)) |
> | '(4 3 2 1) |

> |  |
> | --- |
> | procedure  ([cddadr](#%28def._%28%28quote._~23~25kernel%29._cddadr%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29))) |

Returns ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) v)))).

Example:

> |  |
> | --- |
> | > ([cddadr](#%28def._%28%28quote._~23~25kernel%29._cddadr%29%29) '(9 (7 6 5 4 3 2 1) 8)) |
> | '(5 4 3 2 1) |

> |  |
> | --- |
> | procedure  ([cdddar](#%28def._%28%28quote._~23~25kernel%29._cdddar%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29))) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |

Returns ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) v)))).

Example:

> |  |
> | --- |
> | > ([cdddar](#%28def._%28%28quote._~23~25kernel%29._cdddar%29%29) '((7 6 5 4 3 2 1) 8 9)) |
> | '(4 3 2 1) |

> |  |
> | --- |
> | procedure  ([cddddr](#%28def._%28%28quote._~23~25kernel%29._cddddr%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)))) |

Returns ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) v)))).

Example:

> |  |
> | --- |
> | > ([cddddr](#%28def._%28%28quote._~23~25kernel%29._cddddr%29%29) '(4 3 2 1)) |
> | '() |

#### 4.10.8 Additional List Functions and Synonyms[🔗](#(part._.Additional_.List_.Functions_and_.Synonyms) "Link to here")ℹ

|  |  |
| --- | --- |
| ([require](require.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._require%29%29) [racket/list](#%28mod-path._racket%2Flist%29)) | package: [base](https://pkgs.racket-lang.org/package/base "Install this package using `raco pkg install base`") |

The bindings documented in this section are provided by the [racket/list](#%28mod-path._racket%2Flist%29) and [racket](index.html) libraries, but not [racket/base](index.html).

> |  |
> | --- |
> | value  [empty](#%28def._%28%28lib._racket%2Flist..rkt%29._empty%29%29) : [null?](#%28def._%28%28quote._~23~25kernel%29._null~3f%29%29) |

The empty list.

Examples:

> |  |
> | --- |
> | > [empty](#%28def._%28%28lib._racket%2Flist..rkt%29._empty%29%29) |
> | '() |
> | > ([eq?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eq~3f%29%29) [empty](#%28def._%28%28lib._racket%2Flist..rkt%29._empty%29%29) [null](#%28def._%28%28quote._~23~25kernel%29._null%29%29)) |
> | #t |

> |  |
> | --- |
> | procedure  ([cons?](#%28def._%28%28lib._racket%2Flist..rkt%29._cons~3f%29%29) v) -> [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

The same as ([pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) v).

Example:

> |  |
> | --- |
> | > ([cons?](#%28def._%28%28lib._racket%2Flist..rkt%29._cons~3f%29%29) '(1 2)) |
> | #t |

> |  |
> | --- |
> | procedure  ([empty?](#%28def._%28%28lib._racket%2Flist..rkt%29._empty~3f%29%29) v) -> [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

The same as ([null?](#%28def._%28%28quote._~23~25kernel%29._null~3f%29%29) v).

Examples:

> |  |
> | --- |
> | > ([empty?](#%28def._%28%28lib._racket%2Flist..rkt%29._empty~3f%29%29) '(1 2)) |
> | #f |
> | > ([empty?](#%28def._%28%28lib._racket%2Flist..rkt%29._empty~3f%29%29) '()) |
> | #t |

> |  |
> | --- |
> | procedure  ([first](#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29) lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

The same as ([car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) lst), but only for lists (that are not empty).

Example:

> |  |
> | --- |
> | > ([first](#%28def._%28%28lib._racket%2Flist..rkt%29._first%29%29) '(1 2 3 4 5 6 7 8 9 10 11 12 13 14 15)) |
> | 1 |

> |  |
> | --- |
> | procedure  ([rest](#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29) lst) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

The same as ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) lst), but only for lists (that are not empty).

Example:

> |  |
> | --- |
> | > ([rest](#%28def._%28%28lib._racket%2Flist..rkt%29._rest%29%29) '(1 2 3 4 5 6 7 8 9 10 11 12 13 14 15)) |
> | '(2 3 4 5 6 7 8 9 10 11 12 13 14 15) |

> |  |
> | --- |
> | procedure  ([second](#%28def._%28%28lib._racket%2Flist..rkt%29._second%29%29) lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns the second element of the list.

Example:

> |  |
> | --- |
> | > ([second](#%28def._%28%28lib._racket%2Flist..rkt%29._second%29%29) '(1 2 3 4 5 6 7 8 9 10 11 12 13 14 15)) |
> | 2 |

> |  |
> | --- |
> | procedure  ([third](#%28def._%28%28lib._racket%2Flist..rkt%29._third%29%29) lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns the third element of the list.

Example:

> |  |
> | --- |
> | > ([third](#%28def._%28%28lib._racket%2Flist..rkt%29._third%29%29) '(1 2 3 4 5 6 7 8 9 10 11 12 13 14 15)) |
> | 3 |

> |  |
> | --- |
> | procedure  ([fourth](#%28def._%28%28lib._racket%2Flist..rkt%29._fourth%29%29) lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns the fourth element of the list.

Example:

> |  |
> | --- |
> | > ([fourth](#%28def._%28%28lib._racket%2Flist..rkt%29._fourth%29%29) '(1 2 3 4 5 6 7 8 9 10 11 12 13 14 15)) |
> | 4 |

> |  |
> | --- |
> | procedure  ([fifth](#%28def._%28%28lib._racket%2Flist..rkt%29._fifth%29%29) lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns the fifth element of the list.

Example:

> |  |
> | --- |
> | > ([fifth](#%28def._%28%28lib._racket%2Flist..rkt%29._fifth%29%29) '(1 2 3 4 5 6 7 8 9 10 11 12 13 14 15)) |
> | 5 |

> |  |
> | --- |
> | procedure  ([sixth](#%28def._%28%28lib._racket%2Flist..rkt%29._sixth%29%29) lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns the sixth element of the list.

Example:

> |  |
> | --- |
> | > ([sixth](#%28def._%28%28lib._racket%2Flist..rkt%29._sixth%29%29) '(1 2 3 4 5 6 7 8 9 10 11 12 13 14 15)) |
> | 6 |

> |  |
> | --- |
> | procedure  ([seventh](#%28def._%28%28lib._racket%2Flist..rkt%29._seventh%29%29) lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns the seventh element of the list.

Example:

> |  |
> | --- |
> | > ([seventh](#%28def._%28%28lib._racket%2Flist..rkt%29._seventh%29%29) '(1 2 3 4 5 6 7 8 9 10 11 12 13 14 15)) |
> | 7 |

> |  |
> | --- |
> | procedure  ([eighth](#%28def._%28%28lib._racket%2Flist..rkt%29._eighth%29%29) lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns the eighth element of the list.

Example:

> |  |
> | --- |
> | > ([eighth](#%28def._%28%28lib._racket%2Flist..rkt%29._eighth%29%29) '(1 2 3 4 5 6 7 8 9 10 11 12 13 14 15)) |
> | 8 |

> |  |
> | --- |
> | procedure  ([ninth](#%28def._%28%28lib._racket%2Flist..rkt%29._ninth%29%29) lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns the ninth element of the list.

Example:

> |  |
> | --- |
> | > ([ninth](#%28def._%28%28lib._racket%2Flist..rkt%29._ninth%29%29) '(1 2 3 4 5 6 7 8 9 10 11 12 13 14 15)) |
> | 9 |

> |  |
> | --- |
> | procedure  ([tenth](#%28def._%28%28lib._racket%2Flist..rkt%29._tenth%29%29) lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns the tenth element of the list.

Example:

> |  |
> | --- |
> | > ([tenth](#%28def._%28%28lib._racket%2Flist..rkt%29._tenth%29%29) '(1 2 3 4 5 6 7 8 9 10 11 12 13 14 15)) |
> | 10 |

> |  |
> | --- |
> | procedure  ([eleventh](#%28def._%28%28lib._racket%2Flist..rkt%29._eleventh%29%29) lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns the eleventh element of the list.

Example:

> |  |
> | --- |
> | > ([eleventh](#%28def._%28%28lib._racket%2Flist..rkt%29._eleventh%29%29) '(1 2 3 4 5 6 7 8 9 10 11 12 13 14 15)) |
> | 11 |

Added in version 8.15.0.3 of package base.

> |  |
> | --- |
> | procedure  ([twelfth](#%28def._%28%28lib._racket%2Flist..rkt%29._twelfth%29%29) lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns the twelfth element of the list.

Example:

> |  |
> | --- |
> | > ([twelfth](#%28def._%28%28lib._racket%2Flist..rkt%29._twelfth%29%29) '(1 2 3 4 5 6 7 8 9 10 11 12 13 14 15)) |
> | 12 |

Added in version 8.15.0.3 of package base.

> |  |
> | --- |
> | procedure  ([thirteenth](#%28def._%28%28lib._racket%2Flist..rkt%29._thirteenth%29%29) lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns the thirteenth element of the list.

Example:

> |  |
> | --- |
> | > ([thirteenth](#%28def._%28%28lib._racket%2Flist..rkt%29._thirteenth%29%29) '(1 2 3 4 5 6 7 8 9 10 11 12 13 14 15)) |
> | 13 |

Added in version 8.15.0.3 of package base.

> |  |
> | --- |
> | procedure  ([fourteenth](#%28def._%28%28lib._racket%2Flist..rkt%29._fourteenth%29%29) lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns the fourteenth element of the list.

Example:

> |  |
> | --- |
> | > ([fourteenth](#%28def._%28%28lib._racket%2Flist..rkt%29._fourteenth%29%29) '(1 2 3 4 5 6 7 8 9 10 11 12 13 14 15)) |
> | 14 |

Added in version 8.15.0.3 of package base.

> |  |
> | --- |
> | procedure  ([fifteenth](#%28def._%28%28lib._racket%2Flist..rkt%29._fifteenth%29%29) lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns the fifteenth element of the list.

Example:

> |  |
> | --- |
> | > ([fifteenth](#%28def._%28%28lib._racket%2Flist..rkt%29._fifteenth%29%29) '(1 2 3 4 5 6 7 8 9 10 11 12 13 14 15)) |
> | 15 |

Added in version 8.15.0.3 of package base.

> |  |
> | --- |
> | procedure  ([last](#%28def._%28%28lib._racket%2Flist..rkt%29._last%29%29) lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns the last element of the list.

This function takes time proportional to the length of lst.

Example:

> |  |
> | --- |
> | > ([last](#%28def._%28%28lib._racket%2Flist..rkt%29._last%29%29) '(1 2 3 4 5 6 7 8 9 10 11 12 13 14 15)) |
> | 15 |

> |  |
> | --- |
> | procedure  ([last-pair](#%28def._%28%28lib._racket%2Flist..rkt%29._last-pair%29%29) p) -> [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) |
> | p : [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) |

Returns the last pair of a (possibly improper) list.

This function takes time proportional to the "length" of p.

Example:

> |  |
> | --- |
> | > ([last-pair](#%28def._%28%28lib._racket%2Flist..rkt%29._last-pair%29%29) '(1 2 3 4)) |
> | '(4) |

> |  |
> | --- |
> | procedure  ([make-list](#%28def._%28%28lib._racket%2Flist..rkt%29._make-list%29%29) k v) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | k : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns a newly constructed list of length k, holding
v in all positions.

Example:

> |  |
> | --- |
> | > ([make-list](#%28def._%28%28lib._racket%2Flist..rkt%29._make-list%29%29) 7 'foo) |
> | '(foo foo foo foo foo foo foo) |

> |  |
> | --- |
> | procedure  ([list-update](#%28def._%28%28lib._racket%2Flist..rkt%29._list-update%29%29) lst pos updater) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | pos : ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) ([>=/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._~3e~3d%2Fc%29%29) 0) ([</c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._~3c%2Fc%29%29) ([length](#%28def._%28%28quote._~23~25kernel%29._length%29%29) lst))) |
> | updater : ([->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |

Returns a list that is the same as lst except at the specified index.
The element at the specified index is (updater ([list-ref](#%28def._%28%28quote._~23~25kernel%29._list-ref%29%29) lst pos)).

This function takes time proportional to pos.

Example:

> |  |
> | --- |
> | > ([list-update](#%28def._%28%28lib._racket%2Flist..rkt%29._list-update%29%29) '(zero one two) 1 [symbol->string](symbols.html#%28def._%28%28quote._~23~25kernel%29._symbol-~3estring%29%29)) |
> | '(zero "one" two) |

Added in version 6.3 of package base.

> |  |
> | --- |
> | procedure  ([list-set](#%28def._%28%28lib._racket%2Flist..rkt%29._list-set%29%29) lst pos value) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | pos : ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) ([>=/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._~3e~3d%2Fc%29%29) 0) ([</c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._~3c%2Fc%29%29) ([length](#%28def._%28%28quote._~23~25kernel%29._length%29%29) lst))) |
> | value : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns a list that is the same as lst except at the specified index.
The element at the specified index is value.

This function takes time proportional to pos.

Example:

> |  |
> | --- |
> | > ([list-set](#%28def._%28%28lib._racket%2Flist..rkt%29._list-set%29%29) '(zero one two) 2 "two") |
> | '(zero one "two") |

Added in version 6.3 of package base.

> |  |
> | --- |
> | procedure  ([index-of](#%28def._%28%28lib._racket%2Flist..rkt%29._index-of%29%29) lst v [is-equal?]) -> ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) #f) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | is-equal? : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) = [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) |

Like [member](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._member%29%29), but returns the index of the first element found
instead of the tail of the list.

Example:

> |  |
> | --- |
> | > ([index-of](#%28def._%28%28lib._racket%2Flist..rkt%29._index-of%29%29) '(1 2 3 4) 3) |
> | 2 |

Added in version 6.7.0.3 of package base.

> |  |
> | --- |
> | procedure  ([index-where](#%28def._%28%28lib._racket%2Flist..rkt%29._index-where%29%29) lst proc) -> ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) #f) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | proc : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |

Like [index-of](#%28def._%28%28lib._racket%2Flist..rkt%29._index-of%29%29) but with the predicate-searching behavior of
[memf](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._memf%29%29).

Example:

> |  |
> | --- |
> | > ([index-where](#%28def._%28%28lib._racket%2Flist..rkt%29._index-where%29%29) '(1 2 3 4) [even?](number-types.html#%28def._%28%28quote._~23~25kernel%29._even~3f%29%29)) |
> | 1 |

Added in version 6.7.0.3 of package base.

> |  |
> | --- |
> | procedure  ([indexes-of](#%28def._%28%28lib._racket%2Flist..rkt%29._indexes-of%29%29) lst v [is-equal?]) |
> | -> ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29)) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | is-equal? : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) = [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) |

Like [index-of](#%28def._%28%28lib._racket%2Flist..rkt%29._index-of%29%29), but returns the a list of all the indexes
where the element occurs in the list instead of just the first one.

Example:

> |  |
> | --- |
> | > ([indexes-of](#%28def._%28%28lib._racket%2Flist..rkt%29._indexes-of%29%29) '(1 2 1 2 1) 2) |
> | '(1 3) |

Added in version 6.7.0.3 of package base.

> |  |
> | --- |
> | procedure  ([indexes-where](#%28def._%28%28lib._racket%2Flist..rkt%29._indexes-where%29%29) lst proc) -> ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29)) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | proc : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |

Like [indexes-of](#%28def._%28%28lib._racket%2Flist..rkt%29._indexes-of%29%29) but with the predicate-searching behavior of
[index-where](#%28def._%28%28lib._racket%2Flist..rkt%29._index-where%29%29).

Example:

> |  |
> | --- |
> | > ([indexes-where](#%28def._%28%28lib._racket%2Flist..rkt%29._indexes-where%29%29) '(1 2 3 4) [even?](number-types.html#%28def._%28%28quote._~23~25kernel%29._even~3f%29%29)) |
> | '(1 3) |

Added in version 6.7.0.3 of package base.

> |  |
> | --- |
> | procedure  ([take](#%28def._%28%28lib._racket%2Flist..rkt%29._take%29%29) lst pos) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | pos : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | ([take](#%28def._%28%28lib._racket%2Flist..rkt%29._take%29%29) lst pos) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | pos : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |

Returns a fresh list whose elements are the first pos elements
of lst. If lst has fewer than pos elements,
the [exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised.

The lst argument need not actually be a list; lst
must merely start with a chain of at least pos pairs.

This function takes time proportional to pos.

Examples:

> |  |
> | --- |
> | > ([take](#%28def._%28%28lib._racket%2Flist..rkt%29._take%29%29) '(1 2 3 4 5) 2) |
> | '(1 2) |
> | > ([take](#%28def._%28%28lib._racket%2Flist..rkt%29._take%29%29) 'non-list 0) |
> | '() |

> |  |
> | --- |
> | procedure  ([drop](#%28def._%28%28lib._racket%2Flist..rkt%29._drop%29%29) lst pos) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | pos : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | ([drop](#%28def._%28%28lib._racket%2Flist..rkt%29._drop%29%29) lst pos) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | pos : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |

Just like [list-tail](#%28def._%28%28quote._~23~25kernel%29._list-tail%29%29).

> |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | ([split-at](#%28def._%28%28lib._racket%2Flist..rkt%29._split-at%29%29) lst pos) |  | -> |  | |  |  |  | | --- | --- | --- | | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |  | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) | | |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | pos : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | ([split-at](#%28def._%28%28lib._racket%2Flist..rkt%29._split-at%29%29) lst pos) |  | -> |  | |  |  |  | | --- | --- | --- | | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |  | [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | | |
> | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | pos : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |

Returns the same result as

> ([values](values.html#%28def._%28%28quote._~23~25kernel%29._values%29%29) ([take](#%28def._%28%28lib._racket%2Flist..rkt%29._take%29%29) lst pos) ([drop](#%28def._%28%28lib._racket%2Flist..rkt%29._drop%29%29) lst pos))

except that it can be faster, but it will still take time
proportional to pos.

> |  |
> | --- |
> | procedure  ([takef](#%28def._%28%28lib._racket%2Flist..rkt%29._takef%29%29) lst pred) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | pred : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | ([takef](#%28def._%28%28lib._racket%2Flist..rkt%29._takef%29%29) lst pred) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | pred : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |

Returns a fresh list whose elements are taken successively from
lst as long as they satisfy pred. The returned list
includes up to, but not including, the first element in lst for
which pred returns #f.

The lst argument need not actually be a list; the chain of
pairs in lst will be traversed until a non-pair is encountered.

Examples:

> |  |
> | --- |
> | > ([takef](#%28def._%28%28lib._racket%2Flist..rkt%29._takef%29%29) '(2 4 5 8) [even?](number-types.html#%28def._%28%28quote._~23~25kernel%29._even~3f%29%29)) |
> | '(2 4) |
> | > ([takef](#%28def._%28%28lib._racket%2Flist..rkt%29._takef%29%29) '(2 4 6 8) [odd?](number-types.html#%28def._%28%28quote._~23~25kernel%29._odd~3f%29%29)) |
> | '() |
> | > ([takef](#%28def._%28%28lib._racket%2Flist..rkt%29._takef%29%29) '(2 4 . 6) [even?](number-types.html#%28def._%28%28quote._~23~25kernel%29._even~3f%29%29)) |
> | '(2 4) |

> |  |
> | --- |
> | procedure  ([dropf](#%28def._%28%28lib._racket%2Flist..rkt%29._dropf%29%29) lst pred) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | pred : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | ([dropf](#%28def._%28%28lib._racket%2Flist..rkt%29._dropf%29%29) lst pred) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | pred : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |

Drops elements from the front of lst as long as they satisfy
pred.

Examples:

> |  |
> | --- |
> | > ([dropf](#%28def._%28%28lib._racket%2Flist..rkt%29._dropf%29%29) '(2 4 5 8) [even?](number-types.html#%28def._%28%28quote._~23~25kernel%29._even~3f%29%29)) |
> | '(5 8) |
> | > ([dropf](#%28def._%28%28lib._racket%2Flist..rkt%29._dropf%29%29) '(2 4 6 8) [odd?](number-types.html#%28def._%28%28quote._~23~25kernel%29._odd~3f%29%29)) |
> | '(2 4 6 8) |

> |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | ([splitf-at](#%28def._%28%28lib._racket%2Flist..rkt%29._splitf-at%29%29) lst pred) |  | -> |  | |  |  |  | | --- | --- | --- | | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |  | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) | | |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | pred : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | ([splitf-at](#%28def._%28%28lib._racket%2Flist..rkt%29._splitf-at%29%29) lst pred) |  | -> |  | |  |  |  | | --- | --- | --- | | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |  | [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | | |
> | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | pred : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |

Returns the same result as

> ([values](values.html#%28def._%28%28quote._~23~25kernel%29._values%29%29) ([takef](#%28def._%28%28lib._racket%2Flist..rkt%29._takef%29%29) lst pred) ([dropf](#%28def._%28%28lib._racket%2Flist..rkt%29._dropf%29%29) lst pred))

except that it can be faster.

> |  |
> | --- |
> | procedure  ([take-right](#%28def._%28%28lib._racket%2Flist..rkt%29._take-right%29%29) lst pos) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | pos : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | ([take-right](#%28def._%28%28lib._racket%2Flist..rkt%29._take-right%29%29) lst pos) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | pos : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |

Returns the [list](#%28def._%28%28quote._~23~25kernel%29._list%29%29)'s pos-length tail. If lst
has fewer than pos elements, then the
[exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised.

The lst argument need not actually be a list; lst
must merely end with a chain of at least pos pairs.

This function takes time proportional to the length of lst.

Examples:

> |  |
> | --- |
> | > ([take-right](#%28def._%28%28lib._racket%2Flist..rkt%29._take-right%29%29) '(1 2 3 4 5) 2) |
> | '(4 5) |
> | > ([take-right](#%28def._%28%28lib._racket%2Flist..rkt%29._take-right%29%29) 'non-list 0) |
> | 'non-list |

> |  |
> | --- |
> | procedure  ([drop-right](#%28def._%28%28lib._racket%2Flist..rkt%29._drop-right%29%29) lst pos) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | pos : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | ([drop-right](#%28def._%28%28lib._racket%2Flist..rkt%29._drop-right%29%29) lst pos) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | pos : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |

Returns a fresh list whose elements are the prefix of lst,
dropping its pos-length tail. If lst has fewer than
pos elements, then the [exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised.

The lst argument need not actually be a list; lst must
merely end with a chain of at least pos pairs.

This function takes time proportional to the length of lst.

Examples:

> |  |
> | --- |
> | > ([drop-right](#%28def._%28%28lib._racket%2Flist..rkt%29._drop-right%29%29) '(1 2 3 4 5) 2) |
> | '(1 2 3) |
> | > ([drop-right](#%28def._%28%28lib._racket%2Flist..rkt%29._drop-right%29%29) 'non-list 0) |
> | '() |

> |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | ([split-at-right](#%28def._%28%28lib._racket%2Flist..rkt%29._split-at-right%29%29) lst pos) |  | -> |  | |  |  |  | | --- | --- | --- | | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |  | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) | | |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | pos : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | ([split-at-right](#%28def._%28%28lib._racket%2Flist..rkt%29._split-at-right%29%29) lst pos) |  | -> |  | |  |  |  | | --- | --- | --- | | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |  | [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | | |
> | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | pos : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |

Returns the same result as

> ([values](values.html#%28def._%28%28quote._~23~25kernel%29._values%29%29) ([drop-right](#%28def._%28%28lib._racket%2Flist..rkt%29._drop-right%29%29) lst pos) ([take-right](#%28def._%28%28lib._racket%2Flist..rkt%29._take-right%29%29) lst pos))

except that it can be faster, but it will still take time proportional
to the length of lst.

Examples:

> |  |
> | --- |
> | > ([split-at-right](#%28def._%28%28lib._racket%2Flist..rkt%29._split-at-right%29%29) '(1 2 3 4 5 . 6) 4) |
> | |  | | --- | | '(1) | | '(2 3 4 5 . 6) | |
> | > ([split-at-right](#%28def._%28%28lib._racket%2Flist..rkt%29._split-at-right%29%29) '(1 2 3 4 5 6) 4) |
> | |  | | --- | | '(1 2) | | '(3 4 5 6) | |

> |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- |
> | |  | | --- | | procedure  ([takef-right](#%28def._%28%28lib._racket%2Flist..rkt%29._takef-right%29%29) lst pred) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) | | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) | | pred : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) | | ([takef-right](#%28def._%28%28lib._racket%2Flist..rkt%29._takef-right%29%29) lst pred) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | | pred : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) | |
> | |  | | --- | | procedure  ([dropf-right](#%28def._%28%28lib._racket%2Flist..rkt%29._dropf-right%29%29) lst pred) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) | | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) | | pred : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) | | ([dropf-right](#%28def._%28%28lib._racket%2Flist..rkt%29._dropf-right%29%29) lst pred) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) | | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | | pred : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) | |
> | |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | | procedure   |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | ([splitf-at-right](#%28def._%28%28lib._racket%2Flist..rkt%29._splitf-at-right%29%29) lst pred) |  | -> |  | |  |  |  | | --- | --- | --- | | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |  | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) | | | | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) | | pred : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) | | |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | ([splitf-at-right](#%28def._%28%28lib._racket%2Flist..rkt%29._splitf-at-right%29%29) lst pred) |  | -> |  | |  |  |  | | --- | --- | --- | | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |  | [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | | | | lst : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) | | pred : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) | |

Like [takef](#%28def._%28%28lib._racket%2Flist..rkt%29._takef%29%29), [dropf](#%28def._%28%28lib._racket%2Flist..rkt%29._dropf%29%29), and [splitf-at](#%28def._%28%28lib._racket%2Flist..rkt%29._splitf-at%29%29), but
combined with the from-right functionality of [take-right](#%28def._%28%28lib._racket%2Flist..rkt%29._take-right%29%29),
[drop-right](#%28def._%28%28lib._racket%2Flist..rkt%29._drop-right%29%29), and [split-at-right](#%28def._%28%28lib._racket%2Flist..rkt%29._split-at-right%29%29).

> |  |
> | --- |
> | procedure  ([list-prefix?](#%28def._%28%28lib._racket%2Flist..rkt%29._list-prefix~3f%29%29) l r [same?]) -> [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | l : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | r : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | same? : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) = [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) |

True if l is a prefix of r.

Example:

> |  |
> | --- |
> | > ([list-prefix?](#%28def._%28%28lib._racket%2Flist..rkt%29._list-prefix~3f%29%29) '(1 2) '(1 2 3 4 5)) |
> | #t |

Added in version 6.3 of package base.

> |  |
> | --- |
> | procedure  ([take-common-prefix](#%28def._%28%28lib._racket%2Flist..rkt%29._take-common-prefix%29%29) l r [same?]) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | l : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | r : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | same? : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) = [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) |

Returns the longest common prefix of l and r.

Example:

> |  |
> | --- |
> | > ([take-common-prefix](#%28def._%28%28lib._racket%2Flist..rkt%29._take-common-prefix%29%29) '(a b c d) '(a b x y z)) |
> | '(a b) |

Added in version 6.3 of package base.

> |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | ([drop-common-prefix](#%28def._%28%28lib._racket%2Flist..rkt%29._drop-common-prefix%29%29) l r [same?]) |  | -> |  | |  |  |  | | --- | --- | --- | | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |  | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) | | |
> | l : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | r : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | same? : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) = [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) |

Returns the tails of l and r with the common
prefix removed.

Example:

> |  |
> | --- |
> | > ([drop-common-prefix](#%28def._%28%28lib._racket%2Flist..rkt%29._drop-common-prefix%29%29) '(a b c d) '(a b x y z)) |
> | |  | | --- | | '(c d) | | '(x y z) | |

Added in version 6.3 of package base.

> |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | ([split-common-prefix](#%28def._%28%28lib._racket%2Flist..rkt%29._split-common-prefix%29%29) l r [same?]) |  | -> |  | |  |  |  |  |  | | --- | --- | --- | --- | --- | | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |  | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |  | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) | | |
> | l : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | r : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | same? : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) = [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) |

Returns the longest common prefix together with the tails of
l and r with the common prefix removed.

Example:

> |  |
> | --- |
> | > ([split-common-prefix](#%28def._%28%28lib._racket%2Flist..rkt%29._split-common-prefix%29%29) '(a b c d) '(a b x y z)) |
> | |  | | --- | | '(a b) | | '(c d) | | '(x y z) | |

Added in version 6.3 of package base.

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([add-between](#%28def._%28%28lib._racket%2Flist..rkt%29._add-between%29%29) |  | lst |  |  |  |  | |  |  | v |  |  |  |  | |  | [ | #:before-first before-first |  |  |  |  | |  |  | #:before-last before-last |  |  |  |  | |  |  | #:after-last after-last |  |  |  |  | |  |  | #:splice? splice?]) |  | -> |  | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) | |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | before-first : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) = '() |
> | before-last : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) = v |
> | after-last : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) = '() |
> | splice? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) = #f |

Returns a list with the same elements as lst, but with
v between each pair of elements in lst; the last pair
of elements will have before-last between them, instead of
v (but before-last defaults to v).

If splice? is true, then v and before-last
should be lists, and the list elements are spliced into the result. In
addition, when splice? is true, before-first and
after-last are inserted before the first element and after the
last element respectively.

Examples:

> |  |
> | --- |
> | > ([add-between](#%28def._%28%28lib._racket%2Flist..rkt%29._add-between%29%29) '(x y z) 'and) |
> | '(x and y and z) |
> | > ([add-between](#%28def._%28%28lib._racket%2Flist..rkt%29._add-between%29%29) '(x) 'and) |
> | '(x) |
> | > ([add-between](#%28def._%28%28lib._racket%2Flist..rkt%29._add-between%29%29) '("a" "b" "c" "d") "," #:before-last "and") |
> | '("a" "," "b" "," "c" "and" "d") |
> | |  | | --- | | > ([add-between](#%28def._%28%28lib._racket%2Flist..rkt%29._add-between%29%29) '(x y z) '(-) #:before-last '(- -) | | #:before-first '(begin) #:after-last '(end LF) | | #:splice? #t) | |
> | '(begin x - y - - z end LF) |

> |  |
> | --- |
> | procedure  ([append\*](#%28def._%28%28lib._racket%2Flist..rkt%29._append%2A%29%29) lst ... lsts) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lsts : ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29)) |
> | ([append\*](#%28def._%28%28lib._racket%2Flist..rkt%29._append%2A%29%29) lst ... lsts) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lsts : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Like [append](#%28def._%28%28quote._~23~25kernel%29._append%29%29), but the last argument is used as a list of
arguments for [append](#%28def._%28%28quote._~23~25kernel%29._append%29%29), so ([append\*](#%28def._%28%28lib._racket%2Flist..rkt%29._append%2A%29%29) lst [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29) lsts) is the
same as ([apply](procedures.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._apply%29%29) [append](#%28def._%28%28quote._~23~25kernel%29._append%29%29) lst [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29) lsts). In other words, the
relationship between [append](#%28def._%28%28quote._~23~25kernel%29._append%29%29) and [append\*](#%28def._%28%28lib._racket%2Flist..rkt%29._append%2A%29%29) is similar to
the one between [list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) and [list\*](#%28def._%28%28quote._~23~25kernel%29._list%2A%29%29).

Examples:

> |  |
> | --- |
> | > ([append\*](#%28def._%28%28lib._racket%2Flist..rkt%29._append%2A%29%29) '(a) '(b) '((c) (d))) |
> | '(a b c d) |
> | |  | | --- | | > ([cdr](#%28def._%28%28quote._~23~25kernel%29._cdr%29%29) ([append\*](#%28def._%28%28lib._racket%2Flist..rkt%29._append%2A%29%29) ([map](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (x) ([list](#%28def._%28%28quote._~23~25kernel%29._list%29%29) ", " x)) | | '("Alpha" "Beta" "Gamma")))) | |
> | '("Alpha" ", " "Beta" ", " "Gamma") |

> |  |
> | --- |
> | procedure  ([flatten](#%28def._%28%28lib._racket%2Flist..rkt%29._flatten%29%29) v) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Flattens an arbitrary S-expression structure of pairs into a list. More
precisely, v is treated as a binary tree where pairs are
interior nodes, and the resulting list contains all of the
non-[null](#%28def._%28%28quote._~23~25kernel%29._null%29%29) leaves of the tree in the same order as an inorder
traversal.

Examples:

> |  |
> | --- |
> | > ([flatten](#%28def._%28%28lib._racket%2Flist..rkt%29._flatten%29%29) '((a) b (c (d) . e) ())) |
> | '(a b c d e) |
> | > ([flatten](#%28def._%28%28lib._racket%2Flist..rkt%29._flatten%29%29) 'a) |
> | '(a) |

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([check-duplicates](#%28def._%28%28lib._racket%2Flist..rkt%29._check-duplicates%29%29) |  | lst |  |  |  |  | |  | [ | same? |  |  |  |  | |  |  | #:key extract-key |  |  |  |  | |  |  | #:default failure-result]) |  | -> |  | [any](data-structure-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%29%29) | |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | same? : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) = [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) |
> | extract-key : ([->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) = ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (x) x) |
> | failure-result : [failure-result/c](contract-utilities.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._failure-result%2Fc%29%29) = ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) () #f) |

Returns the first duplicate item in lst. More precisely, it
returns the first x such that there was a previous
y where (same? (extract-key x) (extract-key y)).

If no duplicate is found, then failure-result determines the
result:

* If failure-result is a procedure, it is called
  (through a tail call) with no arguments to produce the result.
* Otherwise, failure-result is returned as the result.

The same? argument should be an equivalence predicate such as
[equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) or [eqv?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eqv~3f%29%29).
The procedures [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29), [eqv?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eqv~3f%29%29), [eq?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eq~3f%29%29), and [equal-always?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal-always~3f%29%29) automatically
use a dictionary for speed.

Examples:

> |  |
> | --- |
> | > ([check-duplicates](#%28def._%28%28lib._racket%2Flist..rkt%29._check-duplicates%29%29) '(1 2 3 4)) |
> | #f |
> | > ([check-duplicates](#%28def._%28%28lib._racket%2Flist..rkt%29._check-duplicates%29%29) '(1 2 3 2 1)) |
> | 2 |
> | > ([check-duplicates](#%28def._%28%28lib._racket%2Flist..rkt%29._check-duplicates%29%29) '((a 1) (b 2) (a 3)) #:key [car](#%28def._%28%28quote._~23~25kernel%29._car%29%29)) |
> | '(a 3) |
> | |  | | --- | | > ([check-duplicates](#%28def._%28%28lib._racket%2Flist..rkt%29._check-duplicates%29%29) '(1 2 3 4 5 6) | | ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (x y) ([equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) ([modulo](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._modulo%29%29) x 3) ([modulo](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._modulo%29%29) y 3)))) | |
> | 4 |
> | > ([check-duplicates](#%28def._%28%28lib._racket%2Flist..rkt%29._check-duplicates%29%29) '(1 2 3 4) #:default "no duplicates") |
> | "no duplicates" |

Added in version 6.3 of package base.
Changed in version 6.11.0.2: Added the #:default optional argument.

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([remove-duplicates](#%28def._%28%28lib._racket%2Flist..rkt%29._remove-duplicates%29%29) |  | lst |  |  |  |  | |  | [ | same? |  |  |  |  | |  |  | #:key extract-key]) |  | -> |  | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) | |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | same? : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) = [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) |
> | extract-key : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) = ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (x) x) |

Returns a list that has all items in lst, but without duplicate
items, where same? determines whether two elements of the list
are equivalent. The resulting list is in the same order as
lst, and for any item that occurs multiple times, the first one
is kept.

The #:key argument extract-key is used to extract a
key value from each list element, so two items are considered equal if
(same? (extract-key x) (extract-key y)) is true.

Like [check-duplicates](#%28def._%28%28lib._racket%2Flist..rkt%29._check-duplicates%29%29), if the same? argument is one of
[equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29), [eqv?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eqv~3f%29%29), [eq?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eq~3f%29%29), and [equal-always?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal-always~3f%29%29),
the operation can be specialized to improve performance.

Examples:

> |  |
> | --- |
> | > ([remove-duplicates](#%28def._%28%28lib._racket%2Flist..rkt%29._remove-duplicates%29%29) '(a b b a)) |
> | '(a b) |
> | > ([remove-duplicates](#%28def._%28%28lib._racket%2Flist..rkt%29._remove-duplicates%29%29) '(1 2 1.0 0)) |
> | '(1 2 1.0 0) |
> | > ([remove-duplicates](#%28def._%28%28lib._racket%2Flist..rkt%29._remove-duplicates%29%29) '(1 2 1.0 0) [=](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3d%29%29)) |
> | '(1 2 0) |

> |  |
> | --- |
> | procedure  ([filter-map](#%28def._%28%28lib._racket%2Flist..rkt%29._filter-map%29%29) proc lst ...+) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Like ([map](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29) proc lst [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29)), except that, if proc
returns #false, that element is omitted from the resulting list.
In other words, [filter-map](#%28def._%28%28lib._racket%2Flist..rkt%29._filter-map%29%29) is equivalent to
([filter](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._filter%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (x) x) ([map](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29) proc lst [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29))), but more efficient,
because [filter-map](#%28def._%28%28lib._racket%2Flist..rkt%29._filter-map%29%29) avoids
building the intermediate list.

Example:

> |  |
> | --- |
> | > ([filter-map](#%28def._%28%28lib._racket%2Flist..rkt%29._filter-map%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (x) ([and](if.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._and%29%29) ([negative?](number-types.html#%28def._%28%28quote._~23~25kernel%29._negative~3f%29%29) x) ([abs](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._abs%29%29) x))) '(1 2 -3 -4 8)) |
> | '(3 4) |

> |  |
> | --- |
> | procedure  ([count](#%28def._%28%28lib._racket%2Flist..rkt%29._count%29%29) proc lst ...+) -> [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns ([length](#%28def._%28%28quote._~23~25kernel%29._length%29%29) ([filter-map](#%28def._%28%28lib._racket%2Flist..rkt%29._filter-map%29%29) proc lst [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29))), but without building
the intermediate list.

Example:

> |  |
> | --- |
> | > ([count](#%28def._%28%28lib._racket%2Flist..rkt%29._count%29%29) [positive?](number-types.html#%28def._%28%28quote._~23~25kernel%29._positive~3f%29%29) '(1 -1 2 3 -2 5)) |
> | 4 |

> |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | ([partition](#%28def._%28%28lib._racket%2Flist..rkt%29._partition%29%29) pred lst) |  | -> |  | |  |  |  | | --- | --- | --- | | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |  | [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) | | |
> | pred : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Similar to [filter](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._filter%29%29), except that two values are returned: the
items for which pred returns a true value, and the items for
which pred returns #f.

The result is the same as

> ([values](values.html#%28def._%28%28quote._~23~25kernel%29._values%29%29) ([filter](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._filter%29%29) pred lst) ([filter](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._filter%29%29) ([negate](procedures.html#%28def._%28%28lib._racket%2Ffunction..rkt%29._negate%29%29) pred) lst))

but pred is applied to each item in lst only once.

Example:

> |  |
> | --- |
> | > ([partition](#%28def._%28%28lib._racket%2Flist..rkt%29._partition%29%29) [even?](number-types.html#%28def._%28%28quote._~23~25kernel%29._even~3f%29%29) '(1 2 3 4 5 6)) |
> | |  | | --- | | '(2 4 6) | | '(1 3 5) | |

> |  |
> | --- |
> | procedure  ([range](#%28def._%28%28lib._racket%2Flist..rkt%29._range%29%29) end) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | end : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | ([range](#%28def._%28%28lib._racket%2Flist..rkt%29._range%29%29) start end [step]) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | start : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | end : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | step : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) = 1 |

Similar to [in-range](sequences.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._in-range%29%29), but returns lists.

The resulting list holds numbers starting at start and whose
successive elements are computed by adding step to their
predecessor until end (excluded) is reached. If no starting
point is provided, 0 is used. If no step argument is
provided, 1 is used.

Like [in-range](sequences.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._in-range%29%29), a [range](#%28def._%28%28lib._racket%2Flist..rkt%29._range%29%29) application can provide better
performance when it appears directly in a [for](for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%29%29) clause.

Examples:

> |  |
> | --- |
> | > ([range](#%28def._%28%28lib._racket%2Flist..rkt%29._range%29%29) 10) |
> | '(0 1 2 3 4 5 6 7 8 9) |
> | > ([range](#%28def._%28%28lib._racket%2Flist..rkt%29._range%29%29) 10 20) |
> | '(10 11 12 13 14 15 16 17 18 19) |
> | > ([range](#%28def._%28%28lib._racket%2Flist..rkt%29._range%29%29) 20 40 2) |
> | '(20 22 24 26 28 30 32 34 36 38) |
> | > ([range](#%28def._%28%28lib._racket%2Flist..rkt%29._range%29%29) 20 10 -1) |
> | '(20 19 18 17 16 15 14 13 12 11) |
> | > ([range](#%28def._%28%28lib._racket%2Flist..rkt%29._range%29%29) 10 15 1.5) |
> | '(10 11.5 13.0 14.5) |

Changed in version 6.7.0.4 of package base: Adjusted to cooperate with [for](for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%29%29) in the same
way that [in-range](sequences.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._in-range%29%29) does.

> |  |
> | --- |
> | procedure  ([inclusive-range](#%28def._%28%28lib._racket%2Flist..rkt%29._inclusive-range%29%29) start end [step]) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | start : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | end : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) |
> | step : [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29) = 1 |

Similar to [in-inclusive-range](sequences.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._in-inclusive-range%29%29), but returns lists.

The resulting list holds numbers starting at start and whose
successive elements are computed by adding step to their
predecessor until end (included) is reached.
If no step argument is provided, 1 is used.

Like [in-inclusive-range](sequences.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._in-inclusive-range%29%29), an [inclusive-range](#%28def._%28%28lib._racket%2Flist..rkt%29._inclusive-range%29%29) application can provide better
performance when it appears directly in a [for](for.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for%29%29) clause.

Examples:

> |  |
> | --- |
> | > ([inclusive-range](#%28def._%28%28lib._racket%2Flist..rkt%29._inclusive-range%29%29) 10 20) |
> | '(10 11 12 13 14 15 16 17 18 19 20) |
> | > ([inclusive-range](#%28def._%28%28lib._racket%2Flist..rkt%29._inclusive-range%29%29) 20 40 2) |
> | '(20 22 24 26 28 30 32 34 36 38 40) |
> | > ([inclusive-range](#%28def._%28%28lib._racket%2Flist..rkt%29._inclusive-range%29%29) 20 10 -1) |
> | '(20 19 18 17 16 15 14 13 12 11 10) |
> | > ([inclusive-range](#%28def._%28%28lib._racket%2Flist..rkt%29._inclusive-range%29%29) 10 15 1.5) |
> | '(10 11.5 13.0 14.5) |

Added in version 8.0.0.13 of package base.

> |  |
> | --- |
> | procedure  ([append-map](#%28def._%28%28lib._racket%2Flist..rkt%29._append-map%29%29) proc lst ...+) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | proc : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns ([append\*](#%28def._%28%28lib._racket%2Flist..rkt%29._append%2A%29%29) ([map](#%28def._%28%28lib._racket%2Fprivate%2Fmap..rkt%29._map%29%29) proc lst [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29))).

Example:

> |  |
> | --- |
> | > ([append-map](#%28def._%28%28lib._racket%2Flist..rkt%29._append-map%29%29) [vector->list](vectors.html#%28def._%28%28quote._~23~25kernel%29._vector-~3elist%29%29) '(#(1) #(2 3) #(4))) |
> | '(1 2 3 4) |

> |  |
> | --- |
> | procedure  ([filter-not](#%28def._%28%28lib._racket%2Flist..rkt%29._filter-not%29%29) pred lst) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | pred : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Like [filter](#%28def._%28%28lib._racket%2Fprivate%2Flist..rkt%29._filter%29%29), but the meaning of the pred predicate is
reversed: the result is a list of all items for which pred
returns #f.

Example:

> |  |
> | --- |
> | > ([filter-not](#%28def._%28%28lib._racket%2Flist..rkt%29._filter-not%29%29) [even?](number-types.html#%28def._%28%28quote._~23~25kernel%29._even~3f%29%29) '(1 2 3 4 5 6)) |
> | '(1 3 5) |

> |  |
> | --- |
> | procedure  ([shuffle](#%28def._%28%28lib._racket%2Flist..rkt%29._shuffle%29%29) lst) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns a list with all elements from lst, randomly shuffled.

Examples:

> |  |
> | --- |
> | > ([shuffle](#%28def._%28%28lib._racket%2Flist..rkt%29._shuffle%29%29) '(1 2 3 4 5 6)) |
> | '(1 5 2 4 3 6) |
> | > ([shuffle](#%28def._%28%28lib._racket%2Flist..rkt%29._shuffle%29%29) '(1 2 3 4 5 6)) |
> | '(1 5 6 3 4 2) |
> | > ([shuffle](#%28def._%28%28lib._racket%2Flist..rkt%29._shuffle%29%29) '(1 2 3 4 5 6)) |
> | '(4 3 1 5 2 6) |

> |  |
> | --- |
> | procedure  ([combinations](#%28def._%28%28lib._racket%2Flist..rkt%29._combinations%29%29) lst) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | ([combinations](#%28def._%28%28lib._racket%2Flist..rkt%29._combinations%29%29) lst size) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | size : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |

> > > Wikipedia [combinations](https://en.wikipedia.org/wiki/Combination)

Return a list of all combinations of elements in the input list
(a.k.a. the powerset of lst).
If size is given, limit results to combinations of size elements.

Examples:

> |  |
> | --- |
> | > ([combinations](#%28def._%28%28lib._racket%2Flist..rkt%29._combinations%29%29) '(1 2 3)) |
> | '(() (1) (2) (1 2) (3) (1 3) (2 3) (1 2 3)) |
> | > ([combinations](#%28def._%28%28lib._racket%2Flist..rkt%29._combinations%29%29) '(1 2 3) 2) |
> | '((1 2) (1 3) (2 3)) |

> |  |
> | --- |
> | procedure  ([in-combinations](#%28def._%28%28lib._racket%2Flist..rkt%29._in-combinations%29%29) lst) -> [sequence?](sequences.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._sequence~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | ([in-combinations](#%28def._%28%28lib._racket%2Flist..rkt%29._in-combinations%29%29) lst size) -> [sequence?](sequences.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._sequence~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | size : [exact-nonnegative-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-nonnegative-integer~3f%29%29) |

Returns a sequence of all combinations of elements in the input list,
or all combinations of length size if size is given.
Builds combinations one-by-one instead of all at once.

Examples:

> |  |
> | --- |
> | > ([time](time.html#%28form._%28%28lib._racket%2Fprivate%2Fmore-scheme..rkt%29._time%29%29) ([begin](begin.html#%28form._%28%28quote._~23~25kernel%29._begin%29%29) ([combinations](#%28def._%28%28lib._racket%2Flist..rkt%29._combinations%29%29) ([range](#%28def._%28%28lib._racket%2Flist..rkt%29._range%29%29) 15)) ([void](void.html#%28def._%28%28quote._~23~25kernel%29._void%29%29)))) |
> | cpu time: 22 real time: 5 gc time: 0 |
> | > ([time](time.html#%28form._%28%28lib._racket%2Fprivate%2Fmore-scheme..rkt%29._time%29%29) ([begin](begin.html#%28form._%28%28quote._~23~25kernel%29._begin%29%29) ([in-combinations](#%28def._%28%28lib._racket%2Flist..rkt%29._in-combinations%29%29) ([range](#%28def._%28%28lib._racket%2Flist..rkt%29._range%29%29) 15)) ([void](void.html#%28def._%28%28quote._~23~25kernel%29._void%29%29)))) |
> | cpu time: 0 real time: 0 gc time: 0 |

> |  |
> | --- |
> | procedure  ([permutations](#%28def._%28%28lib._racket%2Flist..rkt%29._permutations%29%29) lst) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns a list of all permutations of the input list. Note that this
function works without inspecting the elements, and therefore it ignores
repeated elements (which will result in repeated permutations).
Raises an error if the input list contains more than 256 elements.

Examples:

> |  |
> | --- |
> | > ([permutations](#%28def._%28%28lib._racket%2Flist..rkt%29._permutations%29%29) '(1 2 3)) |
> | '((1 2 3) (2 1 3) (1 3 2) (3 1 2) (2 3 1) (3 2 1)) |
> | > ([permutations](#%28def._%28%28lib._racket%2Flist..rkt%29._permutations%29%29) '(x x)) |
> | '((x x) (x x)) |

> |  |
> | --- |
> | procedure  ([in-permutations](#%28def._%28%28lib._racket%2Flist..rkt%29._in-permutations%29%29) lst) -> [sequence?](sequences.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._sequence~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns a sequence of all permutations of the input list. It is
equivalent to ([in-list](sequences.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._in-list%29%29) ([permutations](#%28def._%28%28lib._racket%2Flist..rkt%29._permutations%29%29) l)) but much faster since
it builds the permutations one-by-one on each iteration.
Raises an error if the input list contains more than 256 elements.

> |  |
> | --- |
> | procedure  ([argmin](#%28def._%28%28lib._racket%2Flist..rkt%29._argmin%29%29) proc lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | proc : ([->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29)) |
> | lst : ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29)) |

Returns the first element in the list lst that minimizes the
result of proc. Signals an error on an empty list.
See also [min](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._min%29%29).

Examples:

> |  |
> | --- |
> | > ([argmin](#%28def._%28%28lib._racket%2Flist..rkt%29._argmin%29%29) [car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) '((3 pears) (1 banana) (2 apples))) |
> | '(1 banana) |
> | > ([argmin](#%28def._%28%28lib._racket%2Flist..rkt%29._argmin%29%29) [car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) '((1 banana) (1 orange))) |
> | '(1 banana) |

> |  |
> | --- |
> | procedure  ([argmax](#%28def._%28%28lib._racket%2Flist..rkt%29._argmax%29%29) proc lst) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | proc : ([->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [real?](number-types.html#%28def._%28%28quote._~23~25kernel%29._real~3f%29%29)) |
> | lst : ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29) [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29)) |

Returns the first element in the list lst that maximizes the
result of proc. Signals an error on an empty list.
See also [max](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._max%29%29).

Examples:

> |  |
> | --- |
> | > ([argmax](#%28def._%28%28lib._racket%2Flist..rkt%29._argmax%29%29) [car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) '((3 pears) (1 banana) (2 apples))) |
> | '(3 pears) |
> | > ([argmax](#%28def._%28%28lib._racket%2Flist..rkt%29._argmax%29%29) [car](#%28def._%28%28quote._~23~25kernel%29._car%29%29) '((3 pears) (3 oranges))) |
> | '(3 pears) |

> |  |
> | --- |
> | procedure  ([group-by](#%28def._%28%28lib._racket%2Flist..rkt%29._group-by%29%29) key lst [same?]) -> ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29)) |
> | key : ([->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | same? : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) = [equal?](Equality.html#%28def._%28%28quote._~23~25kernel%29._equal~3f%29%29) |

Groups the given list into equivalence classes, with equivalence being
determined by same?. Within each equivalence class, [group-by](#%28def._%28%28lib._racket%2Flist..rkt%29._group-by%29%29)
preserves the ordering of the original list. Equivalence classes themselves are
in order of first appearance in the input.

Example:

> |  |
> | --- |
> | > ([group-by](#%28def._%28%28lib._racket%2Flist..rkt%29._group-by%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (x) ([modulo](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._modulo%29%29) x 3)) '(1 2 1 2 54 2 5 43 7 2 643 1 2 0)) |
> | '((1 1 43 7 643 1) (2 2 2 5 2 2) (54 0)) |

Added in version 6.3 of package base.

> |  |
> | --- |
> | procedure  ([cartesian-product](#%28def._%28%28lib._racket%2Flist..rkt%29._cartesian-product%29%29) lst ...) -> ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29)) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Computes the n-ary cartesian product of the given lists.

Examples:

> |  |
> | --- |
> | > ([cartesian-product](#%28def._%28%28lib._racket%2Flist..rkt%29._cartesian-product%29%29) '(1 2 3) '(a b c)) |
> | '((1 a) (1 b) (1 c) (2 a) (2 b) (2 c) (3 a) (3 b) (3 c)) |
> | > ([cartesian-product](#%28def._%28%28lib._racket%2Flist..rkt%29._cartesian-product%29%29) '(4 5 6) '(d e f) '(#t #f)) |
> | |  | | --- | | '((4 d #t) | | (4 d #f) | | (4 e #t) | | (4 e #f) | | (4 f #t) | | (4 f #f) | | (5 d #t) | | (5 d #f) | | (5 e #t) | | (5 e #f) | | (5 f #t) | | (5 f #f) | | (6 d #t) | | (6 d #f) | | (6 e #t) | | (6 e #f) | | (6 f #t) | | (6 f #f)) | |

Added in version 6.3 of package base.

> |  |
> | --- |
> | procedure  ([remf](#%28def._%28%28lib._racket%2Flist..rkt%29._remf%29%29) pred lst) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | pred : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns a list that is like lst, omitting the first element of lst
for which pred produces a true value.

Example:

> |  |
> | --- |
> | > ([remf](#%28def._%28%28lib._racket%2Flist..rkt%29._remf%29%29) [negative?](number-types.html#%28def._%28%28quote._~23~25kernel%29._negative~3f%29%29) '(1 -2 3 4 -5)) |
> | '(1 3 4 -5) |

Added in version 6.3 of package base.

> |  |
> | --- |
> | procedure  ([remf\*](#%28def._%28%28lib._racket%2Flist..rkt%29._remf%2A%29%29) pred lst) -> [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |
> | pred : [procedure?](procedures.html#%28def._%28%28quote._~23~25kernel%29._procedure~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Like [remf](#%28def._%28%28lib._racket%2Flist..rkt%29._remf%29%29), but removes all the elements for which pred
produces a true value.

Example:

> |  |
> | --- |
> | > ([remf\*](#%28def._%28%28lib._racket%2Flist..rkt%29._remf%2A%29%29) [negative?](number-types.html#%28def._%28%28quote._~23~25kernel%29._negative~3f%29%29) '(1 -2 3 4 -5)) |
> | '(1 3 4) |

Added in version 6.3 of package base.

#### 4.10.9 More List Grouping[🔗](#(part._.More_.List_.Grouping) "Link to here")ℹ

|  |  |
| --- | --- |
| ([require](require.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._require%29%29) [racket/list/grouping](#%28mod-path._racket%2Flist%2Fgrouping%29)) | package: [sequence-tools-lib](https://pkgs.racket-lang.org/package/sequence-tools-lib "Install this package using `raco pkg install sequence-tools-lib`") |

The bindings documented in this section are provided by the [racket/list/grouping](#%28mod-path._racket%2Flist%2Fgrouping%29) library, not [racket/base](index.html) or [racket](index.html).

The bindings in this section are provided by the sequence-tools-lib package,
which acts as an extension to the base sequence libraries.

> |  |
> | --- |
> | procedure  ([windows](#%28def._%28%28lib._racket%2Flist%2Fgrouping..rkt%29._windows%29%29) size step lst) -> ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29)) |
> | size : [exact-positive-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-positive-integer~3f%29%29) |
> | step : [exact-positive-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-positive-integer~3f%29%29) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns a list of sliding windows such that each window contains size elements with the window
sliding step positions on each iteration. If the number of remaining elements is less than
size, then those elements are dropped.

Examples:

> |  |
> | --- |
> | > ([windows](#%28def._%28%28lib._racket%2Flist%2Fgrouping..rkt%29._windows%29%29) 3 1 '(1 2 3 4)) |
> | '((1 2 3) (2 3 4)) |
> | > ([windows](#%28def._%28%28lib._racket%2Flist%2Fgrouping..rkt%29._windows%29%29) 2 3 '(1 2 3)) |
> | '((1 2)) |
> | > ([windows](#%28def._%28%28lib._racket%2Flist%2Fgrouping..rkt%29._windows%29%29) 1 2 '(1 2 3 4)) |
> | '((1) (3)) |

> |  |
> | --- |
> | procedure  ([slice-by](#%28def._%28%28lib._racket%2Flist%2Fgrouping..rkt%29._slice-by%29%29) proc lst) -> ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29)) |
> | proc : ([->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29)) |
> | lst : [list?](#%28def._%28%28quote._~23~25kernel%29._list~3f%29%29) |

Returns a list such that each element is a sublist (slice) that is
constructed from comparing each pair of adjacent elements. All pairs of
elements that satisfy proc will be grouped together into a slice, otherwise
the element will start a new slice.

Examples:

> |  |
> | --- |
> | > ([slice-by](#%28def._%28%28lib._racket%2Flist%2Fgrouping..rkt%29._slice-by%29%29) [eq?](Equality.html#%28def._%28%28quote._~23~25kernel%29._eq~3f%29%29) '(1 1 2 1 3 3)) |
> | '((1 1) (2) (1) (3 3)) |
> | > ([slice-by](#%28def._%28%28lib._racket%2Flist%2Fgrouping..rkt%29._slice-by%29%29) [<](generic-numbers.html#%28def._%28%28quote._~23~25kernel%29._~3c%29%29) '(1 2 3 3 4)) |
> | '((1 2 3) (3 4)) |

#### 4.10.10 Immutable Cyclic Data[🔗](#(part._.Immutable_.Cyclic_.Data) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([make-reader-graph](#%28def._%28%28quote._~23~25kernel%29._make-reader-graph%29%29) v) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns a value like v, with placeholders created by
[make-placeholder](#%28def._%28%28quote._~23~25kernel%29._make-placeholder%29%29) replaced with the values that they contain, and
with hash placeholders created by [make-hash-placeholder](#%28def._%28%28quote._~23~25kernel%29._make-hash-placeholder%29%29)
with an immutable hash table. No part of v is mutated; instead,
parts of v are copied as necessary to construct the resulting
graph, where at most one copy is created for any given value.

Since the copied values can be immutable, and since the copy is also
immutable, [make-reader-graph](#%28def._%28%28quote._~23~25kernel%29._make-reader-graph%29%29) can create cycles involving only
immutable pairs, vectors, boxes, and hash tables.

Only the following kinds of values are copied and traversed to detect
placeholders:

* pairs
* vectors, both mutable and immutable
* boxes, both mutable and immutable
* hash tables, both mutable and immutable
* instances of a [prefab](structures.html#%28tech._prefab%29) structure type
* placeholders created by [make-placeholder](#%28def._%28%28quote._~23~25kernel%29._make-placeholder%29%29) and
  [make-hash-placeholder](#%28def._%28%28quote._~23~25kernel%29._make-hash-placeholder%29%29)

Due to these restrictions, [make-reader-graph](#%28def._%28%28quote._~23~25kernel%29._make-reader-graph%29%29) creates exactly
the same sort of cyclic values as [read](Reading.html#%28def._%28%28quote._~23~25kernel%29._read%29%29).

Example:

> |  |  |  |  |  |
> | --- | --- | --- | --- | --- |
> | |  | | --- | | > ([let\*](let.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._let%2A%29%29) ([ph ([make-placeholder](#%28def._%28%28quote._~23~25kernel%29._make-placeholder%29%29) #f)] | | [x ([cons](#%28def._%28%28quote._~23~25kernel%29._cons%29%29) 1 ph)]) | | ([placeholder-set!](#%28def._%28%28quote._~23~25kernel%29._placeholder-set%21%29%29) ph x) | | ([make-reader-graph](#%28def._%28%28quote._~23~25kernel%29._make-reader-graph%29%29) x)) | |
> | #0='(1 . #0#) |

> |  |
> | --- |
> | procedure  ([placeholder?](#%28def._%28%28quote._~23~25kernel%29._placeholder~3f%29%29) v) -> [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns #t if v is a [placeholder](#%28tech._placeholder%29) created by
[make-placeholder](#%28def._%28%28quote._~23~25kernel%29._make-placeholder%29%29), #f otherwise.

> |  |
> | --- |
> | procedure  ([make-placeholder](#%28def._%28%28quote._~23~25kernel%29._make-placeholder%29%29) v) -> [placeholder?](#%28def._%28%28quote._~23~25kernel%29._placeholder~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns a [placeholder](#%28tech._placeholder%29) for use with [placeholder-set!](#%28def._%28%28quote._~23~25kernel%29._placeholder-set%21%29%29)
and [make-reader-graph](#%28def._%28%28quote._~23~25kernel%29._make-reader-graph%29%29). The v argument supplies the
initial value for the placeholder.

> |  |
> | --- |
> | procedure  ([placeholder-set!](#%28def._%28%28quote._~23~25kernel%29._placeholder-set%21%29%29) ph datum) -> [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | ph : [placeholder?](#%28def._%28%28quote._~23~25kernel%29._placeholder~3f%29%29) |
> | datum : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Changes the value of ph to v.

> |  |
> | --- |
> | procedure  ([placeholder-get](#%28def._%28%28quote._~23~25kernel%29._placeholder-get%29%29) ph) -> [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | ph : [placeholder?](#%28def._%28%28quote._~23~25kernel%29._placeholder~3f%29%29) |

Returns the value of ph.

> |  |
> | --- |
> | procedure  ([hash-placeholder?](#%28def._%28%28quote._~23~25kernel%29._hash-placeholder~3f%29%29) v) -> [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Returns #t if v is a [hash placeholder](#%28tech._hash._placeholder%29) created
by [make-hash-placeholder](#%28def._%28%28quote._~23~25kernel%29._make-hash-placeholder%29%29), #f otherwise.

> |  |
> | --- |
> | procedure  ([make-hash-placeholder](#%28def._%28%28quote._~23~25kernel%29._make-hash-placeholder%29%29) assocs) -> [hash-placeholder?](#%28def._%28%28quote._~23~25kernel%29._hash-placeholder~3f%29%29) |
> | assocs : ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)) |

Like [make-immutable-hash](hashtables.html#%28def._%28%28quote._~23~25kernel%29._make-immutable-hash%29%29), but produces a [hash placeholder](#%28tech._hash._placeholder%29)
for use with [make-reader-graph](#%28def._%28%28quote._~23~25kernel%29._make-reader-graph%29%29).

> |  |
> | --- |
> | procedure  ([make-hasheq-placeholder](#%28def._%28%28quote._~23~25kernel%29._make-hasheq-placeholder%29%29) assocs) -> [hash-placeholder?](#%28def._%28%28quote._~23~25kernel%29._hash-placeholder~3f%29%29) |
> | assocs : ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)) |

Like [make-immutable-hasheq](hashtables.html#%28def._%28%28quote._~23~25kernel%29._make-immutable-hasheq%29%29), but produces a [hash placeholder](#%28tech._hash._placeholder%29)
for use with [make-reader-graph](#%28def._%28%28quote._~23~25kernel%29._make-reader-graph%29%29).

> |  |
> | --- |
> | procedure  ([make-hasheqv-placeholder](#%28def._%28%28quote._~23~25kernel%29._make-hasheqv-placeholder%29%29) assocs) -> [hash-placeholder?](#%28def._%28%28quote._~23~25kernel%29._hash-placeholder~3f%29%29) |
> | assocs : ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)) |

Like [make-immutable-hasheqv](hashtables.html#%28def._%28%28quote._~23~25kernel%29._make-immutable-hasheqv%29%29), but produces a [hash placeholder](#%28tech._hash._placeholder%29)
for use with [make-reader-graph](#%28def._%28%28quote._~23~25kernel%29._make-reader-graph%29%29).

> |  |
> | --- |
> | procedure  ([make-hashalw-placeholder](#%28def._%28%28quote._~23~25kernel%29._make-hashalw-placeholder%29%29) assocs) -> [hash-placeholder?](#%28def._%28%28quote._~23~25kernel%29._hash-placeholder~3f%29%29) |
> | assocs : ([listof](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._listof%29%29) [pair?](#%28def._%28%28quote._~23~25kernel%29._pair~3f%29%29)) |

Like [make-immutable-hashalw](hashtables.html#%28def._%28%28quote._~23~25kernel%29._make-immutable-hashalw%29%29), but produces a [hash placeholder](#%28tech._hash._placeholder%29)
for use with [make-reader-graph](#%28def._%28%28quote._~23~25kernel%29._make-reader-graph%29%29).

Added in version 8.5.0.3 of package base.

[top](../index.html "up to the documentation top")  contents  [← prev](keywords.html "backward to \"4.9 Keywords\"")  [up](data.html "up to \"4 Datatypes\"")  [next ->](mpairs.html "forward to \"4.11 Mutable Pairs and Lists\"")