import pytest

from racket_list.core import (
    env_truthy,
    select_onecompiler_web_target,
    generate_racket_code_for_line,
    generate_racket_code,
    extract_error_line_index,
    beautify_stdout,
    simplify_error_output,
    format_onecompiler_for_display,
    generate_traced_racket_source,
    parse_trace_stdout,
    build_onecompiler_payload,
    build_onecompiler_standard_source,
    parse_onecompiler_response_data,
    onecompiler_http_status_result,
    onecompiler_processing_error_result,
    onecompiler_http_exception_result,
    onecompiler_url_error_result,
    onecompiler_timeout_result,
    onecompiler_web_fetch_error_result,
)


def test_generate_racket_code_for_line_define_only_var():
    """(define x) with only a variable, no value yet."""
    line = [
        {"label": "define", "category": "keyword"},
        {"label": "x", "category": "variable"},
    ]
    assert generate_racket_code_for_line(line) == "(define x)"


def test_generate_racket_code_for_line_empty_line():
    """Empty line of pills produces an empty string (skipped in program)."""

    assert generate_racket_code_for_line([]) == ""


def test_generate_racket_code_for_line_define_with_literal():
    """(define x 123) where x is bound to a number literal."""
    line = [
        {"label": "define", "category": "keyword"},
        {"label": "x", "category": "variable"},
        {"label": "123", "category": "number"},
    ]
    assert generate_racket_code_for_line(line) == "(define x 123)"


def test_generate_racket_code_for_line_define_with_empty_list_literal():
    """(define x '()) should not wrap the quoted empty list in extra parentheses."""
    line = [
        {"label": "define", "category": "keyword"},
        {"label": "x", "category": "variable"},
        {"label": "'()", "category": "bool_null"},
    ]
    assert generate_racket_code_for_line(line) == "(define x '())"


def test_generate_racket_code_for_line_define_with_boolean_literal():
    """(define flag #t) should also be treated as a direct literal binding."""
    line = [
        {"label": "define", "category": "keyword"},
        {"label": "flag", "category": "variable"},
        {"label": "#t", "category": "bool_null"},
    ]
    assert generate_racket_code_for_line(line) == "(define flag #t)"


def test_generate_racket_code_for_line_define_with_bare_list_keyword_wraps_form():
    """Regression: bare list source must be emitted as (list), not list."""

    line = [
        {"label": "define", "category": "keyword"},
        {"label": "x", "category": "variable"},
        {"label": "list", "category": "keyword"},
    ]
    assert generate_racket_code_for_line(line) == "(define x (list))"


def test_generate_racket_code_for_line_define_with_bare_range_wraps_form():
    """Regression: bare range source must be emitted as (range), not range."""

    line = [
        {"label": "define", "category": "keyword"},
        {"label": "x", "category": "variable"},
        {"label": "range", "category": "function"},
    ]
    assert generate_racket_code_for_line(line) == "(define x (range))"


def test_generate_racket_code_for_line_define_with_range_bounds_and_step_wraps_form():
    line = [
        {"label": "define", "category": "keyword"},
        {"label": "x", "category": "variable"},
        {"label": "range", "category": "function"},
        {"label": "0", "category": "number"},
        {"label": "10", "category": "number"},
        {"label": "2", "category": "number"},
    ]
    assert generate_racket_code_for_line(line) == "(define x (range 0 10 2))"


def test_generate_racket_code_program_define_empty_list_then_empty_predicate():
    """Regression: keep quoted empty list as '() in define before using empty? predicate."""
    lines = [
        [
            {"label": "define", "category": "keyword"},
            {"label": "x", "category": "variable"},
            {"label": "'()", "category": "bool_null"},
        ],
        [
            {"label": "empty?", "category": "condition"},
            {"label": "x", "category": "variable"},
        ],
    ]
    assert generate_racket_code(lines) == "(define x '())\n(empty? x)"


def test_generate_racket_code_for_line_sort_nested_list_without_comparator_keeps_all_values_in_list():
    line = [
        {"label": "sort", "category": "function"},
        {"label": "list", "category": "keyword"},
        {"label": "0", "category": "number"},
        {"label": "20", "category": "number"},
        {"label": "3", "category": "number"},
    ]
    assert generate_racket_code_for_line(line) == "(sort (list 0 20 3))"


