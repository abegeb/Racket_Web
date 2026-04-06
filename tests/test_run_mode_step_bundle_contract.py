from racket_list.run_mode import build_animation_steps, bundle_animation_steps, normalize_fn_name


def test_normalize_fn_name_strips_wrapper_only_when_prefix_matches():
    assert normalize_fn_name("rl-map", "rl-") == "map"
    assert normalize_fn_name("map", "rl-") == "map"


def test_build_animation_steps_creates_fallback_when_no_events():
    out = build_animation_steps({"trace_events": [], "result": "'(1 2)"})
    assert len(out["steps"]) == 1
    assert out["steps"][0]["kind"] == "output"
    assert out["steps"][0]["text"] == "'(1 2)"


def test_build_animation_steps_maps_call_return_output_and_op_tags():
    trace = {
        "trace_events": [
            {"direction": "call", "fn": "rl-map", "args": ["add1", "'(1 2)"]},
            {"direction": "return", "fn": "rl-map", "result": "'(2 3)"},
            {"direction": "output", "fn": "rl-display", "text": "done"},
            {"direction": "noop", "fn": "ignore"},
        ],
        "result": "'(2 3)",
    }
    out = build_animation_steps(trace, wrapper_prefix="rl-", trace_meta={"wrappers": ["display"]})
    assert [s["kind"] for s in out["steps"]] == ["call", "return", "output"]
    assert out["steps"][0]["fn"] == "map"
    assert out["steps"][0]["op_tag"] == "map"
    assert out["steps"][2]["fn"] == "display"
    assert out["steps"][2]["op_tag"] == "display"


def test_bundle_animation_steps_merges_simple_call_return_pair():
    steps = [
        {"kind": "call", "fn": "range", "op_tag": "range", "args": ["1", "3"], "accent": "#1e88e5", "text": "range called"},
        {"kind": "return", "fn": "range", "op_tag": "range", "result": "'(1 2)", "accent": "#2e7d32", "text": "range returned"},
    ]
    bundles = bundle_animation_steps(steps)
    assert len(bundles) == 1
    assert bundles[0]["op"] == "range"
    assert bundles[0]["result"] == "'(1 2)"


def test_bundle_animation_steps_collects_multistep_map_until_matching_return():
    steps = [
        {"kind": "call", "fn": "map", "op_tag": "map", "args": ["add1"], "accent": "#1e88e5", "text": "map called"},
        {"kind": "call", "fn": "add1", "op_tag": None, "args": ["1"], "accent": "#1e88e5", "text": "add1 called"},
        {"kind": "return", "fn": "add1", "op_tag": None, "result": "2", "accent": "#2e7d32", "text": "add1 returned"},
        {"kind": "return", "fn": "map", "op_tag": "map", "result": "'(2)", "accent": "#2e7d32", "text": "map returned"},
    ]
    bundles = bundle_animation_steps(steps)
    assert len(bundles) == 1
    assert bundles[0]["op"] == "map"
    assert bundles[0]["kind"] == "bundle"
    assert len(bundles[0]["sub_steps"]) == 2
    assert bundles[0]["return_step"]["result"] == "'(2)"
