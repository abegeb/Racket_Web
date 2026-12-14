import flet as ft

from racket_list import visual_engine


class DummyPage:
    def __init__(self):
        self.width = 1024
        self.window_width = 1024
        self.height = 768
        self.window_height = 768
        self.update_calls = 0

    def update(self):
        self.update_calls += 1


def test_run_visual_simulation_preview_only_shows_selected_event_heading():
    page = DummyPage()
    page_mode = {"mode": "run"}
    animation_controls = {
        "steps": [
            {"type": "range", "values": [1, 2, 3]},
            {"type": "filter", "predicate": "even?", "values": [1, 2, 3]},
        ],
        "single_step_mode": True,
        "current_idx": 1,
        "preview_only": True,
        "paused": True,
        "render_epoch": 0,
    }

    visual_engine.build_animation_view(animation_controls)
    visual_engine.run_visual_simulation(page, page_mode, animation_controls)

    content = animation_controls["container"].content
    assert isinstance(content, ft.Container)
    assert isinstance(content.content, ft.Text)
    assert content.content.value == "Executing: (filter even? ...)"
    assert page.update_calls >= 1


def test_format_map_output_value_bool_uses_racket_symbols():
    assert visual_engine._format_map_output_value(True) == "#t"
    assert visual_engine._format_map_output_value(False) == "#f"


def test_format_map_output_value_non_bool_is_stringified():
    assert visual_engine._format_map_output_value(12) == "12"
    assert visual_engine._format_map_output_value("abc") == "abc"


def test_run_visual_simulation_preview_only_clamps_high_index_to_last_step():
    page = DummyPage()
    page_mode = {"mode": "run"}
    animation_controls = {
        "steps": [
            {"type": "range", "values": [1, 2, 3]},
            {"type": "map", "func_name": "even?", "values": [1, 2]},
        ],
        "single_step_mode": True,
        "current_idx": 99,
        "preview_only": True,
        "paused": True,
        "render_epoch": 0,
    }

    visual_engine.build_animation_view(animation_controls)
    visual_engine.run_visual_simulation(page, page_mode, animation_controls)

    content = animation_controls["container"].content
    assert isinstance(content, ft.Container)
    assert isinstance(content.content, ft.Text)
    assert content.content.value == "Executing: (map even? ...)"


def test_run_visual_simulation_preview_only_clamps_negative_index_to_first_step():
    page = DummyPage()
    page_mode = {"mode": "run"}
    animation_controls = {
        "steps": [
            {"type": "range", "values": [1, 2, 3]},
            {"type": "filter", "predicate": "odd?", "values": [1, 2]},
        ],
        "single_step_mode": True,
        "current_idx": -7,
        "preview_only": True,
        "paused": True,
        "render_epoch": 0,
    }

    visual_engine.build_animation_view(animation_controls)
    visual_engine.run_visual_simulation(page, page_mode, animation_controls)

    content = animation_controls["container"].content
    assert isinstance(content, ft.Container)
    assert isinstance(content.content, ft.Text)
    assert content.content.value == "Executing: (range ...)"


def test_run_visual_simulation_no_steps_shows_result_text_fallback():
    page = DummyPage()
    page_mode = {"mode": "run"}
    animation_controls = {
        "steps": [],
        "single_step_mode": True,
        "current_idx": 0,
        "preview_only": False,
        "paused": False,
        "render_epoch": 0,
        "result_text": "'(1 2 3)",
    }

    visual_engine.build_animation_view(animation_controls)
    visual_engine.run_visual_simulation(page, page_mode, animation_controls)

    content = animation_controls["container"].content
    assert isinstance(content, ft.Container)
    assert isinstance(content.content, ft.Column)
    assert page.update_calls >= 1


def _collect_text_values(control):
    values = []
    if control is None:
        return values
    text_value = getattr(control, "value", None)
    if isinstance(control, ft.Text) and text_value is not None:
        values.append(str(text_value))
    child_content = getattr(control, "content", None)
    if child_content is not None:
        values.extend(_collect_text_values(child_content))
    child_controls = getattr(control, "controls", None)
    if child_controls:
        for child in child_controls:
            values.extend(_collect_text_values(child))
    return values