def test_generate_racket_code_for_line_sort_nested_list_with_comparator_uses_final_operator():
    line = [
        {"label": "sort", "category": "function"},
        {"label": "list", "category": "keyword"},
        {"label": "0", "category": "number"},
        {"label": "20", "category": "number"},
        {"label": "3", "category": "number"},
        {"label": "<", "category": "operator"},
    ]
    assert generate_racket_code_for_line(line) == "(sort (list 0 20 3) <)"


def test_generate_racket_code_for_line_single_function_pill():
    """Single non-literal/function pill is wrapped as a call, e.g. (even?)."""

    line = [
        {"label": "even?", "category": "function"},
    ]
    assert generate_racket_code_for_line(line) == "(even?)"


def test_generate_racket_code_multiple_lines():
    """Two lines: a define and a simple (+ x 1) expression."""
    lines = [
        [
            {"label": "define", "category": "keyword"},
            {"label": "x", "category": "variable"},
            {"label": "1", "category": "number"},
        ],
        [
            {"label": "+", "category": "operator"},
            {"label": "x", "category": "variable"},
            {"label": "1", "category": "number"},
        ],
    ]
    assert generate_racket_code(lines) == "(define x 1)\n(+ x 1)"


def test_generate_racket_code_define_nested_operator_expression_numbers_only():
    """(define y (+ 1 2)) should generate valid Racket prefix form."""

    lines = [
        [
            {"label": "define", "category": "keyword"},
            {"label": "y", "category": "variable"},
            {"label": "+", "category": "operator"},
            {"label": "1", "category": "number"},
            {"label": "2", "category": "number"},
        ]
    ]
    assert generate_racket_code(lines) == "(define y (+ 1 2))"


def test_generate_racket_code_define_simple_function_square():
    """(define (square n) (* n n)) should generate real Racket syntax."""

    lines = [
        [
            {"label": "define", "category": "keyword"},
            {"label": "square", "category": "variable"},
            {"label": "n", "category": "variable"},
            {"label": "*", "category": "operator"},
            {"label": "n", "category": "variable"},
            {"label": "n", "category": "variable"},
        ]
    ]
    assert generate_racket_code(lines) == "(define (square n) (* n n))"


def test_generate_racket_code_map_user_defined_function_over_list():
    lines = [
        [
            {"label": "define", "category": "keyword"},
            {"label": "square", "category": "variable"},
            {"label": "n", "category": "variable"},
            {"label": "*", "category": "operator"},
            {"label": "n", "category": "variable"},
            {"label": "n", "category": "variable"},
        ],
        [
            {"label": "map", "category": "function"},
            {"label": "square", "category": "variable"},
            {"label": "list", "category": "keyword"},
            {"label": "2", "category": "number"},
            {"label": "3", "category": "number"},
            {"label": "4", "category": "number"},
        ],
    ]
    assert generate_racket_code(lines) == "(define (square n) (* n n))\n(map square (list 2 3 4))"


def test_generate_racket_code_define_list_and_map_even():
    """(define x (list 0 1)) then (map even? x) over that list."""
    lines = [
        [
            {"label": "define", "category": "keyword"},
            {"label": "x", "category": "variable"},
            {"label": "list", "category": "keyword"},
            {"label": "0", "category": "number"},
            {"label": "1", "category": "number"},
        ],
        [
            {"label": "map", "category": "function"},
            {"label": "even?", "category": "condition"},
            {"label": "x", "category": "variable"},
        ],
    ]
    expected = "(define x (list 0 1))\n(map even? x)"
    assert generate_racket_code(lines) == expected


def test_generate_racket_code_define_list_and_filter_even():
    """(define x (list 0 1 2 3 4)) then (filter even? x) -> '(0 2 4)."""

    lines = [
        [
            {"label": "define", "category": "keyword"},
            {"label": "x", "category": "variable"},
            {"label": "list", "category": "keyword"},
            {"label": "0", "category": "number"},
            {"label": "1", "category": "number"},
            {"label": "2", "category": "number"},
            {"label": "3", "category": "number"},
            {"label": "4", "category": "number"},
        ],
        [
            {"label": "filter", "category": "function"},
            {"label": "even?", "category": "condition"},
            {"label": "x", "category": "variable"},
        ],
    ]
    expected = "(define x (list 0 1 2 3 4))\n(filter even? x)"
    assert generate_racket_code(lines) == expected


