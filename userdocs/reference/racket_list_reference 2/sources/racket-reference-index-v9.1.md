|  |  |  |
| --- | --- | --- |
| ▼ |  | The Racket Reference |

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

On this page:

|  |
| --- |
| [The Racket Reference](#%28part._top%29) |

9.1

Racket

[top](../index.html "up to the documentation top")  contents  ← prev  [up](../index.html "up to the documentation top")  [next ->](model.html "forward to \"1 Language Model\"")

# The Racket Reference[🔗](#(part._top) "Link to here")ℹ

Matthew Flatt
and PLT

This manual defines the core Racket language and describes its
most prominent libraries. The companion manual [The Racket Guide](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=index.html&version=9.1) provides a
friendlier (though less precise and less complete) overview of the
language.

> > > The source of this manual is available on
> > > [GitHub](https://github.com/racket/racket/tree/master/pkgs/racket-doc/scribblings/reference).

|  |  |
| --- | --- |
| [#lang](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=Module_Syntax.html%23%2528part._hash-lang%2529&version=9.1) racket/base | package: [base](https://pkgs.racket-lang.org/package/base "Install this package using `raco pkg install base`") |
| [#lang](https://download.racket-lang.org/releases/9.1/doc/local-redirect/index.html?doc=guide&rel=Module_Syntax.html%23%2528part._hash-lang%2529&version=9.1) racket | |

Unless otherwise noted, the bindings defined in this manual are
exported by the racket/base and racket
languages.

> > > The racket/base library is much smaller than
> > > the racket library and will typically load faster.
> > >
> > > The racket library combines
> > > racket/base, [racket/bool](booleans.html#%28mod-path._racket%2Fbool%29), [racket/bytes](bytestrings.html#%28mod-path._racket%2Fbytes%29), [racket/class](mzlib_class.html), [racket/cmdline](Command-Line_Parsing.html), [racket/contract](contracts.html), [racket/dict](dicts.html), [racket/file](Filesystem.html#%28mod-path._racket%2Ffile%29), [racket/format](strings.html#%28mod-path._racket%2Fformat%29), [racket/function](procedures.html#%28mod-path._racket%2Ffunction%29), [racket/future](futures.html), [racket/include](include.html), [racket/list](pairs.html#%28mod-path._racket%2Flist%29), [racket/local](local.html), [racket/match](match.html), [racket/math](generic-numbers.html#%28mod-path._racket%2Fmath%29), [racket/path](More_Path_Utilities.html), [racket/place](places.html), [racket/port](port-lib.html), [racket/pretty](pretty-print.html), [racket/promise](Delayed_Evaluation.html), [racket/sequence](sequences.html#%28mod-path._racket%2Fsequence%29), [racket/set](sets.html), [racket/shared](shared.html), [racket/stream](streams.html), [racket/string](strings.html#%28mod-path._racket%2Fstring%29), [racket/system](subprocess.html#%28mod-path._racket%2Fsystem%29), [racket/tcp](tcp.html), [racket/udp](udp.html), [racket/unit](mzlib_unit.html), and [racket/vector](vectors.html#%28mod-path._racket%2Fvector%29).
> > > In addition, it re-exports [for-syntax](require.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._for-syntax%29%29) everything from
> > > racket/base.

|  |
| --- |
| [1 Language Model](model.html) |
| [1.1 Evaluation Model](eval-model.html) |
| [1.1.1 Sub-expression Evaluation and Continuations](eval-model.html#%28part._cont-model%29) |
| [1.1.2 Tail Position](eval-model.html#%28part._.Tail_.Position%29) |
| [1.1.3 Multiple Return Values](eval-model.html#%28part._values-model%29) |
| [1.1.4 Top-Level Variables](eval-model.html#%28part._.Top-.Level_.Variables%29) |
| [1.1.5 Objects and Imperative Update](eval-model.html#%28part._.Objects_and_.Imperative_.Update%29) |
| [1.1.6 Garbage Collection](eval-model.html#%28part._gc-model%29) |
| [1.1.7 Procedure Applications and Local Variables](eval-model.html#%28part._.Procedure_.Applications_and_.Local_.Variables%29) |
| [1.1.8 Variables and Locations](eval-model.html#%28part._vars-and-locs%29) |
| [1.1.9 Modules and Module-Level Variables](eval-model.html#%28part._module-eval-model%29) |
| [1.1.9.1 Phases](eval-model.html#%28part._module-phase%29) |
| [1.1.9.2 The Separate Compilation Guarantee](eval-model.html#%28part._separate-compilation%29) |
| [1.1.9.3 Cross-Phase Persistent Modules](eval-model.html#%28part._cross-phase._persistent-modules%29) |
| [1.1.9.4 Module Redeclarations](eval-model.html#%28part._module-redeclare%29) |
| [1.1.9.5 Submodules](eval-model.html#%28part._submodules%29) |
| [1.1.10 Continuation Frames and Marks](eval-model.html#%28part._mark-model%29) |
| [1.1.11 Prompts, Delimited Continuations, and Barriers](eval-model.html#%28part._prompt-model%29) |
| [1.1.12 Threads](eval-model.html#%28part._thread-model%29) |
| [1.1.13 Parameters](eval-model.html#%28part._parameter-model%29) |
| [1.1.14 Exceptions](eval-model.html#%28part._exn-model%29) |
| [1.1.15 Custodians](eval-model.html#%28part._custodian-model%29) |
| [1.2 Syntax Model](syntax-model.html) |
| [1.2.1 Identifiers, Binding, and Scopes](syntax-model.html#%28part._id-model%29) |
| [1.2.2 Syntax Objects](syntax-model.html#%28part._stxobj-model%29) |
| [1.2.3 Expansion (Parsing)](syntax-model.html#%28part._expansion%29) |
| [1.2.3.1 Fully Expanded Programs](syntax-model.html#%28part._fully-expanded%29) |
| [1.2.3.2 Expansion Steps](syntax-model.html#%28part._expand-steps%29) |
| [1.2.3.3 Expansion Context](syntax-model.html#%28part._expand-context-model%29) |
| [1.2.3.4 Introducing Bindings](syntax-model.html#%28part._intro-binding%29) |
| [1.2.3.5 Transformer Bindings](syntax-model.html#%28part._transformer-model%29) |
| [1.2.3.6 Local Binding Context](syntax-model.html#%28part._local-binding-context%29) |
| [1.2.3.7 Partial Expansion](syntax-model.html#%28part._partial-expansion%29) |
| [1.2.3.8 Internal Definitions](syntax-model.html#%28part._intdef-body%29) |
| [1.2.3.9 Module Expansion, Phases, and Visits](syntax-model.html#%28part._mod-parse%29) |
| [1.2.3.10 Macro-Introduced Bindings](syntax-model.html#%28part._macro-introduced-bindings%29) |
| [1.2.4 Compilation](syntax-model.html#%28part._compilation-model%29) |
| [1.2.5 Namespaces](syntax-model.html#%28part._namespace-model%29) |
| [1.2.6 Inferred Value Names](syntax-model.html#%28part._infernames%29) |
| [1.2.7 Cross-Phase Persistent Module Declarations](syntax-model.html#%28part._cross-phase._persistent-grammar%29) |
| [1.3 The Reader](reader.html) |
| [1.4 The Printer](printing.html) |
| [1.5 Implementations](implementations.html) |
|  |
| [2 Notation for Documentation](notation.html) |
| [2.1 Notation for Module Documentation](notation.html#%28part._.Notation_for_.Module_.Documentation%29) |
| [2.2 Notation for Syntactic Form Documentation](notation.html#%28part._.Notation_for_.Syntactic_.Form_.Documentation%29) |
| [2.3 Notation for Function Documentation](notation.html#%28part._.Notation_for_.Function_.Documentation%29) |
| [2.4 Notation for Structure Type Documentation](notation.html#%28part._.Notation_for_.Structure_.Type_.Documentation%29) |
| [2.5 Notation for Parameter Documentation](notation.html#%28part._.Notation_for_.Parameter_.Documentation%29) |
| [2.6 Notation for Other Documentation](notation.html#%28part._.Notation_for_.Other_.Documentation%29) |
|  |
| [3 Syntactic Forms](syntax.html) |
| [3.1 Modules: module, module\*, ...](module.html) |
| [3.2 Importing and Exporting: require and provide](require.html) |
| [3.2.1 Additional require Forms](require.html#%28part._.Additional_require_.Forms%29) |
| [3.2.2 Additional provide Forms](require.html#%28part._.Additional_provide_.Forms%29) |
| [3.3 Literals: quote and #%datum](quote.html) |
| [3.4 Expression Wrapper: #%expression](__expression.html) |
| [3.5 Variable References and #%top](__top.html) |
| [3.6 Locations: #%variable-reference](Locations____variable-reference.html) |
| [3.7 Procedure Applications and #%app](application.html) |
| [3.8 Procedure Expressions: lambda and case-lambda](lambda.html) |
| [3.9 Local Binding: let, let\*, letrec, ...](let.html) |
| [3.10 Local Definitions: local](local.html) |
| [3.11 Constructing Graphs: shared](shared.html) |
| [3.12 Conditionals: if, cond, and, and or](if.html) |
| [3.13 Dispatch: case](case.html) |
| [3.13.1 Variants of case](case.html#%28part._case%2Fequal%29) |
| [3.14 Definitions: define, define-syntax, ...](define.html) |
| [3.14.1 require Macros](define.html#%28part._require-syntax%29) |
| [3.14.2 provide Macros](define.html#%28part._provide-syntax%29) |
| [3.15 Sequencing: begin, begin0, and begin-for-syntax](begin.html) |
| [3.16 Guarded Evaluation: when and unless](when_unless.html) |
| [3.17 Assignment: set! and set!-values](set_.html) |
| [3.18 Iterations and Comprehensions: for, for/list, ...](for.html) |
| [3.18.1 Iteration and Comprehension Forms](for.html#%28part._.Iteration_and_.Comprehension_.Forms%29) |
| [3.18.2 Deriving New Iteration Forms](for.html#%28part._.Deriving_.New_.Iteration_.Forms%29) |
| [3.18.3 Iteration Expansion](for.html#%28part._.Iteration_.Expansion%29) |
| [3.18.4 Do Loops](for.html#%28part._.Do_.Loops%29) |
| [3.19 Continuation Marks: with-continuation-mark](wcm.html) |
| [3.20 Quasiquoting: quasiquote, unquote, and unquote-splicing](quasiquote.html) |
| [3.21 Syntax Quoting: quote-syntax](Syntax_Quoting__quote-syntax.html) |
| [3.22 Interaction Wrapper: #%top-interaction](__top-interaction.html) |
| [3.23 Blocks: block](block.html) |
| [3.24 Internal-Definition Limiting: #%stratified-body](stratified-body.html) |
| [3.25 Performance Hints: begin-encourage-inline](performance-hint.html) |
| [3.26 Importing Modules Lazily: lazy-require](lazy-require.html) |
|  |
| [4 Datatypes](data.html) |
| [4.1 Equality](Equality.html) |
| [4.1.1 Object Identity and Comparisons](Equality.html#%28part._model-eq%29) |
| [4.1.2 Equality and Hashing](Equality.html#%28part._.Equality_and_.Hashing%29) |
| [4.1.3 Implementing Equality for Custom Types](Equality.html#%28part._.Implementing_.Equality_for_.Custom_.Types%29) |
| [4.1.4 Honest Custom Equality](Equality.html#%28part._.Honest_.Custom_.Equality%29) |
| [4.1.5 Combining Hash Codes](Equality.html#%28part._.Combining_.Hash_.Codes%29) |
| [4.2 Booleans](booleans.html) |
| [4.2.1 Boolean Aliases](booleans.html#%28part._.Boolean_.Aliases%29) |
| [4.2.2 Mutability Predicates](booleans.html#%28part._.Mutability_.Predicates%29) |
| [4.3 Numbers](numbers.html) |
| [4.3.1 Number Types](number-types.html) |
| [4.3.2 Generic Numerics](generic-numbers.html) |
| [4.3.2.1 Arithmetic](generic-numbers.html#%28part._.Arithmetic%29) |
| [4.3.2.2 Number Comparison](generic-numbers.html#%28part._.Number_.Comparison%29) |
| [4.3.2.3 Powers and Roots](generic-numbers.html#%28part._.Powers_and_.Roots%29) |
| [4.3.2.4 Trigonometric Functions](generic-numbers.html#%28part._.Trigonometric_.Functions%29) |
| [4.3.2.5 Complex Numbers](generic-numbers.html#%28part._.Complex_.Numbers%29) |
| [4.3.2.6 Bitwise Operations](generic-numbers.html#%28part._.Bitwise_.Operations%29) |
| [4.3.2.7 Random Numbers](generic-numbers.html#%28part._.Random_.Numbers%29) |
| [4.3.2.8 Other Randomness Utilities](generic-numbers.html#%28part._.Other_.Randomness_.Utilities%29) |
| [4.3.2.9 Number-String Conversions](generic-numbers.html#%28part._.Number--.String_.Conversions%29) |
| [4.3.2.10 Extra Constants and Functions](generic-numbers.html#%28part._.Extra_.Constants_and_.Functions%29) |
| [4.3.3 Flonums](flonums.html) |
| [4.3.3.1 Flonum Arithmetic](flonums.html#%28part._.Flonum_.Arithmetic%29) |
| [4.3.3.2 Flonum Vectors](flonums.html#%28part._flvectors%29) |
| [4.3.4 Fixnums](fixnums.html) |
| [4.3.4.1 Fixnum Arithmetic](fixnums.html#%28part._.Fixnum_.Arithmetic%29) |
| [4.3.4.2 Fixnum Vectors](fixnums.html#%28part._fxvectors%29) |
| [4.3.4.3 Fixnum Range](fixnums.html#%28part._fxrange%29) |
| [4.3.5 Extflonums](extflonums.html) |
| [4.3.5.1 Extflonum Arithmetic](extflonums.html#%28part._.Extflonum_.Arithmetic%29) |
| [4.3.5.2 Extflonum Constants](extflonums.html#%28part._.Extflonum_.Constants%29) |
| [4.3.5.3 Extflonum Vectors](extflonums.html#%28part._extflvectors%29) |
| [4.3.5.4 Extflonum Byte Strings](extflonums.html#%28part._extflutils%29) |
| [4.4 Strings](strings.html) |
| [4.4.1 String Constructors, Selectors, and Mutators](strings.html#%28part._.String_.Constructors__.Selectors__and_.Mutators%29) |
| [4.4.2 String Comparisons](strings.html#%28part._.String_.Comparisons%29) |
| [4.4.3 String Conversions](strings.html#%28part._.String_.Conversions%29) |
| [4.4.4 Locale-Specific String Operations](strings.html#%28part._.Locale-.Specific_.String_.Operations%29) |
| [4.4.5 String Grapheme Clusters](strings.html#%28part._.String_.Grapheme_.Clusters%29) |
| [4.4.6 Additional String Functions](strings.html#%28part._.Additional_.String_.Functions%29) |
| [4.4.7 Converting Values to Strings](strings.html#%28part._format%29) |
| [4.5 Byte Strings](bytestrings.html) |
| [4.5.1 Byte String Constructors, Selectors, and Mutators](bytestrings.html#%28part._.Byte_.String_.Constructors__.Selectors__and_.Mutators%29) |
| [4.5.2 Byte String Comparisons](bytestrings.html#%28part._.Byte_.String_.Comparisons%29) |
| [4.5.3 Bytes to/from Characters, Decoding and Encoding](bytestrings.html#%28part._.Bytes_to_from_.Characters__.Decoding_and_.Encoding%29) |
| [4.5.4 Bytes to Bytes Encoding Conversion](bytestrings.html#%28part._.Bytes_to_.Bytes_.Encoding_.Conversion%29) |
| [4.5.5 Additional Byte String Functions](bytestrings.html#%28part._.Additional_.Byte_.String_.Functions%29) |
| [4.6 Characters](characters.html) |
| [4.6.1 Characters and Scalar Values](characters.html#%28part._.Characters_and_.Scalar_.Values%29) |
| [4.6.2 Character Comparisons](characters.html#%28part._.Character_.Comparisons%29) |
| [4.6.3 Classifications](characters.html#%28part._.Classifications%29) |
| [4.6.4 Character Conversions](characters.html#%28part._.Character_.Conversions%29) |
| [4.6.5 Character Grapheme-Cluster Streaming](characters.html#%28part._.Character_.Grapheme-.Cluster_.Streaming%29) |
| [4.7 Symbols](symbols.html) |
| [4.7.1 Additional Symbol Functions](symbols.html#%28part._.Additional_.Symbol_.Functions%29) |
| [4.8 Regular Expressions](regexp.html) |
| [4.8.1 Regexp Syntax](regexp.html#%28part._regexp-syntax%29) |
| [4.8.2 Additional Syntactic Constraints](regexp.html#%28part._.Additional_.Syntactic_.Constraints%29) |
| [4.8.3 Regexp Constructors](regexp.html#%28part._.Regexp_.Constructors%29) |
| [4.8.4 Regexp Matching](regexp.html#%28part._.Regexp_.Matching%29) |
| [4.8.5 Regexp Splitting](regexp.html#%28part._.Regexp_.Splitting%29) |
| [4.8.6 Regexp Substitution](regexp.html#%28part._.Regexp_.Substitution%29) |
| [4.9 Keywords](keywords.html) |
| [4.9.1 Additional Keyword Functions](keywords.html#%28part._.Additional_.Keyword_.Functions%29) |
| [4.10 Pairs and Lists](pairs.html) |
| [4.10.1 Pair Constructors and Selectors](pairs.html#%28part._.Pair_.Constructors_and_.Selectors%29) |
| [4.10.2 List Operations](pairs.html#%28part._.List_.Operations%29) |
| [4.10.3 List Iteration](pairs.html#%28part._.List_.Iteration%29) |
| [4.10.4 More List Iteration](pairs.html#%28part._.More_.List_.Iteration%29) |
| [4.10.5 List Filtering](pairs.html#%28part._.List_.Filtering%29) |
| [4.10.6 List Searching](pairs.html#%28part._.List_.Searching%29) |
| [4.10.7 Pair Accessor Shorthands](pairs.html#%28part._.Pair_.Accessor_.Shorthands%29) |
| [4.10.8 Additional List Functions and Synonyms](pairs.html#%28part._.Additional_.List_.Functions_and_.Synonyms%29) |
| [4.10.9 More List Grouping](pairs.html#%28part._.More_.List_.Grouping%29) |
| [4.10.10 Immutable Cyclic Data](pairs.html#%28part._.Immutable_.Cyclic_.Data%29) |
| [4.11 Mutable Pairs and Lists](mpairs.html) |
| [4.11.1 Mutable Pair Constructors and Selectors](mpairs.html#%28part._.Mutable_.Pair_.Constructors_and_.Selectors%29) |
| [4.12 Vectors](vectors.html) |
| [4.12.1 Additional Vector Functions](vectors.html#%28part._.Additional_.Vector_.Functions%29) |
| [4.13 Stencil Vectors](stencil_vectors.html) |
| [4.14 Boxes](boxes.html) |
| [4.15 Hash Tables](hashtables.html) |
| [4.15.1 Additional Hash Table Functions](hashtables.html#%28part._.Additional_.Hash_.Table_.Functions%29) |
| [4.16 Treelists](treelist.html) |
| [4.16.1 Immutable Treelists](treelist.html#%28part._.Immutable_.Treelists%29) |
| [4.16.2 Mutable Treelists](treelist.html#%28part._.Mutable_.Treelists%29) |
| [4.17 Sequences and Streams](sequences_streams.html) |
| [4.17.1 Sequences](sequences.html) |
| [4.17.1.1 Sequence Predicate and Constructors](sequences.html#%28part._.Sequence_.Predicate_and_.Constructors%29) |
| [4.17.1.2 Sequence Conversion](sequences.html#%28part._.Sequence_.Conversion%29) |
| [4.17.1.3 Additional Sequence Operations](sequences.html#%28part._more-sequences%29) |
| [4.17.1.3.1 Additional Sequence Constructors and Functions](sequences.html#%28part._.Additional_.Sequence_.Constructors_and_.Functions%29) |
| [4.17.2 Streams](streams.html) |
| [4.17.3 Generators](Generators.html) |
| [4.18 Dictionaries](dicts.html) |
| [4.18.1 Dictionary Predicates and Contracts](dicts.html#%28part._.Dictionary_.Predicates_and_.Contracts%29) |
| [4.18.2 Generic Dictionary Interface](dicts.html#%28part._.Generic_.Dictionary_.Interface%29) |
| [4.18.2.1 Primitive Dictionary Methods](dicts.html#%28part._primitive-dict-methods%29) |
| [4.18.2.2 Derived Dictionary Methods](dicts.html#%28part._derived-dict-methods%29) |
| [4.18.3 Dictionary Sequences](dicts.html#%28part._.Dictionary_.Sequences%29) |
| [4.18.4 Contracted Dictionaries](dicts.html#%28part._.Contracted_.Dictionaries%29) |
| [4.18.5 Custom Hash Tables](dicts.html#%28part._.Custom_.Hash_.Tables%29) |
| [4.18.6 Passing Keyword Arguments in Dictionaries](dicts.html#%28part._.Passing_.Keyword_.Arguments_in_.Dictionaries%29) |
| [4.19 Sets](sets.html) |
| [4.19.1 Hash Sets](sets.html#%28part._.Hash_.Sets%29) |
| [4.19.2 Set Predicates and Contracts](sets.html#%28part._.Set_.Predicates_and_.Contracts%29) |
| [4.19.3 Generic Set Interface](sets.html#%28part._.Generic_.Set_.Interface%29) |
| [4.19.3.1 Set Methods](sets.html#%28part._set-methods%29) |
| [4.19.4 Custom Hash Sets](sets.html#%28part._.Custom_.Hash_.Sets%29) |
| [4.20 Procedures](procedures.html) |
| [4.20.1 Keywords and Arity](procedures.html#%28part._.Keywords_and_.Arity%29) |
| [4.20.2 Reflecting on Primitives](procedures.html#%28part._.Reflecting_on_.Primitives%29) |
| [4.20.3 Additional Higher-Order Functions](procedures.html#%28part._.Additional_.Higher-.Order_.Functions%29) |
| [4.21 Void](void.html) |
| [4.22 Undefined](undefined.html) |
|  |
| [5 Structures](structures.html) |
| [5.1 Defining Structure Types: struct](define-struct.html) |
| [5.2 Creating Structure Types](creatingmorestructs.html) |
| [5.3 Structure Type Properties](structprops.html) |
| [5.4 Generic Interfaces](struct-generics.html) |
| [5.5 Copying and Updating Structures](struct-copy.html) |
| [5.6 Structure Utilities](structutils.html) |
| [5.6.1 Additional Structure Utilities](structutils.html#%28part._.Additional_.Structure_.Utilities%29) |
| [5.7 Structure Type Transformer Binding](structinfo.html) |
|  |
| [6 Classes and Objects](mzlib_class.html) |
| [6.1 Creating Interfaces](createinterface.html) |
| [6.2 Creating Classes](createclass.html) |
| [6.2.1 Initialization Variables](createclass.html#%28part._clinitvars%29) |
| [6.2.2 Fields](createclass.html#%28part._clfields%29) |
| [6.2.3 Methods](createclass.html#%28part._clmethods%29) |
| [6.2.3.1 Method Definitions](createclass.html#%28part._clmethoddefs%29) |
| [6.2.3.2 Inherited and Superclass Methods](createclass.html#%28part._classinherit%29) |
| [6.2.3.3 Internal and External Names](createclass.html#%28part._extnames%29) |
| [6.3 Creating Objects](objcreation.html) |
| [6.4 Field and Method Access](ivaraccess.html) |
| [6.4.1 Methods](ivaraccess.html#%28part._methodcalls%29) |
| [6.4.2 Fields](ivaraccess.html#%28part._.Fields%29) |
| [6.4.3 Generics](ivaraccess.html#%28part._.Generics%29) |
| [6.5 Mixins](mixins.html) |
| [6.6 Traits](trait.html) |
| [6.7 Object and Class Contracts](Object_and_Class_Contracts.html) |
| [6.8 Object Equality and Hashing](objectequality.html) |
| [6.9 Object Serialization](objectserialize.html) |
| [6.10 Object Printing](objectprinting.html) |
| [6.11 Object, Class, and Interface Utilities](objectutils.html) |
| [6.12 Surrogates](Surrogates.html) |
|  |
| [7 Units](mzlib_unit.html) |
| [7.1 Creating Units](creatingunits.html) |
| [7.2 Invoking Units](invokingunits.html) |
| [7.3 Linking Units and Creating Compound Units](compoundunits.html) |
| [7.4 Inferred Linking](linkinference.html) |
| [7.5 Generating A Unit from Context](Generating_A_Unit_from_Context.html) |
| [7.6 Structural Matching](Structural_Matching.html) |
| [7.7 Extending the Syntax of Signatures](define-sig-form.html) |
| [7.8 Unit Utilities](Unit_Utilities.html) |
| [7.9 Unit Contracts](unitcontracts.html) |
| [7.10 Single-Unit Modules](single-unit.html) |
| [7.11 Single-Signature Modules](Single-Signature_Modules.html) |
| [7.12 Transformer Helpers](Transformer_Helpers.html) |
|  |
| [8 Contracts](contracts.html) |
| [8.1 Data-structure Contracts](data-structure-contracts.html) |
| [8.2 Function Contracts](function-contracts.html) |
| [8.3 Parametric Contracts](parametric-contracts.html) |
| [8.4 Lazy Data-structure Contracts](Lazy_Data-structure_Contracts.html) |
| [8.5 Structure Type Property Contracts](Structure_Type_Property_Contracts.html) |
| [8.6 Attaching Contracts to Values](attaching-contracts-to-values.html) |
| [8.6.1 Nested Contract Boundaries](attaching-contracts-to-values.html#%28part._.Nested_.Contract_.Boundaries%29) |
| [8.6.2 Low-level Contract Boundaries](attaching-contracts-to-values.html#%28part._.Low-level_.Contract_.Boundaries%29) |
| [8.7 Building New Contract Combinators](Building_New_Contract_Combinators.html) |
| [8.7.1 Blame Objects](Building_New_Contract_Combinators.html#%28part._.Blame_.Objects%29) |
| [8.7.2 Contracts as structs](Building_New_Contract_Combinators.html#%28part._.Contracts_as_structs%29) |
| [8.7.3 Obligation Information in Check Syntax](Building_New_Contract_Combinators.html#%28part._.Obligation_.Information_in_.Check_.Syntax%29) |
| [8.7.4 Utilities for Building New Combinators](Building_New_Contract_Combinators.html#%28part._.Utilities_for_.Building_.New_.Combinators%29) |
| [8.8 Contract Utilities](contract-utilities.html) |
| [8.9 racket/contract/base](racket_contract_base.html) |
| [8.10 Collapsible Contracts](collapsible.html) |
| [8.11 Legacy Contracts](Legacy_Contracts.html) |
| [8.12 Random generation](Random_generation.html) |
|  |
| [9 Pattern Matching](match.html) |
| [9.1 Additional Matching Forms](match.html#%28part._.Additional_.Matching_.Forms%29) |
| [9.2 Extending match](match.html#%28part._.Extending_match%29) |
| [9.3 Library Extensions](match.html#%28part._.Library_.Extensions%29) |
|  |
| [10 Control Flow](control.html) |
| [10.1 Multiple Values](values.html) |
| [10.2 Exceptions](exns.html) |
| [10.2.1 Error Message Conventions](exns.html#%28part._err-msg-conventions%29) |
| [10.2.2 Raising Exceptions](exns.html#%28part._errorproc%29) |
| [10.2.3 Handling Exceptions](exns.html#%28part._.Handling_.Exceptions%29) |
| [10.2.4 Configuring Default Handling](exns.html#%28part._.Configuring_.Default_.Handling%29) |
| [10.2.5 Built-in Exception Types](exns.html#%28part._.Built-in_.Exception_.Types%29) |
| [10.2.6 Additional Exception Functions](exns.html#%28part._.Additional_.Exception_.Functions%29) |
| [10.2.7 Realms and Error Message Adjusters](exns.html#%28part._err-realm%29) |
| [10.3 Delayed Evaluation](Delayed_Evaluation.html) |
| [10.3.1 Additional Promise Kinds](Delayed_Evaluation.html#%28part._.Additional_.Promise_.Kinds%29) |
| [10.4 Continuations](cont.html) |
| [10.4.1 Additional Control Operators](cont.html#%28part._.Additional_.Control_.Operators%29) |
| [10.5 Continuation Marks](contmarks.html) |
| [10.6 Breaks](breakhandler.html) |
| [10.7 Exiting](Exiting.html) |
| [10.8 Black-Box Procedure](black-box.html) |
| [10.9 Unreachable Expressions](unreachable.html) |
| [10.9.1 Customized Unreachable Reporting](unreachable.html#%28part._with-unreachable%29) |
|  |
| [11 Concurrency and Parallelism](concurrency.html) |
| [11.1 Threads](threads.html) |
| [11.1.1 Creating Threads](threads.html#%28part._.Creating_.Threads%29) |
| [11.1.2 Suspending, Resuming, and Killing Threads](threads.html#%28part._threadkill%29) |
| [11.1.3 Synchronizing Thread State](threads.html#%28part._threadsync%29) |
| [11.1.4 Thread Mailboxes](threads.html#%28part._threadmbox%29) |
| [11.1.5 Parallel Thread Pools](threads.html#%28part._threadpool%29) |
| [11.2 Synchronization](all-sync.html) |
| [11.2.1 Events](sync.html) |
| [11.2.2 Channels](channel.html) |
| [11.2.3 Semaphores](semaphore.html) |
| [11.2.4 Buffered Asynchronous Channels](async-channel.html) |
| [11.2.4.1 Creating and Using Asynchronous Channels](async-channel.html#%28part._.Creating_and_.Using_.Asynchronous_.Channels%29) |
| [11.2.4.2 Contracts and Impersonators on Asynchronous Channels](async-channel.html#%28part._.Contracts_and_.Impersonators_on_.Asynchronous_.Channels%29) |
| [11.3 Thread-Local Storage](thread-local-storage.html) |
| [11.3.1 Thread Cells](threadcells.html) |
| [11.3.2 Parameters](parameters.html) |
| [11.4 Futures](futures.html) |
| [11.4.1 Creating and Touching Futures](futures.html#%28part._.Creating_and_.Touching_.Futures%29) |
| [11.4.2 Future Semaphores](futures.html#%28part._.Future_.Semaphores%29) |
| [11.4.3 Future Performance Logging](futures.html#%28part._future-logging%29) |
| [11.5 Places](places.html) |
| [11.5.1 Using Places](places.html#%28part._places-api%29) |
| [11.5.2 Syntactic Support for Using Places](places.html#%28part._places-syntax%29) |
| [11.5.3 Places Logging](places.html#%28part._place-logging%29) |
| [11.6 Engines](engine.html) |
| [11.7 Machine Memory Order](memory-order.html) |
|  |
| [12 Macros](Macros.html) |
| [12.1 Pattern-Based Syntax Matching](stx-patterns.html) |
| [12.2 Syntax Object Content](stxops.html) |
| [12.2.1 Syntax Object Source Locations](stxops.html#%28part._.Syntax_.Object_.Source_.Locations%29) |
| [12.3 Syntax Object Bindings](stxcmp.html) |
| [12.4 Syntax Transformers](stxtrans.html) |
| [12.4.1 require Transformers](stxtrans.html#%28part._require-trans%29) |
| [12.4.2 provide Transformers](stxtrans.html#%28part._provide-trans%29) |
| [12.4.3 Keyword-Argument Conversion Introspection](stxtrans.html#%28part._keyword-trans%29) |
| [12.4.4 Portal Syntax Bindings](stxtrans.html#%28part._portal-syntax%29) |
| [12.5 Syntax Parameters](stxparam.html) |
| [12.5.1 Syntax Parameter Inspection](stxparam.html#%28part._.Syntax_.Parameter_.Inspection%29) |
| [12.6 Local Binding with Splicing Body](splicing.html) |
| [12.7 Syntax Object Properties](stxprops.html) |
| [12.8 Syntax Taints](stxcerts.html) |
| [12.9 Expanding Top-Level Forms](Expanding_Top-Level_Forms.html) |
| [12.9.1 Information on Expanded Modules](Expanding_Top-Level_Forms.html#%28part._modinfo%29) |
| [12.10 Serializing Syntax](Serializing_Syntax.html) |
| [12.11 File Inclusion](include.html) |
| [12.12 Syntax Utilities](syntax-util.html) |
| [12.12.1 Creating formatted identifiers](syntax-util.html#%28part._.Creating_formatted_identifiers%29) |
| [12.12.2 Pattern variables](syntax-util.html#%28part._.Pattern_variables%29) |
| [12.12.3 Error reporting](syntax-util.html#%28part._.Error_reporting%29) |
| [12.12.4 Recording disappeared uses](syntax-util.html#%28part._.Recording_disappeared_uses%29) |
| [12.12.5 Miscellaneous utilities](syntax-util.html#%28part._.Miscellaneous_utilities%29) |
| [12.13 Phase and Space Utilities](phase_space.html) |
|  |
| [13 Input and Output](input-and-output.html) |
| [13.1 Ports](ports.html) |
| [13.1.1 Encodings and Locales](encodings.html) |
| [13.1.2 Managing Ports](port-ops.html) |
| [13.1.3 Port Buffers and Positions](port-buffers.html) |
| [13.1.4 Counting Positions, Lines, and Columns](linecol.html) |
| [13.1.5 File Ports](file-ports.html) |
| [13.1.6 String Ports](stringport.html) |
| [13.1.7 Pipes](pipeports.html) |
| [13.1.8 Structures as Ports](portstructs.html) |
| [13.1.9 Custom Ports](customport.html) |
| [13.1.10 More Port Constructors, Procedures, and Events](port-lib.html) |
| [13.1.10.1 Port String and List Conversions](port-lib.html#%28part._.Port_.String_and_.List_.Conversions%29) |
| [13.1.10.2 Creating Ports](port-lib.html#%28part._.Creating_.Ports%29) |
| [13.1.10.3 Port Events](port-lib.html#%28part._.Port_.Events%29) |
| [13.1.10.4 Copying Streams](port-lib.html#%28part._.Copying_.Streams%29) |
| [13.2 Byte and String Input](Byte_and_String_Input.html) |
| [13.3 Byte and String Output](Byte_and_String_Output.html) |
| [13.4 Reading](Reading.html) |
| [13.5 Writing](Writing.html) |
| [13.6 Pretty Printing](pretty-print.html) |
| [13.6.1 Basic Pretty-Print Options](pretty-print.html#%28part._.Basic_.Pretty-.Print_.Options%29) |
| [13.6.2 Per-Symbol Special Printing](pretty-print.html#%28part._.Per-.Symbol_.Special_.Printing%29) |
| [13.6.3 Line-Output Hook](pretty-print.html#%28part._.Line-.Output_.Hook%29) |
| [13.6.4 Value Output Hook](pretty-print.html#%28part._.Value_.Output_.Hook%29) |
| [13.6.5 Additional Custom-Output Support](pretty-print.html#%28part._.Additional_.Custom-.Output_.Support%29) |
| [13.7 Reader Extension](Reader_Extension.html) |
| [13.7.1 Readtables](readtables.html) |
| [13.7.2 Reader-Extension Procedures](reader-procs.html) |
| [13.7.3 Special Comments](special-comments.html) |
| [13.8 Printer Extension](Printer_Extension.html) |
| [13.9 Serialization](serialization.html) |
| [13.9.1 Serialization Structures](serialization.html#%28part._.Serialization_.Structures%29) |
| [13.10 Fast-Load Serialization](fasl.html) |
| [13.11 Cryptographic Hashing](sha.html) |
|  |
| [14 Reflection and Security](security.html) |
| [14.1 Namespaces](Namespaces.html) |
| [14.2 Evaluation and Compilation](eval.html) |
| [14.3 The racket/load Language](load-lang.html) |
| [14.4 Module Names and Loading](Module_Names_and_Loading.html) |
| [14.4.1 Resolving Module Names](Module_Names_and_Loading.html#%28part._modnameresolver%29) |
| [14.4.2 Compiled Modules and References](Module_Names_and_Loading.html#%28part._modpathidx%29) |
| [14.4.3 Dynamic Module Access](Module_Names_and_Loading.html#%28part._dynreq%29) |
| [14.4.4 Module Cache](Module_Names_and_Loading.html#%28part._modcache%29) |
| [14.5 Impersonators and Chaperones](chaperones.html) |
| [14.5.1 Impersonator Constructors](chaperones.html#%28part._.Impersonator_.Constructors%29) |
| [14.5.2 Chaperone Constructors](chaperones.html#%28part._.Chaperone_.Constructors%29) |
| [14.5.3 Impersonator Properties](chaperones.html#%28part._.Impersonator_.Properties%29) |
| [14.6 Security Guards](securityguards.html) |
| [14.7 Custodians](custodians.html) |
| [14.8 Thread Groups](threadgroups.html) |
| [14.9 Structure Inspectors](inspectors.html) |
| [14.10 Code Inspectors](modprotect.html) |
| [14.11 Plumbers](plumbers.html) |
| [14.12 Sandboxed Evaluation](Sandboxed_Evaluation.html) |
| [14.12.1 Security Considerations](Sandboxed_Evaluation.html#%28part._.Security_.Considerations%29) |
| [14.12.2 Customizing Evaluators](Sandboxed_Evaluation.html#%28part._.Customizing_.Evaluators%29) |
| [14.12.3 Interacting with Evaluators](Sandboxed_Evaluation.html#%28part._.Interacting_with_.Evaluators%29) |
| [14.12.4 Miscellaneous](Sandboxed_Evaluation.html#%28part._.Miscellaneous%29) |
| [14.13 The racket/repl Library](repl-module.html) |
| [14.14 Linklets and the Core Compiler](linklets.html) |
| [14.15 Deprecation](Deprecation.html) |
| [14.15.1 Deprecated Aliases](Deprecation.html#%28part._.Deprecated_.Aliases%29) |
| [14.15.2 Deprecated Alias Transformers](Deprecation.html#%28part._.Deprecated_.Alias_.Transformers%29) |
|  |
| [15 Operating System](os.html) |
| [15.1 Paths](pathutils.html) |
| [15.1.1 Manipulating Paths](Manipulating_Paths.html) |
| [15.1.2 More Path Utilities](More_Path_Utilities.html) |
| [15.1.3 Unix and Mac OS Paths](unixpaths.html) |
| [15.1.3.1 Unix Path Representation](unixpaths.html#%28part._unixpathrep%29) |
| [15.1.4 Windows Paths](windowspaths.html) |
| [15.1.4.1 Windows Path Representation](windowspaths.html#%28part._windowspathrep%29) |
| [15.2 Filesystem](Filesystem.html) |
| [15.2.1 Locating Paths](Filesystem.html#%28part._findpaths%29) |
| [15.2.2 Files](Filesystem.html#%28part._fileutils%29) |
| [15.2.3 Directories](Filesystem.html#%28part._directories%29) |
| [15.2.4 Detecting Filesystem Changes](Filesystem.html#%28part._filesystem-change%29) |
| [15.2.5 Declaring Paths Needed at Run Time](Filesystem.html#%28part._runtime-path%29) |
| [15.2.6 More File and Directory Utilities](Filesystem.html#%28part._file-lib%29) |
| [15.3 Networking](networking.html) |
| [15.3.1 TCP](tcp.html) |
| [15.3.2 UDP](udp.html) |
| [15.4 Processes](subprocess.html) |
| [15.4.1 Simple Subprocesses](subprocess.html#%28part._.Simple_.Subprocesses%29) |
| [15.5 Logging](logging.html) |
| [15.5.1 Creating Loggers](logging.html#%28part._.Creating_.Loggers%29) |
| [15.5.2 Logging Events](logging.html#%28part._.Logging_.Events%29) |
| [15.5.3 Receiving Logged Events](logging.html#%28part._receiving-logged-events%29) |
| [15.5.4 Additional Logging Functions](logging.html#%28part._.Additional_.Logging_.Functions%29) |
| [15.6 Time](time.html) |
| [15.6.1 Date Utilities](time.html#%28part._date-string%29) |
| [15.7 Environment Variables](envvars.html) |
| [15.8 Environment and Runtime Information](runtime.html) |
| [15.9 Command-Line Parsing](Command-Line_Parsing.html) |
| [15.10 Additional Operating System Functions](os-lib.html) |
|  |
| [16 Memory Management](memory.html) |
| [16.1 Weak Boxes](weakbox.html) |
| [16.2 Ephemerons](ephemerons.html) |
| [16.3 Wills and Executors](willexecutor.html) |
| [16.4 Garbage Collection](garbagecollection.html) |
| [16.5 Phantom Byte Strings](phantom-bytes.html) |
|  |
| [17 Unsafe Operations](unsafe.html) |
| [17.1 Unsafe Numeric Operations](unsafe.html#%28part._.Unsafe_.Numeric_.Operations%29) |
| [17.2 Unsafe Character Operations](unsafe.html#%28part._.Unsafe_.Character_.Operations%29) |
| [17.3 Unsafe Compound-Data Operations](unsafe.html#%28part._.Unsafe._.Data._.Extraction%29) |
| [17.4 Unsafe Extflonum Operations](unsafe.html#%28part._unsafeextfl%29) |
| [17.5 Unsafe Impersonators and Chaperones](unsafe.html#%28part._.Unsafe_.Impersonators_and_.Chaperones%29) |
| [17.6 Unsafe Assertions](unsafe.html#%28part._unsafeassert%29) |
| [17.7 Unsafe Structure Type Properties](unsafe.html#%28part._unsafe-struct-type-prop%29) |
| [17.8 Unsafe Undefined](unsafe.html#%28part._unsafe-undefined%29) |
|  |
| [18 Running Racket](running.html) |
| [18.1 Running Racket or GRacket](running-sa.html) |
| [18.1.1 Initialization](running-sa.html#%28part._init-actions%29) |
| [18.1.2 Exit Status](running-sa.html#%28part._exit-status%29) |
| [18.1.3 Init Libraries](running-sa.html#%28part._.Init_.Libraries%29) |
| [18.1.4 Command Line](running-sa.html#%28part._mz-cmdline%29) |
| [18.1.5 Language Run-Time Configuration](running-sa.html#%28part._configure-runtime%29) |
| [18.1.6 Language Expand Configuration](running-sa.html#%28part._configure-expand%29) |
| [18.2 Libraries and Collections](collects.html) |
| [18.2.1 Collection Search Configuration](collects.html#%28part._collects-search%29) |
| [18.2.2 Collection Links](collects.html#%28part._links-file%29) |
| [18.2.3 Collection Paths and Parameters](collects.html#%28part._collects-api%29) |
| [18.3 Interactive Help](Interactive_Help.html) |
| [18.4 Interaction Configuration](interaction-info.html) |
| [18.5 Interactive Module Loading](interactive.html) |
| [18.5.1 Entering Modules](interactive.html#%28part._enter%29) |
| [18.5.2 Loading and Reloading Modules](interactive.html#%28part._rerequire%29) |
| [18.6 Debugging](debugging.html) |
| [18.6.1 Tracing](debugging.html#%28part._.Tracing%29) |
| [18.7 Controlling and Inspecting Compilation](compiler.html) |
| [18.7.1 Compilation Modes](compiler.html#%28part._compiler-modes%29) |
| [18.7.1.1 BC Compilation Modes](compiler.html#%28part._3m-compiler-modes%29) |
| [18.7.1.2 CS Compilation Modes](compiler.html#%28part._cs-compiler-modes%29) |
| [18.7.2 Inspecting Compiler Passes](compiler.html#%28part._compiler-inspect%29) |
| [18.8 Kernel Forms and Functions](Kernel_Forms_and_Functions.html) |
|  |
| [Bibliography](doc-bibliography.html) |
|  |
| [Index](doc-index.html) |

[top](../index.html "up to the documentation top")  contents  ← prev  [up](../index.html "up to the documentation top")  [next ->](model.html "forward to \"1 Language Model\"")