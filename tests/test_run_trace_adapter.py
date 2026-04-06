from racket_list.run_trace_adapter import bundles_to_legacy_steps


def _bundle(op: str, args=None, result=None):
    return {"op": op, "args": list(args or []), "result": result}


def test_display_quoted_list_renders_without_leading_quote_in_animation_value():
    bundles = [_bundle("display", args=["'(1 2 3)"])]

    steps = bundles_to_legacy_steps(bundles)

    assert steps == [{"type": "display", "value": "(1 2 3)"}]


def test_filter_normalizes_fragmented_list_tokens_and_keeps_all_values():
    # Regression: trace can emit list args as fragmented tokens like "'(0" ... "6)".
    bundles = [
        _bundle(
            "filter",
            args=["even?", "'(0", "1", "2", "3", "4", "5", "6)"],
            result=[0, 2, 4, 6],
        )
    ]

    steps = bundles_to_legacy_steps(bundles)

    assert len(steps) == 1
    assert steps[0]["type"] == "filter"
    assert steps[0]["predicate"] == "even?"
    assert steps[0]["values"] == [0, 1, 2, 3, 4, 5, 6]
    assert steps[0]["out_values"] == [0, 2, 4, 6]


def test_map_normalizes_fragmented_list_tokens():
    bundles = [
        _bundle(
            "map",
            args=["add1", "'(0", "1", "2", "3)"],
            result=[1, 2, 3, 4],
        )
    ]

    steps = bundles_to_legacy_steps(bundles)

    assert len(steps) == 1
    assert steps[0]["type"] == "map"
    assert steps[0]["func_name"] == "add1"
    assert steps[0]["values"] == [0, 1, 2, 3]
    assert steps[0]["out_values"] == [1, 2, 3, 4]


def test_sort_normalizes_descending_procedure_name_for_visual_label():
    bundles = [
        _bundle(
            "sort",
            args=["'(78 4 2 1 1 0)", "#<procedure:>>"],
            result=[78, 4, 2, 1, 1, 0],
        )
    ]

    steps = bundles_to_legacy_steps(bundles)

    assert len(steps) == 1
    assert steps[0]["type"] == "sort"
    assert steps[0]["op"] == ">"


def test_cons_normalizes_fragmented_list_tokens_and_preserves_element():
    bundles = [
        _bundle(
            "cons",
            args=["99", "'(0", "1", "2)"],
            result=[99, 0, 1, 2],
        )
    ]

    steps = bundles_to_legacy_steps(bundles)

    assert len(steps) == 1
    assert steps[0]["type"] == "cons"
    assert steps[0]["element"] == 99
    assert steps[0]["values"] == [0, 1, 2]
    assert steps[0]["out_values"] == [99, 0, 1, 2]


def test_cons_preserves_non_numeric_head_value():
    bundles = [
        _bundle(
            "cons",
            args=["hello", "'(world)"],
            result=["hello", "world"],
        )
    ]

    steps = bundles_to_legacy_steps(bundles)

    assert len(steps) == 1
    assert steps[0]["type"] == "cons"
    assert steps[0]["element"] == "hello"
    assert steps[0]["values"] == ["world"]