def test_generate_racket_code_define_list_and_foldr_sum():
    """(define xs (list 1 2 3)) then (foldr + 0 xs) -> 6 (runtime)."""

    lines = [
        [
            {"label": "define", "category": "keyword"},
            {"label": "xs", "category": "variable"},
            {"label": "list", "category": "keyword"},
            {"label": "1", "category": "number"},
            {"label": "2", "category": "number"},
            {"label": "3", "category": "number"},
        ],
        [
            {"label": "foldr", "category": "function"},
            {"label": "+", "category": "operator"},
            {"label": "0", "category": "number"},
            {"label": "xs", "category": "variable"},
        ],
    ]
    expected = "(define xs (list 1 2 3))\n(foldr + 0 xs)"
    assert generate_racket_code(lines) == expected


def test_generate_racket_code_define_list_and_cons():
    """(define xs (list 2 3)) then (cons 1 xs)."""

    lines = [
        [
            {"label": "define", "category": "keyword"},
            {"label": "xs", "category": "variable"},
            {"label": "list", "category": "keyword"},
            {"label": "2", "category": "number"},
            {"label": "3", "category": "number"},
        ],
        [
            {"label": "cons", "category": "function"},
            {"label": "1", "category": "number"},
            {"label": "xs", "category": "variable"},
        ],
    ]
    expected = "(define xs (list 2 3))\n(cons 1 xs)"
    assert generate_racket_code(lines) == expected


def test_generate_racket_code_first_and_rest_of_list_literal():
    """Generate (first (list ...)) and (rest (list ...)) without variables."""

    first_line = [
        {"label": "first", "category": "function"},
        {"label": "list", "category": "keyword"},
        {"label": "9", "category": "number"},
        {"label": "8", "category": "number"},
        {"label": "7", "category": "number"},
    ]
    rest_line = [
        {"label": "rest", "category": "function"},
        {"label": "list", "category": "keyword"},
        {"label": "9", "category": "number"},
        {"label": "8", "category": "number"},
        {"label": "7", "category": "number"},
    ]

    assert generate_racket_code_for_line(first_line) == "(first (list 9 8 7))"
    assert generate_racket_code_for_line(rest_line) == "(rest (list 9 8 7))"


def test_generate_racket_code_first_of_range_literal():
    line = [
        {"label": "first", "category": "function"},
        {"label": "range", "category": "function"},
        {"label": "1", "category": "number"},
        {"label": "6", "category": "number"},
    ]

    assert generate_racket_code_for_line(line) == "(first (range 1 6))"


def test_generate_racket_code_cons_with_range_source():
    line = [
        {"label": "cons", "category": "function"},
        {"label": "1", "category": "number"},
        {"label": "range", "category": "function"},
        {"label": "0", "category": "number"},
        {"label": "20", "category": "number"},
        {"label": "3", "category": "number"},
    ]

    assert generate_racket_code_for_line(line) == "(cons 1 (range 0 20 3))"


def test_generate_racket_code_take_with_range_source():
    line = [
        {"label": "take", "category": "function"},
        {"label": "range", "category": "function"},
        {"label": "1", "category": "number"},
        {"label": "8", "category": "number"},
        {"label": "3", "category": "number"},
    ]

    assert generate_racket_code_for_line(line) == "(take (range 1 8) 3)"


def test_generate_racket_code_map_and_foldr_with_range_source():
    map_line = [
        {"label": "map", "category": "function"},
        {"label": "even?", "category": "condition"},
        {"label": "range", "category": "function"},
        {"label": "0", "category": "number"},
        {"label": "5", "category": "number"},
    ]
    fold_line = [
        {"label": "foldr", "category": "function"},
        {"label": "+", "category": "operator"},
        {"label": "0", "category": "number"},
        {"label": "range", "category": "function"},
        {"label": "1", "category": "number"},
        {"label": "4", "category": "number"},
    ]

    assert generate_racket_code_for_line(map_line) == "(map even? (range 0 5))"
    assert generate_racket_code_for_line(fold_line) == "(foldr + 0 (range 1 4))"


def test_generate_racket_code_foldr_over_map_with_range_source():
    line = [
        {"label": "foldr", "category": "function"},
        {"label": "+", "category": "operator"},
        {"label": "0", "category": "number"},
        {"label": "map", "category": "function"},
        {"label": "item", "category": "variable"},
        {"label": "range", "category": "function"},
        {"label": "1", "category": "number"},
        {"label": "6", "category": "number"},
    ]

    assert generate_racket_code_for_line(line) == "(foldr + 0 (map item (range 1 6)))"


