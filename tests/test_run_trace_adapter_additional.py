from racket_list.run_trace_adapter import bundles_to_legacy_steps


def _bundle(op: str, args=None, result=None, **extra):
    b = {"op": op, "args": list(args or []), "result": result}
    b.update(extra)
    return b


def test_range_infers_start_and_end_from_result_when_args_missing():
    steps = bundles_to_legacy_steps([_bundle("range", args=[], result=[2, 3, 4])])
    assert steps == [{"type": "range", "start": 2, "end": 5, "values": [2, 3, 4]}]


def test_map_infers_callable_from_sub_steps_when_wrapper_fn_hidden():
    bundle = _bundle(
        "map",
        args=["#<procedure:/box/main.rkt:7:7>", "'(1 2)"],
        result=[2, 3],
        sub_steps=[
            {"kind": "call", "fn": "rl-map"},
            {"kind": "call", "fn": "add1"},
        ],
    )
    steps = bundles_to_legacy_steps([bundle], wrapper_prefix="rl-")
    assert steps[0]["type"] == "map"
    assert steps[0]["func_name"] == "add1"
    assert steps[0]["func_body"] == "x -> x + 1"


def test_filter_falls_back_to_even_predicate_when_callable_cannot_resolve():
    bundle = _bundle("filter", args=["#<procedure:/box/main.rkt:7:7>", "'(1 2 3)"], result=[2])
    steps = bundles_to_legacy_steps([bundle])
    assert steps[0]["predicate"] == "even?"


def test_empty_predicate_with_procedure_objects_uses_callable_hint():
    bundle = _bundle(
        "empty?",
        args=["#<procedure:/box/main.rkt:7:7>"],
        result="#f",
        sub_steps=[{"kind": "call", "fn": "my-fn"}],
    )
    steps = bundles_to_legacy_steps([bundle])
    assert steps[0]["type"] == "empty?"
    assert steps[0]["values"] == ["fn()->my-fn"]
    assert steps[0]["out_value"] is False


def test_display_bool_and_scalar_rendering():
    steps = bundles_to_legacy_steps([
        _bundle("display", args=["#t"]),
        _bundle("display", args=["42"]),
    ])
    assert steps[0] == {"type": "display", "value": "#t"}
    assert steps[1] == {"type": "display", "value": "42"}


def test_take_uses_result_length_when_n_missing():
    steps = bundles_to_legacy_steps([_bundle("take", args=[], result=[1, 2])])
    assert steps[0]["type"] == "take"
    assert steps[0]["n"] == 2
    assert steps[0]["values"] == []
    assert steps[0]["out_values"] == [1, 2]


def test_sort_normalizes_ge_procedure_name():
    steps = bundles_to_legacy_steps([_bundle("sort", args=["'(1 2)", "#<procedure:>=>"], result=[2, 1])])
    assert steps[0]["type"] == "sort"
    assert steps[0]["op"] == ">="


def test_unknown_or_empty_op_bundles_are_ignored():
    steps = bundles_to_legacy_steps([{"op": "", "args": []}, {"args": [1]}, _bundle("display", args=["1"])])
    assert steps == [{"type": "display", "value": "1"}]


def test_map_prefers_direct_callable_over_substep_inference():
    bundle = _bundle(
        "map",
        args=["odd?", "'(1 2)"],
        result=[True, False],
        sub_steps=[
            {"kind": "call", "fn": "rl-map"},
            {"kind": "call", "fn": "add1"},
        ],
    )
    steps = bundles_to_legacy_steps([bundle], wrapper_prefix="rl-")

    assert steps[0]["type"] == "map"
    assert steps[0]["func_name"] == "odd?"
    assert steps[0]["func_body"] == "x -> odd?(x)"


def test_map_custom_named_function_infers_symbolic_rule_from_values_not_name():
    bundle = _bundle(
        "map",
        args=["sqr", "'(0 3 6)"],
        result=[0, 6, 12],
    )

    steps = bundles_to_legacy_steps([bundle])

    assert steps[0]["type"] == "map"
    assert steps[0]["func_name"] == "sqr"
    assert steps[0]["func_body"] == "x -> x + x"


def test_map_ambiguous_transform_uses_contextual_f_fallback():
    bundle = _bundle(
        "map",
        args=["mystery", "'(1 2 3)"],
        result=[10, 20, 30],
    )

    steps = bundles_to_legacy_steps([bundle])

    assert steps[0]["type"] == "map"
    assert steps[0]["func_name"] == "mystery"
    assert steps[0]["func_body"] == "x -> f(x)"


def test_empty_predicate_true_result_with_procedure_objects_keeps_values_empty():
    bundle = _bundle(
        "empty?",
        args=["#<procedure:/box/main.rkt:7:7>"],
        result="#t",
        sub_steps=[{"kind": "call", "fn": "my-fn"}],
    )
    steps = bundles_to_legacy_steps([bundle])

    assert steps[0]["type"] == "empty?"
    assert steps[0]["out_value"] is True
    assert steps[0]["values"] == []


def test_sort_falls_back_to_default_operator_when_callable_unresolvable():
    bundle = _bundle(
        "sort",
        args=["'(3 1 2)", "#<procedure:/box/main.rkt:7:7>"],
        result=[1, 2, 3],
    )
    steps = bundles_to_legacy_steps([bundle])

    assert steps[0]["type"] == "sort"
    assert steps[0]["op"] == "<"


def test_display_reconstructs_parenthesized_fragment_tokens():
    steps = bundles_to_legacy_steps([_bundle("display", args=["(1", "2", "3)"])])

    assert steps == [{"type": "display", "value": "(1 2 3)"}]
