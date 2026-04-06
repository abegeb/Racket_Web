from racket_list.core import parse_onecompiler_response_data
from racket_list.run_mode import build_animation_steps, bundle_animation_steps
from racket_list.run_trace_adapter import bundles_to_legacy_steps


def _legacy_steps_from_stdout(stdout_text: str):
    parsed = parse_onecompiler_response_data({"stdout": stdout_text}, parse_trace=True)
    assert parsed["isValid"] is True
    trace = parsed["trace"]
    built = build_animation_steps(trace, wrapper_prefix="rl-", trace_meta={"wrappers": set()})
    bundles = bundle_animation_steps(built["steps"])
    return bundles_to_legacy_steps(bundles, wrapper_prefix="rl-")


def test_pipeline_range_trace_to_legacy_step():
    stdout = "> (rl-range 0 4)\n<'(0 1 2 3)\n'(0 1 2 3)\n"

    legacy = _legacy_steps_from_stdout(stdout)

    assert legacy[0]["type"] == "range"
    assert legacy[0]["start"] == 0
    assert legacy[0]["end"] == 4
    assert legacy[0]["values"] == [0, 1, 2, 3]


def test_pipeline_map_trace_to_legacy_step():
    stdout = "> (rl-map add1 '(0 1 2))\n<'(1 2 3)\n'(1 2 3)\n"

    legacy = _legacy_steps_from_stdout(stdout)

    assert legacy[0]["type"] == "map"
    assert legacy[0]["func_name"] == "add1"
    assert legacy[0]["values"] == [0, 1, 2]
    assert legacy[0]["out_values"] == [1, 2, 3]
    assert legacy[0]["func_body"] == "x -> x + 1"


def test_pipeline_map_custom_named_function_uses_trace_value_inference_for_hint():
    stdout = "> (rl-map sqr '(0 3 6))\n<'(0 6 12)\n'(0 6 12)\n"

    legacy = _legacy_steps_from_stdout(stdout)

    assert legacy[0]["type"] == "map"
    assert legacy[0]["func_name"] == "sqr"
    assert legacy[0]["values"] == [0, 3, 6]
    assert legacy[0]["out_values"] == [0, 6, 12]
    assert legacy[0]["func_body"] == "x -> x + x"


def test_pipeline_filter_trace_to_legacy_step():
    stdout = "> (rl-filter even? '(0 1 2 3))\n<'(0 2)\n'(0 2)\n"

    legacy = _legacy_steps_from_stdout(stdout)

    assert legacy[0]["type"] == "filter"
    assert legacy[0]["predicate"] == "even?"
    assert legacy[0]["values"] == [0, 1, 2, 3]
    assert legacy[0]["out_values"] == [0, 2]


def test_pipeline_sort_trace_to_legacy_step():
    stdout = "> (rl-sort '(3 1 2) <)\n<'(1 2 3)\n'(1 2 3)\n"

    legacy = _legacy_steps_from_stdout(stdout)

    assert legacy[0]["type"] == "sort"
    assert legacy[0]["op"] == "<"
    assert legacy[0]["values"] == [3, 1, 2]
    assert legacy[0]["out_values"] == [1, 2, 3]


def test_pipeline_take_trace_to_legacy_step():
    stdout = "> (rl-take '(0 1 2 3) 2)\n<'(0 1)\n'(0 1)\n"

    legacy = _legacy_steps_from_stdout(stdout)

    assert legacy[0]["type"] == "take"
    assert legacy[0]["n"] == 2
    assert legacy[0]["values"] == [0, 1, 2, 3]
    assert legacy[0]["out_values"] == [0, 1]


def test_pipeline_cons_trace_to_legacy_step():
    stdout = "> (rl-cons 1 '(2 3))\n<'(1 2 3)\n'(1 2 3)\n"

    legacy = _legacy_steps_from_stdout(stdout)

    assert legacy[0]["type"] == "cons"
    assert legacy[0]["element"] == 1
    assert legacy[0]["values"] == [2, 3]
    assert legacy[0]["out_values"] == [1, 2, 3]


def test_pipeline_first_trace_to_legacy_step():
    stdout = "> (rl-first '(9 8 7))\n<9\n9\n"

    legacy = _legacy_steps_from_stdout(stdout)

    assert legacy[0]["type"] == "first"
    assert legacy[0]["values"] == [9, 8, 7]
    assert legacy[0]["out_value"] == 9


def test_pipeline_rest_trace_to_legacy_step():
    stdout = "> (rl-rest '(9 8 7))\n<'(8 7)\n'(8 7)\n"

    legacy = _legacy_steps_from_stdout(stdout)

    assert legacy[0]["type"] == "rest"
    assert legacy[0]["values"] == [9, 8, 7]
    assert legacy[0]["out_values"] == [8, 7]


def test_pipeline_empty_trace_to_legacy_step():
    stdout = "> (rl-empty? '())\n<#t\n#t\n"

    legacy = _legacy_steps_from_stdout(stdout)

    assert legacy[0]["type"] == "empty?"
    assert legacy[0]["values"] == []
    assert legacy[0]["out_value"] is True


def test_pipeline_display_trace_to_legacy_step():
    stdout = "> (rl-display '(1 2))\n<#<void>\n(1 2)\n"

    legacy = _legacy_steps_from_stdout(stdout)

    assert legacy[0] == {"type": "display", "value": "(1 2)"}


def test_pipeline_foldl_trace_to_legacy_step():
    stdout = "> (rl-foldl + 0 '(1 2 3))\n<6\n6\n"

    legacy = _legacy_steps_from_stdout(stdout)

    assert legacy[0]["type"] == "foldl"
    assert legacy[0]["op"] == "+"
    assert legacy[0]["base"] == 0
    assert legacy[0]["values"] == [1, 2, 3]


def test_pipeline_foldr_trace_to_legacy_step():
    stdout = "> (rl-foldr + 0 '(1 2 3))\n<6\n6\n"

    legacy = _legacy_steps_from_stdout(stdout)

    assert legacy[0]["type"] == "foldr"
    assert legacy[0]["op"] == "+"
    assert legacy[0]["base"] == 0
    assert legacy[0]["values"] == [1, 2, 3]


def test_pipeline_preserves_operation_order_for_mixed_trace_stream():
    stdout = (
        "> (rl-range 0 3)\n<'(0 1 2)\n"
        "> (rl-map even? '(0 1 2))\n<'(#t #f #t)\n"
        "> (rl-display '(0 1 2))\n<#<void>\n"
        "'(0 1 2)\n"
    )

    legacy = _legacy_steps_from_stdout(stdout)

    assert [step["type"] for step in legacy] == ["range", "map", "display"]
    assert legacy[1]["out_values"] == [True, False, True]