def test_generate_racket_code_foldl_and_foldr_over_map_with_list_source():
    foldr_line = [
        {"label": "foldr", "category": "function"},
        {"label": "+", "category": "operator"},
        {"label": "0", "category": "number"},
        {"label": "map", "category": "function"},
        {"label": "item", "category": "variable"},
        {"label": "list", "category": "keyword"},
        {"label": "1", "category": "number"},
        {"label": "6", "category": "number"},
    ]
    foldl_line = [
        {"label": "foldl", "category": "function"},
        {"label": "+", "category": "operator"},
        {"label": "0", "category": "number"},
        {"label": "map", "category": "function"},
        {"label": "item", "category": "variable"},
        {"label": "list", "category": "keyword"},
        {"label": "1", "category": "number"},
        {"label": "6", "category": "number"},
    ]

    assert generate_racket_code_for_line(foldr_line) == "(foldr + 0 (map item (list 1 6)))"
    assert generate_racket_code_for_line(foldl_line) == "(foldl + 0 (map item (list 1 6)))"


def test_generate_traced_racket_source_wraps_predicates_and_traces_user_fn():
    program_lines = [
        [
            {"label": "define", "category": "keyword"},
            {"label": "is-even", "category": "variable"},
            {"label": "n", "category": "variable"},
            {"label": "even?", "category": "condition"},
            {"label": "n", "category": "variable"},
        ],
        [
            {"label": "map", "category": "function"},
            {"label": "even?", "category": "condition"},
            {"label": "list", "category": "keyword"},
            {"label": "2", "category": "number"},
            {"label": "3", "category": "number"},
        ],
    ]

    traced = generate_traced_racket_source(
        program_lines,
        wrapper_prefix="rl-",
        traced_builtins={"even?", "map", "list"},
    )

    src = traced["source"]
    assert "(require racket/trace)" in src
    assert "(define (rl-even? . args) (apply even? args))" in src
    assert "(trace rl-even?)" in src
    assert "(trace is-even)" in src
    assert "(rl-map rl-even?" in src


def test_parse_trace_stdout_preserves_sequence_and_results():
    sample_stdout = \
        "> (rl-even? 0)\n" \
        "<#t\n" \
        "> (rl-even? 1)\n" \
        "<#f\n" \
        "'(0 2)\n"

    parsed = parse_trace_stdout(sample_stdout)

    assert parsed["raw_stdout"].startswith("> (rl-even?")
    assert parsed["trace_events"][0]["direction"] == "call"
    assert parsed["trace_events"][1]["direction"] == "return"
    assert parsed["trace_events"][-1]["direction"] == "output"
    assert parsed["functions"]["rl-even?"]["calls"][0]["result"] == "#t"
    assert parsed["result"] == "'(0 2)"


def test_parse_trace_stdout_unmatched_return_keeps_none_fn_and_output_order():
    sample_stdout = "<#t\nhello\n"

    parsed = parse_trace_stdout(sample_stdout)

    assert parsed["trace_events"][0]["direction"] == "return"
    assert parsed["trace_events"][0]["fn"] is None
    assert parsed["trace_events"][0]["result"] == "#t"
    assert parsed["trace_events"][1] == {"direction": "output", "text": "hello"}
    assert parsed["functions"] == {}
    assert parsed["result"] == "hello"


def test_parse_trace_stdout_malformed_call_keeps_call_event_without_function_binding():
    sample_stdout = "> not-a-valid-trace-call\n<7\n"

    parsed = parse_trace_stdout(sample_stdout)

    assert parsed["trace_events"][0]["direction"] == "call"
    assert parsed["trace_events"][0]["fn"] is None
    assert parsed["trace_events"][1]["direction"] == "return"
    assert parsed["trace_events"][1]["fn"] is None
    assert parsed["functions"] == {}


def test_parse_trace_stdout_nested_calls_backfill_results_to_correct_function_frames():
    sample_stdout = "> (f 1)\n> (g 2)\n<3\n<4\n"

    parsed = parse_trace_stdout(sample_stdout)

    assert parsed["functions"]["g"]["calls"][0]["result"] == "3"
    assert parsed["functions"]["f"]["calls"][0]["result"] == "4"


