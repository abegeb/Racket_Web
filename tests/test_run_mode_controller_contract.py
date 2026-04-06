from racket_list.run_mode import (
    bundle_animation_steps,
    create_sequence_state,
    has_animatable_legacy_steps,
    reset_sequence_playback_flags,
    resolve_play_start_index,
)


def test_create_sequence_state_contract_defaults_and_keys():
    state = create_sequence_state()

    expected_keys = {
        "steps",
        "container",
        "single_step_mode",
        "current_idx",
        "playing",
        "rendering",
        "play_task",
        "result_text",
        "resize_epoch",
        "auto_pause_pulse",
        "render_epoch",
        "paused",
        "paused_at_event_end",
    }

    assert set(state.keys()) == expected_keys
    assert state["steps"] == []
    assert state["current_idx"] == 0
    assert state["single_step_mode"] is True
    assert state["playing"] is False
    assert state["rendering"] is False
    assert state["paused"] is False
    assert state["paused_at_event_end"] is False
    assert state["render_epoch"] == 0
    assert state["resize_epoch"] == 0


def test_create_sequence_state_returns_fresh_mutable_fields():
    one = create_sequence_state()
    two = create_sequence_state()

    one["steps"].append({"kind": "output"})
    one["current_idx"] = 5

    assert two["steps"] == []
    assert two["current_idx"] == 0


def test_reset_sequence_playback_flags_preserves_non_pause_state():
    state = create_sequence_state()
    state["playing"] = True
    state["rendering"] = True
    state["current_idx"] = 2
    state["render_epoch"] = 7
    state["resize_epoch"] = 3
    state["paused"] = True
    state["paused_at_event_end"] = True

    reset_sequence_playback_flags(state)

    assert state["paused"] is False
    assert state["paused_at_event_end"] is False
    assert state["playing"] is True
    assert state["rendering"] is True
    assert state["current_idx"] == 2
    assert state["render_epoch"] == 7
    assert state["resize_epoch"] == 3


def test_reset_sequence_playback_flags_is_idempotent():
    state = create_sequence_state()
    reset_sequence_playback_flags(state)
    reset_sequence_playback_flags(state)

    assert state["paused"] is False
    assert state["paused_at_event_end"] is False


def test_resolve_play_start_index_boundary_progression_and_wrap():
    assert resolve_play_start_index(0, 4, True) == 1
    assert resolve_play_start_index(2, 4, True) == 3
    assert resolve_play_start_index(3, 4, True) == 0


def test_resolve_play_start_index_resumes_same_event_when_not_boundary_pause():
    assert resolve_play_start_index(0, 4, False) == 0
    assert resolve_play_start_index(2, 4, False) == 2
    assert resolve_play_start_index(3, 4, False) == 3


def test_resolve_play_start_index_handles_zero_and_clamps_indices():
    assert resolve_play_start_index(99, 0, True) == 0
    assert resolve_play_start_index(-5, 3, False) == 0
    assert resolve_play_start_index(99, 3, False) == 2


def test_has_animatable_legacy_steps_recognizes_all_supported_ops():
    supported_ops = [
        "range",
        "map",
        "filter",
        "sort",
        "take",
        "cons",
        "first",
        "rest",
        "empty?",
        "foldl",
        "foldr",
        "display",
        "list",
    ]

    for op in supported_ops:
        assert has_animatable_legacy_steps([{"type": op}])


def test_bundle_animation_steps_tracks_nested_multi_step_depth_until_matching_return():
    steps = [
        {"kind": "call", "fn": "map", "op_tag": "map", "args": ["f"], "text": "outer call", "accent": "#1e88e5"},
        {"kind": "call", "fn": "map", "op_tag": "map", "args": ["g"], "text": "inner call", "accent": "#1e88e5"},
        {"kind": "return", "fn": "map", "op_tag": "map", "result": "inner done", "text": "inner return", "accent": "#2e7d32"},
        {"kind": "return", "fn": "map", "op_tag": "map", "result": "outer done", "text": "outer return", "accent": "#2e7d32"},
    ]

    bundles = bundle_animation_steps(steps)

    assert len(bundles) == 1
    assert bundles[0]["op"] == "map"
    assert bundles[0]["kind"] == "bundle"
    assert bundles[0]["return_step"]["result"] == "outer done"
    assert len(bundles[0]["sub_steps"]) == 2


def test_bundle_animation_steps_handles_missing_return_for_multi_step_call():
    steps = [
        {"kind": "call", "fn": "filter", "op_tag": "filter", "args": ["pred"], "text": "filter called", "accent": "#1e88e5"},
        {"kind": "call", "fn": "pred", "op_tag": None, "args": ["1"], "text": "pred called", "accent": "#1e88e5"},
        {"kind": "return", "fn": "pred", "op_tag": None, "result": "#f", "text": "pred returned", "accent": "#2e7d32"},
    ]

    bundles = bundle_animation_steps(steps)

    assert len(bundles) == 1
    assert bundles[0]["op"] == "filter"
    assert bundles[0]["kind"] == "bundle"
    assert bundles[0]["return_step"] is None
    assert bundles[0]["result"] is None
    assert len(bundles[0]["sub_steps"]) == 2
