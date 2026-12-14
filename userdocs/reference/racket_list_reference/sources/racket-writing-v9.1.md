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
| ▼ | 13 | [Input and Output](input-and-output.html) |

|  |  |
| --- | --- |
| 13.1 | [Ports](ports.html) |
| 13.2 | [Byte and String Input](Byte_and_String_Input.html) |
| 13.3 | [Byte and String Output](Byte_and_String_Output.html) |
| 13.4 | [Reading](Reading.html) |
| 13.5 | Writing |
| 13.6 | [Pretty Printing](pretty-print.html) |
| 13.7 | [Reader Extension](Reader_Extension.html) |
| 13.8 | [Printer Extension](Printer_Extension.html) |
| 13.9 | [Serialization](serialization.html) |
| 13.10 | [Fast-Load Serialization](fasl.html) |
| 13.11 | [Cryptographic Hashing](sha.html) |

On this page:

|  |
| --- |
| [write](#%28def._%28%28quote._~23~25kernel%29._write%29%29) |
| [display](#%28def._%28%28quote._~23~25kernel%29._display%29%29) |
| [print](#%28def._%28%28quote._~23~25kernel%29._print%29%29) |
| [writeln](#%28def._%28%28lib._racket%2Fprivate%2Fmisc..rkt%29._writeln%29%29) |
| [displayln](#%28def._%28%28lib._racket%2Fprivate%2Fmisc..rkt%29._displayln%29%29) |
| [println](#%28def._%28%28lib._racket%2Fprivate%2Fmisc..rkt%29._println%29%29) |
| [fprintf](#%28def._%28%28quote._~23~25kernel%29._fprintf%29%29) |
| [printf](#%28def._%28%28quote._~23~25kernel%29._printf%29%29) |
| [eprintf](#%28def._%28%28quote._~23~25kernel%29._eprintf%29%29) |
| [format](#%28def._%28%28quote._~23~25kernel%29._format%29%29) |
| [print-pair-curly-braces](#%28def._%28%28quote._~23~25kernel%29._print-pair-curly-braces%29%29) |
| [print-mpair-curly-braces](#%28def._%28%28quote._~23~25kernel%29._print-mpair-curly-braces%29%29) |
| [print-unreadable](#%28def._%28%28quote._~23~25kernel%29._print-unreadable%29%29) |
| [print-graph](#%28def._%28%28quote._~23~25kernel%29._print-graph%29%29) |
| [print-struct](#%28def._%28%28quote._~23~25kernel%29._print-struct%29%29) |
| [print-box](#%28def._%28%28quote._~23~25kernel%29._print-box%29%29) |
| [print-vector-length](#%28def._%28%28quote._~23~25kernel%29._print-vector-length%29%29) |
| [print-hash-table](#%28def._%28%28quote._~23~25kernel%29._print-hash-table%29%29) |
| [print-boolean-long-form](#%28def._%28%28quote._~23~25kernel%29._print-boolean-long-form%29%29) |
| [print-reader-abbreviations](#%28def._%28%28quote._~23~25kernel%29._print-reader-abbreviations%29%29) |
| [print-as-expression](#%28def._%28%28quote._~23~25kernel%29._print-as-expression%29%29) |
| [print-syntax-width](#%28def._%28%28quote._~23~25kernel%29._print-syntax-width%29%29) |
| [print-value-columns](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._print-value-columns%29%29) |
| [current-write-relative-directory](#%28def._%28%28quote._~23~25kernel%29._current-write-relative-directory%29%29) |
| [port-write-handler](#%28def._%28%28quote._~23~25kernel%29._port-write-handler%29%29) |
| [port-display-handler](#%28def._%28%28quote._~23~25kernel%29._port-display-handler%29%29) |
| [port-print-handler](#%28def._%28%28quote._~23~25kernel%29._port-print-handler%29%29) |
| [global-port-print-handler](#%28def._%28%28quote._~23~25kernel%29._global-port-print-handler%29%29) |
| [default-global-port-print-handler](#%28def._%28%28quote._~23~25kernel%29._default-global-port-print-handler%29%29) |

Racket

[top](../index.html "up to the documentation top")  contents  [← prev](Reading.html "backward to \"13.4 Reading\"")  [up](input-and-output.html "up to \"13 Input and Output\"")  [next →](pretty-print.html "forward to \"13.6 Pretty Printing\"")

### 13.5 Writing[🔗](#(part._.Writing) "Link to here")ℹ

> |  |
> | --- |
> | procedure  ([write](#%28def._%28%28quote._~23~25kernel%29._write%29%29) datum [out]) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | datum : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | out : [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) = ([current-output-port](port-ops.html#%28def._%28%28quote._~23~25kernel%29._current-output-port%29%29)) |

Writes datum to out, normally in such a way that
instances of core datatypes can be read back in. If out has a
handler associated to it via [port-write-handler](#%28def._%28%28quote._~23~25kernel%29._port-write-handler%29%29), then the
handler is called. Otherwise, the [default printer](printing.html) is used (in
[write](#%28def._%28%28quote._~23~25kernel%29._write%29%29) mode), as configured by various parameters.

See [The Printer](printing.html) for more information about the default
printer. In particular, note that [write](#%28def._%28%28quote._~23~25kernel%29._write%29%29) may require memory
proportional to the depth of the value being printed, due to the
initial cycle check.

Examples:

> |  |
> | --- |
> | > ([write](#%28def._%28%28quote._~23~25kernel%29._write%29%29) 'hi) |
> | hi |
> | > ([write](#%28def._%28%28quote._~23~25kernel%29._write%29%29) ([lambda](lambda.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._lambda%29%29) (n) n)) |
> | #<procedure> |
> | > ([define](define.html#%28form._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._define%29%29) o ([open-output-string](stringport.html#%28def._%28%28quote._~23~25kernel%29._open-output-string%29%29))) |
> | > ([write](#%28def._%28%28quote._~23~25kernel%29._write%29%29) "hello" o) |
> | > ([get-output-string](stringport.html#%28def._%28%28quote._~23~25kernel%29._get-output-string%29%29) o) |
> | "\"hello\"" |

> |  |
> | --- |
> | procedure  ([display](#%28def._%28%28quote._~23~25kernel%29._display%29%29) datum [out]) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | datum : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | out : [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) = ([current-output-port](port-ops.html#%28def._%28%28quote._~23~25kernel%29._current-output-port%29%29)) |

Displays datum to out, similar to [write](#%28def._%28%28quote._~23~25kernel%29._write%29%29),
but usually in such a way that byte- and character-based datatypes are
written as raw bytes or characters. If out has a handler
associated to it via [port-display-handler](#%28def._%28%28quote._~23~25kernel%29._port-display-handler%29%29), then the handler
is called. Otherwise, the [default printer](printing.html) is used (in [display](#%28def._%28%28quote._~23~25kernel%29._display%29%29)
mode), as configured by various parameters.

See [The Printer](printing.html) for more information about the default
printer. In particular, note that [display](#%28def._%28%28quote._~23~25kernel%29._display%29%29) may require memory
proportional to the depth of the value being printed, due to the
initial cycle check.

> |  |
> | --- |
> | procedure  ([print](#%28def._%28%28quote._~23~25kernel%29._print%29%29) datum [out quote-depth]) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | datum : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | out : [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) = ([current-output-port](port-ops.html#%28def._%28%28quote._~23~25kernel%29._current-output-port%29%29)) |
> | quote-depth : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 0 1) = 0 |

Prints datum to out. If out has a handler
associated to it via [port-print-handler](#%28def._%28%28quote._~23~25kernel%29._port-print-handler%29%29), then the handler is
called. Otherwise, the handler specified by
[global-port-print-handler](#%28def._%28%28quote._~23~25kernel%29._global-port-print-handler%29%29) is called; the default handler uses
the [default printer](printing.html) in [print](#%28def._%28%28quote._~23~25kernel%29._print%29%29) mode.

The optional quote-depth argument adjusts printing when the
[print-as-expression](#%28def._%28%28quote._~23~25kernel%29._print-as-expression%29%29) parameter is set to #t. In that
case, quote-depth specifies the starting quote depth for
printing datum.

The rationale for providing [print](#%28def._%28%28quote._~23~25kernel%29._print%29%29) is that [display](#%28def._%28%28quote._~23~25kernel%29._display%29%29)
and [write](#%28def._%28%28quote._~23~25kernel%29._write%29%29) both have specific output conventions, and those
conventions restrict the ways that an environment can change the
behavior of [display](#%28def._%28%28quote._~23~25kernel%29._display%29%29) and [write](#%28def._%28%28quote._~23~25kernel%29._write%29%29) procedures. No output
conventions should be assumed for [print](#%28def._%28%28quote._~23~25kernel%29._print%29%29), so that environments
are free to modify the actual output generated by [print](#%28def._%28%28quote._~23~25kernel%29._print%29%29) in
any way.

> |  |
> | --- |
> | procedure  ([writeln](#%28def._%28%28lib._racket%2Fprivate%2Fmisc..rkt%29._writeln%29%29) datum [out]) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | datum : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | out : [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) = ([current-output-port](port-ops.html#%28def._%28%28quote._~23~25kernel%29._current-output-port%29%29)) |

The same as ([write](#%28def._%28%28quote._~23~25kernel%29._write%29%29) datum out) followed by ([newline](Byte_and_String_Output.html#%28def._%28%28quote._~23~25kernel%29._newline%29%29) out).

Added in version 6.1.1.8 of package base.

> |  |
> | --- |
> | procedure  ([displayln](#%28def._%28%28lib._racket%2Fprivate%2Fmisc..rkt%29._displayln%29%29) datum [out]) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | datum : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | out : [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) = ([current-output-port](port-ops.html#%28def._%28%28quote._~23~25kernel%29._current-output-port%29%29)) |

The same as ([display](#%28def._%28%28quote._~23~25kernel%29._display%29%29) datum out) followed by ([newline](Byte_and_String_Output.html#%28def._%28%28quote._~23~25kernel%29._newline%29%29) out),
which is similar to println in Pascal or Java.

> |  |
> | --- |
> | procedure  ([println](#%28def._%28%28lib._racket%2Fprivate%2Fmisc..rkt%29._println%29%29) datum [out quote-depth]) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | datum : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | out : [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) = ([current-output-port](port-ops.html#%28def._%28%28quote._~23~25kernel%29._current-output-port%29%29)) |
> | quote-depth : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 0 1) = 0 |

The same as ([print](#%28def._%28%28quote._~23~25kernel%29._print%29%29) datum out quote-depth) followed by
([newline](Byte_and_String_Output.html#%28def._%28%28quote._~23~25kernel%29._newline%29%29) out).

The [println](#%28def._%28%28lib._racket%2Fprivate%2Fmisc..rkt%29._println%29%29) function is not equivalent to println in
other languages, because [println](#%28def._%28%28lib._racket%2Fprivate%2Fmisc..rkt%29._println%29%29) uses printing conventions
that are closer to [write](#%28def._%28%28quote._~23~25kernel%29._write%29%29) than to [display](#%28def._%28%28quote._~23~25kernel%29._display%29%29). For a closer
analog to println in other languages, use [displayln](#%28def._%28%28lib._racket%2Fprivate%2Fmisc..rkt%29._displayln%29%29).

Added in version 6.1.1.8 of package base.

> |  |
> | --- |
> | procedure  ([fprintf](#%28def._%28%28quote._~23~25kernel%29._fprintf%29%29) out form v ...) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | out : [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) |
> | form : [string?](strings.html#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Prints formatted output to out, where form is a string
that is printed directly, except for special formatting
escapes:

* ~n or ~% prints a newline character (which
  is equivalent to \n in a literal format string)
* ~a or ~A [display](#%28def._%28%28quote._~23~25kernel%29._display%29%29)s the next argument
  among the vs
* ~s or ~S [write](#%28def._%28%28quote._~23~25kernel%29._write%29%29)s the next argument
  among the vs
* ~v or ~V [print](#%28def._%28%28quote._~23~25kernel%29._print%29%29)s the next argument
  among the vs
* ~.‹c› where ‹c› is a,
  A, s, S, v, or V:
  truncates default-handler [display](#%28def._%28%28quote._~23~25kernel%29._display%29%29), [write](#%28def._%28%28quote._~23~25kernel%29._write%29%29), or [print](#%28def._%28%28quote._~23~25kernel%29._print%29%29) output
  to ([error-print-width](exns.html#%28def._%28%28quote._~23~25kernel%29._error-print-width%29%29)) characters, using ... as
  the last three characters if the untruncated output would be longer
* ~e or ~E outputs the next argument among the
  vs using the current error value conversion handler (see
  [error-value->string-handler](exns.html#%28def._%28%28quote._~23~25kernel%29._error-value-~3estring-handler%29%29)) and current error printing
  width
* ~c or ~C [write-char](Byte_and_String_Output.html#%28def._%28%28quote._~23~25kernel%29._write-char%29%29)s the
  next argument in vs; if the next argument is not a
  character, the [exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised
* ~b or ~B prints the next argument among the
  vs in binary; if the next argument is not an exact number, the
  [exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised
* ~o or ~O prints the next argument among the
  vs in octal; if the next argument is not an exact number, the
  [exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised
* ~x or ~X prints the next argument among the
  vs in hexadecimal; if the next argument is not an exact
  number, the [exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised
* ~~ prints a tilde.
* ~‹w›, where ‹w› is a whitespace
  character (see [char-whitespace?](characters.html#%28def._%28%28quote._~23~25kernel%29._char-whitespace~3f%29%29)), skips characters in
  form until a non-whitespace character is encountered or
  until a second end-of-line is encountered (whichever happens
  first). On all platforms, an end-of-line can be #\return,
  #\newline, or #\return followed immediately by
  #\newline.

The form string must not contain any ~ that is
not one of the above escapes, otherwise the
[exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised. When the format string requires more
vs than are supplied, the
[exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised. Similarly, when more vs are
supplied than are used by the format string, the
[exn:fail:contract](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail~3acontract%29%29) exception is raised.

Example:

> |  |  |  |  |  |
> | --- | --- | --- | --- | --- |
> | |  | | --- | | > ([fprintf](#%28def._%28%28quote._~23~25kernel%29._fprintf%29%29) ([current-output-port](port-ops.html#%28def._%28%28quote._~23~25kernel%29._current-output-port%29%29)) | | "~a as a string is ~s.\n" | | '(3 4) | | "(3 4)") | |
> | (3 4) as a string is "(3 4)". |

> |  |
> | --- |
> | procedure  ([printf](#%28def._%28%28quote._~23~25kernel%29._printf%29%29) form v ...) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | form : [string?](strings.html#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

The same as ([fprintf](#%28def._%28%28quote._~23~25kernel%29._fprintf%29%29) ([current-output-port](port-ops.html#%28def._%28%28quote._~23~25kernel%29._current-output-port%29%29)) form v [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29)).

> |  |
> | --- |
> | procedure  ([eprintf](#%28def._%28%28quote._~23~25kernel%29._eprintf%29%29) form v ...) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | form : [string?](strings.html#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

The same as ([fprintf](#%28def._%28%28quote._~23~25kernel%29._fprintf%29%29) ([current-error-port](port-ops.html#%28def._%28%28quote._~23~25kernel%29._current-error-port%29%29)) form v [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29)).

> |  |
> | --- |
> | procedure  ([format](#%28def._%28%28quote._~23~25kernel%29._format%29%29) form v ...) → [string?](strings.html#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | form : [string?](strings.html#%28def._%28%28quote._~23~25kernel%29._string~3f%29%29) |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

Formats to a string. The result is the same as

> |  |
> | --- |
> | ([let](let.html#%28form._%28%28lib._racket%2Fprivate%2Fletstx-scheme..rkt%29._let%29%29) ([o ([open-output-string](stringport.html#%28def._%28%28quote._~23~25kernel%29._open-output-string%29%29))]) |
> | ([fprintf](#%28def._%28%28quote._~23~25kernel%29._fprintf%29%29) o form v [...](stx-patterns.html#%28form._%28%28lib._racket%2Fprivate%2Fstxcase-scheme..rkt%29._......%29%29)) |
> | ([get-output-string](stringport.html#%28def._%28%28quote._~23~25kernel%29._get-output-string%29%29) o)) |

Example:

> |  |
> | --- |
> | > ([format](#%28def._%28%28quote._~23~25kernel%29._format%29%29) "~a as a string is ~s.\n" '(3 4) "(3 4)") |
> | "(3 4) as a string is \"(3 4)\".\n" |

> |  |
> | --- |
> | parameter  ([print-pair-curly-braces](#%28def._%28%28quote._~23~25kernel%29._print-pair-curly-braces%29%29)) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | ([print-pair-curly-braces](#%28def._%28%28quote._~23~25kernel%29._print-pair-curly-braces%29%29) on?) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | on? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

A [parameter](eval-model.html#%28tech._parameter%29) that controls pair printing. If the value is true, then
pairs print using { and } instead of
( and ). The default is #f.

> |  |
> | --- |
> | parameter  ([print-mpair-curly-braces](#%28def._%28%28quote._~23~25kernel%29._print-mpair-curly-braces%29%29)) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | ([print-mpair-curly-braces](#%28def._%28%28quote._~23~25kernel%29._print-mpair-curly-braces%29%29) on?) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | on? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

A [parameter](eval-model.html#%28tech._parameter%29) that controls pair printing. If the value is true, then
mutable pairs print using { and } instead of
( and ). The default is #t.

> |  |
> | --- |
> | parameter  ([print-unreadable](#%28def._%28%28quote._~23~25kernel%29._print-unreadable%29%29)) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | ([print-unreadable](#%28def._%28%28quote._~23~25kernel%29._print-unreadable%29%29) on?) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | on? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

A [parameter](eval-model.html#%28tech._parameter%29) that enables or disables
[print](#%28def._%28%28quote._~23~25kernel%29._print%29%29) and [write](#%28def._%28%28quote._~23~25kernel%29._write%29%29) of values that have no
[read](Reading.html#%28def._%28%28quote._~23~25kernel%29._read%29%29)able form (using the default reader), including
structures that have a custom-write procedure (see
[prop:custom-write](Printer_Extension.html#%28def._%28%28quote._~23~25kernel%29._prop~3acustom-write%29%29)), but not including [uninterned](symbols.html#%28tech._uninterned%29)
symbols and [unreadable symbols](symbols.html#%28tech._unreadable._symbol%29) (which print the same as
[interned](reader.html#%28tech._interned%29) symbols). If the parameter value is #f, an
attempt to print an unreadable value raises [exn:fail](exns.html#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._exn~3afail%29%29). The
parameter value defaults to #t. See [The Printer](printing.html) for
more information.

> |  |
> | --- |
> | parameter  ([print-graph](#%28def._%28%28quote._~23~25kernel%29._print-graph%29%29)) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | ([print-graph](#%28def._%28%28quote._~23~25kernel%29._print-graph%29%29) on?) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | on? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

A [parameter](eval-model.html#%28tech._parameter%29) that controls printing data with sharing; defaults to
#f. See [The Printer](printing.html) for more information.

> |  |
> | --- |
> | parameter  ([print-struct](#%28def._%28%28quote._~23~25kernel%29._print-struct%29%29)) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | ([print-struct](#%28def._%28%28quote._~23~25kernel%29._print-struct%29%29) on?) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | on? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

A [parameter](eval-model.html#%28tech._parameter%29) that controls printing structure values in vector or
[prefab](structures.html#%28tech._prefab%29) form; defaults to #t. See [The Printer](printing.html)
for more information. This parameter has no effect on the printing of
structures that have a custom-write procedure (see
[prop:custom-write](Printer_Extension.html#%28def._%28%28quote._~23~25kernel%29._prop~3acustom-write%29%29)).

> |  |
> | --- |
> | parameter  ([print-box](#%28def._%28%28quote._~23~25kernel%29._print-box%29%29)) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | ([print-box](#%28def._%28%28quote._~23~25kernel%29._print-box%29%29) on?) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | on? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

A [parameter](eval-model.html#%28tech._parameter%29) that controls printing box values; defaults to
#t. See [Printing Boxes](printing.html#%28part._print-box%29) for more information.

> |  |
> | --- |
> | parameter  ([print-vector-length](#%28def._%28%28quote._~23~25kernel%29._print-vector-length%29%29)) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | ([print-vector-length](#%28def._%28%28quote._~23~25kernel%29._print-vector-length%29%29) on?) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | on? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

A [parameter](eval-model.html#%28tech._parameter%29) that controls printing vectors; defaults to
#f. See [Printing Vectors](printing.html#%28part._print-vectors%29) for more information.

> |  |
> | --- |
> | parameter  ([print-hash-table](#%28def._%28%28quote._~23~25kernel%29._print-hash-table%29%29)) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | ([print-hash-table](#%28def._%28%28quote._~23~25kernel%29._print-hash-table%29%29) on?) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | on? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

A [parameter](eval-model.html#%28tech._parameter%29) that controls printing hash tables; defaults to
#t. See [Printing Hash Tables](printing.html#%28part._print-hashtable%29) for more information.

> |  |
> | --- |
> | parameter  ([print-boolean-long-form](#%28def._%28%28quote._~23~25kernel%29._print-boolean-long-form%29%29)) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | ([print-boolean-long-form](#%28def._%28%28quote._~23~25kernel%29._print-boolean-long-form%29%29) on?) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | on? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

A [parameter](eval-model.html#%28tech._parameter%29) that controls printing of booleans. When the parameter’s
value is true, #t and #f print as #true
and #false, otherwise they print as #t
and #f. The default is #f.

> |  |
> | --- |
> | parameter  ([print-reader-abbreviations](#%28def._%28%28quote._~23~25kernel%29._print-reader-abbreviations%29%29)) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | ([print-reader-abbreviations](#%28def._%28%28quote._~23~25kernel%29._print-reader-abbreviations%29%29) on?) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | on? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

A [parameter](eval-model.html#%28tech._parameter%29) that controls printing of two-element lists that start
with [quote](quote.html#%28form._%28%28quote._~23~25kernel%29._quote%29%29), 'quasiquote, 'unquote,
'unquote-splicing, 'syntax, 'quasisyntax,
'unsyntax, or 'unsyntax-splicing; defaults to
#f. See [Printing Pairs and Lists](printing.html#%28part._print-pairs%29) for more information.

> |  |
> | --- |
> | parameter  ([print-as-expression](#%28def._%28%28quote._~23~25kernel%29._print-as-expression%29%29)) → [boolean?](booleans.html#%28def._%28%28quote._~23~25kernel%29._boolean~3f%29%29) |
> | ([print-as-expression](#%28def._%28%28quote._~23~25kernel%29._print-as-expression%29%29) on?) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | on? : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |

A [parameter](eval-model.html#%28tech._parameter%29) that controls printing in [print](#%28def._%28%28quote._~23~25kernel%29._print%29%29) mode (as opposed
to [write](#%28def._%28%28quote._~23~25kernel%29._write%29%29) or [display](#%28def._%28%28quote._~23~25kernel%29._display%29%29)); defaults to #t. See
[The Printer](printing.html) for more information.

> |  |
> | --- |
> | parameter  ([print-syntax-width](#%28def._%28%28quote._~23~25kernel%29._print-syntax-width%29%29)) |
> | → ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) +inf.0 0 ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) ([>/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._~3e%2Fc%29%29) 3))) |
> | ([print-syntax-width](#%28def._%28%28quote._~23~25kernel%29._print-syntax-width%29%29) width) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | width : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) +inf.0 0 ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) ([>/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._~3e%2Fc%29%29) 3))) |

A [parameter](eval-model.html#%28tech._parameter%29) that controls printing of [syntax objects](syntax-model.html#%28tech._syntax._object%29). Up to
width characters are used to show the datum form of a syntax
object within #<syntax...> (after the
[syntax object](syntax-model.html#%28tech._syntax._object%29)’s source location, if any), where ... is
used as the last three characters if the printed form would otherwise be longer
than width characters. A value of 0 for
width means that the datum is not shown at all.

> |  |
> | --- |
> | parameter  ([print-value-columns](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._print-value-columns%29%29)) |
> | → ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) +inf.0 ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) ([>/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._~3e%2Fc%29%29) 5))) |
> | ([print-value-columns](#%28def._%28%28lib._racket%2Fprivate%2Fbase..rkt%29._print-value-columns%29%29) columns) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | columns : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) +inf.0 ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [exact-integer?](number-types.html#%28def._%28%28quote._~23~25kernel%29._exact-integer~3f%29%29) ([>/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._~3e%2Fc%29%29) 5))) |

A [parameter](eval-model.html#%28tech._parameter%29) that contains a recommendation for the number of
columns that should be used for printing values via [print](#%28def._%28%28quote._~23~25kernel%29._print%29%29).
May or may not be respected by [print](#%28def._%28%28quote._~23~25kernel%29._print%29%29) - the current default
handler for [print](#%28def._%28%28quote._~23~25kernel%29._print%29%29) does not. It is expected that REPLs that use
some form of pretty-printing for values respect this parameter.

Added in version 8.0.0.13 of package base.

> |  |
> | --- |
> | parameter  ([current-write-relative-directory](#%28def._%28%28quote._~23~25kernel%29._current-write-relative-directory%29%29)) |
> | |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | |  | → |  | |  | | --- | | ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [path?](Manipulating_Paths.html#%28def._%28%28quote._~23~25kernel%29._path~3f%29%29) [complete-path?](Manipulating_Paths.html#%28def._%28%28quote._~23~25kernel%29._complete-path~3f%29%29)) | | ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [path?](Manipulating_Paths.html#%28def._%28%28quote._~23~25kernel%29._path~3f%29%29) [complete-path?](Manipulating_Paths.html#%28def._%28%28quote._~23~25kernel%29._complete-path~3f%29%29)) | | ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [path?](Manipulating_Paths.html#%28def._%28%28quote._~23~25kernel%29._path~3f%29%29) [complete-path?](Manipulating_Paths.html#%28def._%28%28quote._~23~25kernel%29._complete-path~3f%29%29))) | | #f) | | |
> | ([current-write-relative-directory](#%28def._%28%28quote._~23~25kernel%29._current-write-relative-directory%29%29) path) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | |  | path |  | : |  | |  | | --- | | ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [path-string?](Manipulating_Paths.html#%28def._%28%28lib._racket%2Fprivate%2Fmisc..rkt%29._path-string~3f%29%29) [complete-path?](Manipulating_Paths.html#%28def._%28%28quote._~23~25kernel%29._complete-path~3f%29%29)) | | ([cons/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._cons%2Fc%29%29) ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [path-string?](Manipulating_Paths.html#%28def._%28%28lib._racket%2Fprivate%2Fmisc..rkt%29._path-string~3f%29%29) [complete-path?](Manipulating_Paths.html#%28def._%28%28quote._~23~25kernel%29._complete-path~3f%29%29)) | | ([and/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._and%2Fc%29%29) [path-string?](Manipulating_Paths.html#%28def._%28%28lib._racket%2Fprivate%2Fmisc..rkt%29._path-string~3f%29%29) [complete-path?](Manipulating_Paths.html#%28def._%28%28quote._~23~25kernel%29._complete-path~3f%29%29))) | | #f) | | |

A [parameter](eval-model.html#%28tech._parameter%29) that is used when writing compiled code (see [Printing Compiled Code](printing.html#%28part._print-compiled%29)) that contains
pathname literals, including source-location pathnames for procedure
names. When the parameter’s value is a path, paths that syntactically extend path
are converted to relative paths; when the resulting
compiled code is read, relative paths are converted back to complete
paths using the [current-load-relative-directory](eval.html#%28def._%28%28quote._~23~25kernel%29._current-load-relative-directory%29%29) parameter (if
it is not #f; otherwise, the path is left relative).
When the parameter’s value is ([cons](pairs.html#%28def._%28%28quote._~23~25kernel%29._cons%29%29) rel-to-path base-path), then
paths that syntactically extend base-path are converted as relative to rel-to-path;
the rel-to-path must extend base-path, in which case 'up
path elements (in the sense of [build-path](Manipulating_Paths.html#%28def._%28%28quote._~23~25kernel%29._build-path%29%29)) may be used to make a path relative
to rel-to-path.

> |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- |
> | |  | | --- | | procedure  ([port-write-handler](#%28def._%28%28quote._~23~25kernel%29._port-write-handler%29%29) out) → ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any](data-structure-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%29%29)) | | out : [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) | | ([port-write-handler](#%28def._%28%28quote._~23~25kernel%29._port-write-handler%29%29) out proc) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) | | out : [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) | | proc : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any](data-structure-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%29%29)) | |
> | |  | | --- | | procedure  ([port-display-handler](#%28def._%28%28quote._~23~25kernel%29._port-display-handler%29%29) out) → ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any](data-structure-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%29%29)) | | out : [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) | | ([port-display-handler](#%28def._%28%28quote._~23~25kernel%29._port-display-handler%29%29) out proc) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) | | out : [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) | | proc : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any](data-structure-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%29%29)) | |
> | |  | | --- | | procedure  ([port-print-handler](#%28def._%28%28quote._~23~25kernel%29._port-print-handler%29%29) out) | | → (([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29)) (([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 0 1)) . [->\*](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%2A%29%29) . [any](data-structure-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%29%29)) | | out : [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) | | ([port-print-handler](#%28def._%28%28quote._~23~25kernel%29._port-print-handler%29%29) out proc) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) | | out : [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) | | proc : ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any](data-structure-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%29%29)) | |

Gets or sets the port write handler, port display
handler, or port print handler for out. This
handler is called to output to the port when [write](#%28def._%28%28quote._~23~25kernel%29._write%29%29),
[display](#%28def._%28%28quote._~23~25kernel%29._display%29%29), or [print](#%28def._%28%28quote._~23~25kernel%29._print%29%29) (respectively) is applied to the
port. Each handler must accept two arguments: the value to be printed and
the destination port. The handler’s return value is ignored.

A [port print handler](#%28tech._port._print._handler%29) optionally accepts a third argument, which
corresponds to the optional third argument to [print](#%28def._%28%28quote._~23~25kernel%29._print%29%29); if a
procedure given to [port-print-handler](#%28def._%28%28quote._~23~25kernel%29._port-print-handler%29%29) does not accept a third
argument, it is wrapped with a procedure that discards the optional
third argument.

The default port display and write handlers print Racket expressions
with Racket’s built-in printer (see [The Printer](printing.html)). The
default print handler calls the global port print handler (the value
of the [global-port-print-handler](#%28def._%28%28quote._~23~25kernel%29._global-port-print-handler%29%29) parameter); the default
global port print handler is the same as the default write handler.

> |  |
> | --- |
> | procedure  ([global-port-print-handler](#%28def._%28%28quote._~23~25kernel%29._global-port-print-handler%29%29)) |
> | → ([->\*](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%2A%29%29) ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29)) (([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 0 1)) [any](data-structure-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%29%29)) |
> | ([global-port-print-handler](#%28def._%28%28quote._~23~25kernel%29._global-port-print-handler%29%29) proc) → [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) |
> | |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | |  | proc |  | : |  | |  | | --- | | ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) ([->\*](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%2A%29%29) ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29)) (([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 0 1)) [any](data-structure-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%29%29)) | | ([any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) . [->](function-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._-~3e%29%29) . [any](data-structure-contracts.html#%28form._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%29%29))) | | |

A [parameter](eval-model.html#%28tech._parameter%29) that determines global port print handler,
which is called by the default port print handler (see
[port-print-handler](#%28def._%28%28quote._~23~25kernel%29._port-print-handler%29%29)) to [print](#%28def._%28%28quote._~23~25kernel%29._print%29%29) values into a port.
The default value is equivalent to [default-global-port-print-handler](#%28def._%28%28quote._~23~25kernel%29._default-global-port-print-handler%29%29).

A [global port print handler](#%28tech._global._port._print._handler%29) optionally accepts a third
argument, which corresponds to the optional third argument to
[print](#%28def._%28%28quote._~23~25kernel%29._print%29%29). If a procedure given to
[global-port-print-handler](#%28def._%28%28quote._~23~25kernel%29._global-port-print-handler%29%29) does not accept a third argument,
it is wrapped with a procedure that discards the optional third
argument.

> |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | procedure   |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | | ([default-global-port-print-handler](#%28def._%28%28quote._~23~25kernel%29._default-global-port-print-handler%29%29) |  | v |  |  |  |  | |  |  | out |  |  |  |  | |  | [ | print-depth]) |  | → |  | [void?](void.html#%28def._%28%28quote._~23~25kernel%29._void~3f%29%29) | |
> | v : [any/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fprivate%2Fmisc..rkt%29._any%2Fc%29%29) |
> | out : [output-port?](port-ops.html#%28def._%28%28quote._~23~25kernel%29._output-port~3f%29%29) |
> | print-depth : ([or/c](data-structure-contracts.html#%28def._%28%28lib._racket%2Fcontract%2Fbase..rkt%29._or%2Fc%29%29) 0 1) = 0 |

Prints v to out using the built-in printer (see
[The Printer](printing.html)) in [print](#%28def._%28%28quote._~23~25kernel%29._print%29%29) mode.

Added in version 8.8.0.6 of package base.

[top](../index.html "up to the documentation top")  contents  [← prev](Reading.html "backward to \"13.4 Reading\"")  [up](input-and-output.html "up to \"13 Input and Output\"")  [next →](pretty-print.html "forward to \"13.6 Pretty Printing\"")