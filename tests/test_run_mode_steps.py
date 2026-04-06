import pytest

from racket_list.run_mode import build_animation_steps


def test_build_animation_steps_maps_wrapped_builtins_and_preserves_order():
    trace = {
        "trace_events": [
            {"direction": "call", "fn": "rl-map", "args": ["fn", "(list", "1", "2)"]},
            {"direction": "return", "fn": "rl-map", "result": "(list 2 3)"},
            {"direction": "output", "text": "(2 3)"},
        ],
        "result": "(2 3)",
    }

    built = build_animation_steps(trace, wrapper_prefix="rl-", trace_meta={"wrappers": {"map"}})
    steps = built["steps"]

    assert len(steps) == 3
    assert steps[0]["kind"] == "call"
    assert steps[0]["fn"] == "map"
    assert steps[0]["op_tag"] == "map"
    assert "called" in steps[0]["text"].lower()

    assert steps[1]["kind"] == "return"
    assert "returned" in steps[1]["text"].lower()

    assert steps[2]["kind"] == "output"
    assert "output" in steps[2]["text"].lower()
    assert built["result_text"] == "(2 3)"


def test_build_animation_steps_falls_back_when_no_trace_events():
    trace = {"trace_events": [], "result": "42"}

    built = build_animation_steps(trace)
    steps = built["steps"]

    assert len(steps) == 1
    assert steps[0]["kind"] == "output"
    assert "trace" in steps[0]["text"].lower() or "42" in steps[0]["text"]
    assert built["result_text"] == "42"


def test_build_animation_steps_strips_wrapper_prefix_and_sets_op_tag():
    trace = {
        "trace_events": [
            {"direction": "call", "fn": "rl-filter", "args": ["pred", "(list", "1)"]},
            {"direction": "return", "fn": "rl-filter", "result": "(list 1)"},
            {"direction": "output", "fn": "rl-filter", "text": "(1)"},
        ],
        "result": "(1)",
    }

    built = build_animation_steps(trace, wrapper_prefix="rl-", trace_meta={"wrappers": {"filter"}})
    steps = built["steps"]

    assert [s["fn"] for s in steps] == ["filter", "filter", "filter"]
    assert all(s["op_tag"] == "filter" for s in steps)
    assert built["result_text"] == "(1)"


def test_build_animation_steps_accents_and_text_shapes():
    trace = {
        "trace_events": [
            {"direction": "call", "fn": "map", "args": ["fn", "(list", "1", "2)"]},
            {"direction": "return", "fn": "map", "result": "(list 2 3)"},
            {"direction": "output", "text": "(2 3)"},
        ]
    }

    steps = build_animation_steps(trace)["steps"]

    assert steps[0]["accent"] == "#1e88e5"
    assert "called" in steps[0]["text"].lower()
    assert "fn (list 1 2)" in steps[0]["text"]

    assert steps[1]["accent"] == "#2e7d32"
    assert "returned" in steps[1]["text"].lower()

    assert steps[2]["accent"] == "#424242"
    assert steps[2]["text"].startswith("output")


def test_build_animation_steps_handles_missing_values_and_skips_unknown_direction():
    trace = {
        "trace_events": [
            {"direction": "call", "fn": "map", "args": None},
            {"direction": "bogus", "fn": "map"},
            {"direction": "return", "fn": "map", "result": None},
        ],
        "result": "ok",
    }

    steps = build_animation_steps(trace)["steps"]

    assert len(steps) == 2  # skips bogus
    assert steps[0]["text"] == "map called"
    assert "(no value)" in steps[1]["text"]


def test_build_animation_steps_sets_op_tag_only_for_animated_functions():
    trace = {
        "trace_events": [
            {"direction": "call", "fn": "range"},
            {"direction": "call", "fn": "unknown"},
        ]
    }

    steps = build_animation_steps(trace)["steps"]

    assert steps[0]["op_tag"] == "range"
    assert steps[1]["op_tag"] is None