def test_map_even_uses_unified_map_path_without_true_false_buckets(monkeypatch):
    async def _fast_sleep(_seconds):
        return None

    monkeypatch.setattr(visual_engine.asyncio, "sleep", _fast_sleep)
    page = DummyPage()
    page_mode = {"mode": "run"}
    animation_controls = {
        "steps": [
            {
                "type": "map",
                "func_name": "even?",
                "values": [0, 3, 6],
                "out_values": [True, False, True],
            }
        ],
        "single_step_mode": False,
        "preview_only": False,
        "paused": False,
        "render_epoch": 0,
    }

    visual_engine.build_animation_view(animation_controls)
    visual_engine.run_visual_simulation(page, page_mode, animation_controls)

    content = animation_controls["container"].content
    assert isinstance(content, ft.Stack)
    all_text = _collect_text_values(content)
    assert "True" not in all_text
    assert "False" not in all_text
    assert "#t" in all_text
    assert "#f" in all_text


def test_map_step_shows_value_expression_in_top_label_not_box(monkeypatch):
    async def _fast_sleep(_seconds):
        return None

    monkeypatch.setattr(visual_engine.asyncio, "sleep", _fast_sleep)
    page = DummyPage()
    page_mode = {"mode": "run"}
    animation_controls = {
        "steps": [
            {
                "type": "map",
                "func_name": "sqr",
                "func_body": "x -> x + x",
                "values": [0, 3, 6],
                "out_values": [0, 6, 12],
            }
        ],
        "single_step_mode": False,
        "preview_only": False,
        "paused": False,
        "render_epoch": 0,
    }

    visual_engine.build_animation_view(animation_controls)
    visual_engine.run_visual_simulation(page, page_mode, animation_controls)

    content = animation_controls["container"].content
    assert isinstance(content, ft.Stack)
    all_text = _collect_text_values(content)
    assert "sqr -> 6 + 6" in all_text
    assert "6 -> 6 + 6" not in all_text


def test_run_visual_simulation_preview_titles_cover_supported_operations():
    cases = [
        ({"type": "range", "values": [1, 2, 3]}, "Executing: (range ...)"),
        ({"type": "map", "func_name": "add1", "values": [1]}, "Executing: (map add1 ...)"),
        ({"type": "filter", "predicate": "odd?", "values": [1]}, "Executing: (filter odd? ...)"),
        ({"type": "foldl", "op": "+", "base": 0, "values": [1, 2]}, "Executing: (foldl + 0 ...)"),
        ({"type": "foldr", "op": "*", "base": 1, "values": [2, 3]}, "Executing: (foldr * 1 ...)"),
        ({"type": "sort", "values": [3, 2, 1]}, "Executing: (sort ...)"),
        ({"type": "take", "values": [1, 2, 3], "n": 2}, "Executing: (take ...)"),
        ({"type": "cons", "values": [2, 3], "element": 1}, "Executing: (cons ...)"),
        ({"type": "first", "values": [1, 2]}, "Executing: (first ...)"),
        ({"type": "rest", "values": [1, 2]}, "Executing: (rest ...)"),
        ({"type": "empty?", "values": []}, "Executing: (empty? ...)"),
        ({"type": "display", "value": "(1 2 3)"}, "Executing: (display ...)"),
        ({"type": "list", "values": [1, 2]}, "Executing: (list ...)"),
    ]

    for step, expected in cases:
        page = DummyPage()
        page_mode = {"mode": "run"}
        animation_controls = {
            "steps": [step],
            "single_step_mode": True,
            "current_idx": 0,
            "preview_only": True,
            "paused": True,
            "render_epoch": 0,
        }

        visual_engine.build_animation_view(animation_controls)
        visual_engine.run_visual_simulation(page, page_mode, animation_controls)

        content = animation_controls["container"].content
        assert isinstance(content, ft.Container)
        assert isinstance(content.content, ft.Text)
        assert content.content.value == expected
