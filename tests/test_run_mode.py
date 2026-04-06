from racket_list.run_mode import (
    can_enter_run_mode,
    create_sequence_state,
    defines_list,
    evaluation_has_result_text,
    has_animatable_legacy_steps,
    reset_sequence_playback_flags,
    resolve_play_start_index,
    result_looks_list_like,
)


def test_evaluation_has_result_text_true():
    assert evaluation_has_result_text("Result: 123")
    assert evaluation_has_result_text("foo\nResult: (list 1 2)\nbar")


def test_evaluation_has_result_text_false():
    assert not evaluation_has_result_text("")
    assert not evaluation_has_result_text("No result")


def test_defines_list_true_when_define_line_contains_list_pill_by_id():
    program_lines = [
        [
            {"id": "kw-define", "label": "define"},
            {"id": "var-x", "label": "x"},
            {"id": "kw-list", "label": "list"},
            {"id": "num-1", "label": "1"},
        ]
    ]
    assert defines_list(program_lines)


def test_defines_list_true_when_define_line_contains_list_pill_by_label():
    program_lines = [
        [
            {"label": "define"},
            {"label": "x"},
            {"label": "list"},
        ]
    ]
    assert defines_list(program_lines)


def test_defines_list_true_when_define_line_contains_range_expression():
    program_lines = [
        [
            {"id": "kw-define", "label": "define"},
            {"id": "var-xs", "label": "xs"},
            {"id": "func-range", "label": "range"},
            {"id": "num-1", "label": "1"},
            {"id": "num-5", "label": "5"},
        ]
    ]
    assert defines_list(program_lines)


def test_defines_list_true_when_define_line_contains_empty_list_literal():
    program_lines = [
        [
            {"id": "kw-define", "label": "define"},
            {"id": "var-xs", "label": "xs"},
            {"id": "list-empty", "label": "'()", "category": "bool_null"},
        ]
    ]
    assert defines_list(program_lines)


def test_defines_list_false_when_define_has_no_list():
    program_lines = [[{"id": "kw-define", "label": "define"}, {"label": "x"}, {"label": "1"}]]
    assert not defines_list(program_lines)


def test_defines_list_false_when_list_not_in_define_line():
    program_lines = [
        [{"id": "kw-list", "label": "list"}],
        [{"id": "kw-define", "label": "define"}, {"label": "x"}, {"label": "1"}],
    ]
    assert not defines_list(program_lines)


def test_has_animatable_legacy_steps_true_for_map_and_empty_predicate():
    assert has_animatable_legacy_steps([{"type": "map"}])
    assert has_animatable_legacy_steps([{"type": "empty?"}])


def test_has_animatable_legacy_steps_false_for_unknown_or_empty_steps():
    assert not has_animatable_legacy_steps([])
    assert not has_animatable_legacy_steps([{"type": "unknown"}])


def test_has_animatable_legacy_steps_ignores_non_dict_and_whitespace_type():
    assert has_animatable_legacy_steps([None, "map", {"type": " map "}, {"type": "filter"}])


def test_can_enter_run_mode_requires_result_text_even_if_steps_or_list_like_exist():
    assert not can_enter_run_mode(
        "Evaluation complete",
        legacy_steps=[{"type": "map"}],
        result_text="'(1 2 3)",
    )


def test_result_looks_list_like_true_for_racket_list_text_forms():
    assert result_looks_list_like("'(1 2 3)")
    assert result_looks_list_like("(1 2 3)")
    assert result_looks_list_like("'()")


def test_result_looks_list_like_false_for_scalar_result_text():
    assert not result_looks_list_like("42")
    assert not result_looks_list_like("#t")
    assert not result_looks_list_like("hello")


def test_can_enter_run_mode_true_for_animatable_steps_without_define_list():
    assert can_enter_run_mode(
        "Result: '(2 4 6)",
        legacy_steps=[{"type": "map", "values": [1, 2, 3], "out_values": [2, 4, 6]}],
        result_text="'(2 4 6)",
    )


def test_can_enter_run_mode_true_for_list_like_fallback_when_no_steps():
    assert can_enter_run_mode(
        "Result: '(1 2 3)",
        legacy_steps=[],
        result_text="'(1 2 3)",
    )


def test_can_enter_run_mode_false_when_no_result_or_non_animatable_scalar():
    assert not can_enter_run_mode("No result", legacy_steps=[{"type": "map"}], result_text="'(1 2)")
    assert not can_enter_run_mode("Result: 42", legacy_steps=[], result_text="42")


def test_resolve_play_start_index_advances_after_event_boundary_pause():
    assert resolve_play_start_index(0, 3, True) == 1
    assert resolve_play_start_index(1, 3, True) == 2


def test_resolve_play_start_index_wraps_from_last_event_boundary_pause():
    assert resolve_play_start_index(2, 3, True) == 0


def test_resolve_play_start_index_keeps_last_when_not_boundary_pause():
    assert resolve_play_start_index(2, 3, False) == 2


def test_resolve_play_start_index_keeps_current_for_mid_sequence_resume():
    assert resolve_play_start_index(1, 4, False) == 1
    assert resolve_play_start_index(0, 0, False) == 0


def test_resolve_play_start_index_clamps_out_of_range_inputs():
    # Negative index clamps to 0; boundary pause advances to next event.
    assert resolve_play_start_index(-5, 3, True) == 1
    # High index clamps to last; boundary pause wraps to first.
    assert resolve_play_start_index(99, 3, True) == 0


def test_resolve_play_start_index_single_step_always_stays_zero():
    assert resolve_play_start_index(0, 1, True) == 0
    assert resolve_play_start_index(3, 1, False) == 0


def test_create_sequence_state_defaults_and_flag_reset():
    state = create_sequence_state()
    assert state["single_step_mode"] is True
    assert state["playing"] is False
    assert state["paused"] is False
    assert state["paused_at_event_end"] is False

    state["playing"] = True
    state["paused"] = True
    state["paused_at_event_end"] = True
    reset_sequence_playback_flags(state)

    assert state["playing"] is True
    assert state["paused"] is False
    assert state["paused_at_event_end"] is False