@pytest.mark.parametrize(
    "lines, expected",
    [
        (
            [
                [
                    {"label": "define", "category": "keyword"},
                    {"label": "x", "category": "variable"},
                    {"label": "1", "category": "number"},
                ],
                [
                    {"label": "even?", "category": "function"},
                    {"label": "x", "category": "variable"},
                ],
            ],
            "(define x 1)\n(even? x)",
        ),
        (
            [
                [
                    {"label": "define", "category": "keyword"},
                    {"label": "x", "category": "variable"},
                    {"label": "list", "category": "keyword"},
                    {"label": "0", "category": "number"},
                    {"label": "1", "category": "number"},
                ],
                [
                    {"label": "map", "category": "function"},
                    {"label": "even?", "category": "condition"},
                    {"label": "x", "category": "variable"},
                ],
            ],
            "(define x (list 0 1))\n(map even? x)",
        ),
        (
            [
                [
                    {"label": "define", "category": "keyword"},
                    {"label": "x", "category": "variable"},
                    {"label": "list", "category": "keyword"},
                    {"label": "0", "category": "number"},
                    {"label": "1", "category": "number"},
                    {"label": "2", "category": "number"},
                    {"label": "3", "category": "number"},
                    {"label": "4", "category": "number"},
                ],
                [
                    {"label": "filter", "category": "function"},
                    {"label": "even?", "category": "condition"},
                    {"label": "x", "category": "variable"},
                ],
            ],
            "(define x (list 0 1 2 3 4))\n(filter even? x)",
        ),
    ],
)
def test_generate_racket_code_multiple_realistic_programs(lines, expected):
    """End-to-end codegen for several teaching examples (define/even?, map, filter)."""

    assert generate_racket_code(lines) == expected


def test_extract_error_line_index_patterns():
    """Error messages mentioning main.rkt:<n>: or 'line N' map to 0-based index."""
    assert extract_error_line_index("main.rkt:3:") == 2
    assert extract_error_line_index("something line 7 blah") == 6
    assert extract_error_line_index("") is None


def test_beautify_stdout_maps_booleans_and_empty():
    """#t/#f map to true/false; empty output becomes a friendly sentence."""
    assert beautify_stdout("#t\n#f") == "true\nfalse"
    assert beautify_stdout("") == "No output."


def test_beautify_stdout_only_whitespace_lines():
    """Whitespace-only stdout lines are treated as no output."""

    assert beautify_stdout(" \n   \n") == "No output."


def test_simplify_error_output_contract_violation():
    """Contract violation errors are rewritten into a friendly type mismatch message."""
    msg = """
even?: contract violation
  expected: integer?
  given: "hello"
""".strip()
    simplified = simplify_error_output(msg)
    assert "Type mismatch in 'even?'" in simplified
    assert "expected an integer" in simplified


def test_simplify_error_output_long_message_truncation():
    """Very long error messages are truncated with an ellipsis."""

    long_err = "\n".join(f"line {i}: something bad" for i in range(20))
    simplified = simplify_error_output(long_err)
    # We should see only a prefix and the trailing ellipsis marker.
    assert "line 0: something bad" in simplified
    assert "line 15" not in simplified
    assert "…" in simplified


def test_format_onecompiler_for_display_success_and_error():
    """OneCompiler result dicts map to green success or red error status+details."""
    ok = {"isValid": True, "simulatedEvaluation": "#t\n1"}
    status, details, color = format_onecompiler_for_display(ok)
    assert status.startswith("Code ran successfully")
    assert "true\n1" in details
    assert color == "green"

    err = {"isValid": False, "message": "Some error"}
    status, details, color = format_onecompiler_for_display(err)
    assert status.startswith("There is an issue")
    assert color == "red"


def test_format_onecompiler_for_display_no_output_sentinel():
    """When OneCompiler sends its 'No output' marker, we show the friendly hint."""

    ok = {
        "isValid": True,
        "simulatedEvaluation": "// OneCompiler: No output\n",
    }
    status, details, color = format_onecompiler_for_display(ok)
    assert status.startswith("Code ran successfully")
    assert "This is normal for definitions" in details
    assert color == "green"


def test_format_onecompiler_for_display_error_prefers_simulated_evaluation_text():
    err = {
        "isValid": False,
        "message": "fallback message",
        "simulatedEvaluation": "main.rkt:5: bad syntax",
    }
    status, details, color = format_onecompiler_for_display(err)

    assert status.startswith("There is an issue")
    assert "main.rkt:5:" in details
    assert "fallback message" not in details
    assert color == "red"


def test_env_truthy_variants():
    """env_truthy interprets 1/true/yes/on as truthy and others as false."""

    # Force known values via os.environ; restore afterwards.
    import os

    old = os.environ.get("_TEST_FLAG")
    try:
        for val in ["1", "true", "TRUE", "yes", "on"]:
            os.environ["_TEST_FLAG"] = val
            assert env_truthy("_TEST_FLAG") is True

        for val in ["0", "false", "no", "off", "", "random"]:
            os.environ["_TEST_FLAG"] = val
            assert env_truthy("_TEST_FLAG") is False

        # Default when variable is missing falls back to "0" (false).
        if "_TEST_FLAG" in os.environ:
            del os.environ["_TEST_FLAG"]
        assert env_truthy("_TEST_FLAG") is False
    finally:
        if old is None:
            os.environ.pop("_TEST_FLAG", None)
        else:
            os.environ["_TEST_FLAG"] = old


def test_select_onecompiler_web_target_localhost_prefers_api():
    api = "https://onecompiler.com/api/code/exec"
    proxy = "https://racket-compiler.abegeb07.workers.dev"
    assert select_onecompiler_web_target(api, proxy, "localhost") == api
    assert select_onecompiler_web_target(api, proxy, "127.0.0.1") == api
    assert select_onecompiler_web_target(api, proxy, "127.0.0.1:8550") == api


def test_select_onecompiler_web_target_remote_prefers_proxy():
    api = "https://onecompiler.com/api/code/exec"
    proxy = "https://racket-compiler.abegeb07.workers.dev"
    assert select_onecompiler_web_target(api, proxy, "gebrekidan-berhe.github.io") == proxy


def test_select_onecompiler_web_target_without_proxy_uses_api():
    api = "https://onecompiler.com/api/code/exec"
    assert select_onecompiler_web_target(api, "", "gebrekidan-berhe.github.io") == api


def test_oc_p0_in_001_build_payload_contract_shape():
    """TEST-ID: OC-P0-IN-001."""
    payload = build_onecompiler_payload("(display 1)", "ABC123")

    assert payload["_id"] == "ABC123"
    assert payload["type"] == "code"
    assert payload["title"] == "ABC123"
    assert payload["visibility"] == "public"
    assert payload["properties"]["language"] == "racket"
    assert payload["properties"]["stdin"] is None
    assert payload["properties"]["files"][0]["name"] == "main.rkt"
    assert payload["properties"]["files"][0]["content"] == "(display 1)"
    assert payload["user"]["_id"] is None


def test_oc_p0_in_002_build_standard_source_prelude_and_code():
    """TEST-ID: OC-P0-IN-002."""
    src = build_onecompiler_standard_source("(map even? x)")
    assert src.startswith("#lang racket/base\n(require racket/list)\n")
    assert src.endswith("(map even? x)")


def test_oc_p0_in_003_trace_source_contains_wrapper_and_user_fn_trace():
    """TEST-ID: OC-P0-IN-003."""
    program_lines = [
        [
            {"label": "define", "category": "keyword"},
            {"label": "item", "category": "variable"},
            {"label": "x", "category": "variable"},
            {"label": "*", "category": "operator"},
            {"label": "x", "category": "variable"},
            {"label": "x", "category": "variable"},
        ],
        [
            {"label": "foldr", "category": "function"},
            {"label": "+", "category": "operator"},
            {"label": "0", "category": "number"},
            {"label": "map", "category": "function"},
            {"label": "item", "category": "variable"},
            {"label": "list", "category": "keyword"},
            {"label": "1", "category": "number"},
            {"label": "2", "category": "number"},
        ],
    ]

    traced = generate_traced_racket_source(program_lines, wrapper_prefix="rl-", traced_builtins={"map", "foldr", "list"})
    src = traced["source"]
    assert "(define (rl-map . args) (apply map args))" in src
    assert "(define (rl-foldr . args) (apply foldr args))" in src
    assert "(trace item)" in src
    assert "(rl-foldr + 0 (rl-map item (rl-list 1 2)))" in src


def test_oc_p0_out_001_parse_response_success_standard_stdout():
    """TEST-ID: OC-P0-OUT-001."""
    out = parse_onecompiler_response_data({"stdout": "6\n"}, parse_trace=False)
    assert out["isValid"] is True
    assert out["message"] == "OneCompiler Check OK."
    assert out["simulatedEvaluation"] == "6"
    assert out["errorLineIndex"] is None


def test_oc_p0_out_002_parse_response_no_output_uses_sentinel():
    """TEST-ID: OC-P0-OUT-002."""
    out = parse_onecompiler_response_data({"stdout": "\n"}, parse_trace=False, no_output_sentinel="SENTINEL")
    assert out["isValid"] is True
    assert out["simulatedEvaluation"] == "SENTINEL"


def test_oc_p0_out_003_parse_response_error_maps_line_index():
    """TEST-ID: OC-P0-OUT-003."""
    out = parse_onecompiler_response_data(
        {"stderr": "main.rkt:3: define: bad syntax", "exception": None},
        parse_trace=False,
    )
    assert out["isValid"] is False
    assert out["message"] == "OneCompiler Error"
    assert out["errorLineIndex"] == 2


def test_oc_p0_out_004_parse_response_trace_mode_has_trace_and_result():
    """TEST-ID: OC-P0-OUT-004."""
    stdout = "> (rl-map even? '(1 2))\n<#f #t\n'(1 2)\n"
    out = parse_onecompiler_response_data({"stdout": stdout}, parse_trace=True)
    assert out["isValid"] is True
    assert out["message"] == "OneCompiler Trace OK."
    assert out["trace"]["trace_events"][0]["direction"] == "call"
    assert out["raw_stdout"].startswith("> (rl-map")


def test_oc_p1_err_001_http_status_result_contract():
    """TEST-ID: OC-P1-ERR-001."""
    res = onecompiler_http_status_result(502, "gateway")
    assert res["isValid"] is False
    assert "502" in res["message"]
    assert res["simulatedEvaluation"] == "gateway"


def test_oc_p1_err_002_http_exception_cloudflare_1010_message():
    """TEST-ID: OC-P1-ERR-002."""
    res = onecompiler_http_exception_result(403, "Forbidden", "blocked 1010")
    assert res["isValid"] is False
    assert "Cloudflare 1010" in res["message"]


def test_oc_p1_err_003_network_timeout_and_url_error_messages():
    """TEST-ID: OC-P1-ERR-003."""
    tmo = onecompiler_timeout_result(9.5)
    net = onecompiler_url_error_result("connection reset")
    assert "timed out" in tmo["message"]
    assert "connection reset" in net["message"]


def test_oc_p1_err_004_web_fetch_error_proxy_vs_direct_messages():
    """TEST-ID: OC-P1-ERR-004."""
    proxy_err = onecompiler_web_fetch_error_result("Failed to fetch", using_proxy=True)
    direct_err = onecompiler_web_fetch_error_result("Failed to fetch", using_proxy=False)
    assert "proxy endpoint" in proxy_err["message"]
    assert "direct OneCompiler calls" in direct_err["message"]


def test_oc_p1_err_005_processing_error_result_contract():
    """TEST-ID: OC-P1-ERR-005."""
    err = onecompiler_processing_error_result(ValueError("bad json"))
    assert err["isValid"] is False
    assert "Processing Error" in err["message"]


@pytest.mark.parametrize("failure", [
    onecompiler_timeout_result(10),
    onecompiler_web_fetch_error_result("Failed to fetch", using_proxy=True),
    onecompiler_url_error_result("connection reset"),
    onecompiler_http_status_result(502, "<html>gateway</html>"),
    onecompiler_http_exception_result(403, "Forbidden", "Origin not allowed"),
    onecompiler_processing_error_result(ValueError("invalid JSON")),
])
def test_service_failure_warns_without_blaming_racket_code(failure):
    status, details, color = format_onecompiler_for_display(failure)
    assert "OneCompiler" in status
    assert details == failure["message"]
    assert color == "amber"
    assert failure["isValid"] is False
    assert failure["errorLineIndex"] is None


def test_real_racket_error_still_uses_compiler_diagnostic():
    result = parse_onecompiler_response_data({"stderr": "main.rkt:3:1: bad syntax"})
    status, details, color = format_onecompiler_for_display(result)
    assert "issue in your code" in status
    assert "bad syntax" in details
    assert color == "red"
