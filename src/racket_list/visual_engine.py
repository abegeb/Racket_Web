"""Run-mode visual animation engine.

Purpose:
- Render normalized run steps/bundles into the instructional animation UI.
- Support sequence preview-only rendering and pause/cancel-safe frame timing.

Dependencies:
- Flet UI primitives and timing utilities only.

Linked usage:
- Called by `src/main.py` sequence renderer (`_render_sequence_step` and preview path).
- Input step schema from `racket_list.run_mode` and `racket_list.run_trace_adapter`.

Traceability:
- REQ-UI-FUNC-023..026: run-mode animation behavior by operation family.
- REQ-UI-FUNC-029: event-scoped preview and deterministic sequence playback.
"""
from __future__ import annotations

import asyncio
import time
from collections import Counter
from typing import Any, Dict, List

import flet as ft

try:
    from pyodide.webloop import run_sync as _pyodide_run_sync  # type: ignore
except Exception:
    _pyodide_run_sync = None


_STAGE_BG = "#111827"
_TEXT_PRIMARY = "#F9FAFB"
_TEXT_MUTED = "#D1D5DB"
_RENDER_CANCELLED_SENTINEL = "__render_cancelled__"


def _format_map_output_value(value: Any) -> str:
    """Format mapped output values consistently for the instructional UI."""

    if isinstance(value, bool):
        return "#t" if value else "#f"
    return str(value)


def build_animation_view(animation_controls: Dict[str, Any]) -> ft.Container:
    """Create a placeholder container; caller populates steps then calls run_visual_simulation."""
    main_container = ft.Container(
        content=ft.Column(
            [ft.ProgressRing(color=_TEXT_PRIMARY), ft.Text(
                "Preparing animation...", size=20, color=_TEXT_PRIMARY)],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        bgcolor=_STAGE_BG,
        alignment=ft.Alignment(0, 0),
        expand=True,
    )
    animation_controls["container"] = main_container
    return main_container


def run_visual_simulation(
    page: ft.Page, page_mode: Dict[str, Any], animation_controls: Dict[str, Any]
) -> None:
    """Render the animation steps using the peer visual language."""

    start_epoch = int(animation_controls.get("render_epoch", 0) or 0)
    web_fast_mode = bool(animation_controls.get("web_fast_mode"))
    cooperative_web_sleep = bool(
        animation_controls.get("cooperative_web_sleep"))

    def _should_cancel() -> bool:
        if page_mode.get("mode") != "run":
            return True
        now_epoch = int(animation_controls.get("render_epoch", 0) or 0)
        return now_epoch != start_epoch

    def sleep(seconds: float) -> None:
        def _sleep_chunk(chunk: float) -> None:
            if cooperative_web_sleep and _pyodide_run_sync is not None:
                try:
                    _pyodide_run_sync(asyncio.sleep(chunk))
                    return
                except Exception:
                    pass
            time.sleep(chunk)

        if web_fast_mode:
            remaining = max(0.0, float(seconds)) * 0.22
            while remaining > 0.0:
                if _should_cancel():
                    raise RuntimeError(_RENDER_CANCELLED_SENTINEL)
                # Keep the current frame visible while paused.
                while bool(animation_controls.get("paused")):
                    if _should_cancel():
                        raise RuntimeError(_RENDER_CANCELLED_SENTINEL)
                    _sleep_chunk(0.02)
                chunk = 0.02 if remaining > 0.02 else remaining
                _sleep_chunk(chunk)
                remaining -= chunk
            if _should_cancel():
                raise RuntimeError(_RENDER_CANCELLED_SENTINEL)
            return

        remaining = max(0.0, float(seconds))
        while remaining > 0.0:
            if _should_cancel():
                raise RuntimeError(_RENDER_CANCELLED_SENTINEL)
            # Hold the current frame while paused.
            while bool(animation_controls.get("paused")):
                if _should_cancel():
                    raise RuntimeError(_RENDER_CANCELLED_SENTINEL)
                _sleep_chunk(0.03)
            chunk = 0.03 if remaining > 0.03 else remaining
            _sleep_chunk(chunk)
            remaining -= chunk
        if _should_cancel():
            raise RuntimeError(_RENDER_CANCELLED_SENTINEL)

    def _get_responsive_width() -> float:
        w = 800
        if page.width and page.width > 200:
            w = page.width
        elif page.window_width and page.window_width > 200:
            w = page.window_width
        animation_controls["last_width"] = w
        return w

    def _get_responsive_height() -> float:
        h = 700
        if page.height and page.height > 200:
            h = page.height
        elif page.window_height and page.window_height > 200:
            h = page.window_height
        return h

    steps: List[Dict[str, Any]] = animation_controls.get("steps", []) or []
    preview_only = bool(animation_controls.get("preview_only"))
    single_step_mode = bool(animation_controls.get("single_step_mode"))
    if single_step_mode and steps:
        try:
            idx = int(animation_controls.get("current_idx", 0) or 0)
        except Exception:
            idx = 0
        idx = max(0, min(idx, len(steps) - 1))
        steps = [steps[idx]]
    main_container: ft.Container | None = animation_controls.get("container")

    if not main_container:
        return

    if not steps:
        result_text = str(animation_controls.get("result_text") or "").strip()
        shown_text = result_text or "No animation steps available for this expression."
        main_container.content = ft.Container(
            content=ft.Column(
                [
                    ft.Text("Evaluation Result", size=28,
                            weight="bold", color=_TEXT_PRIMARY),
                    ft.Container(height=12),
                    ft.Text(shown_text, size=18,
                            color=_TEXT_PRIMARY, selectable=True),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            alignment=ft.Alignment(0, 0),
            expand=True,
        )
        page.update()
        return

    for step in steps:
        if page_mode.get("mode") != "run":
            return

        step_type = step.get("type", "unknown")
        values = step.get("values", [])

        title_text = f"Executing: ({step_type} ...)"
        if step_type == "map":
            title_text = f"Executing: (map {step.get('func_name', 'func')} ...)"
        elif step_type in ["foldr", "foldl"]:
            title_text = f"Executing: ({step_type} {step.get('op', 'op')} {step.get('base', '0')} ...)"
        elif step_type == "filter":
            title_text = f"Executing: (filter {step.get('predicate', 'pred')} ...)"

        main_container.content = ft.Container(
            content=ft.Text(title_text, size=30, weight="bold",
                            color=_TEXT_PRIMARY),
            alignment=ft.Alignment(0, 0),
            expand=True,
        )
        page.update()
        if preview_only:
            return
        sleep(1.0)

        boxes: List[Dict[str, Any]] = []
        stack_controls: List[ft.Control] = []
        start_x = 50
        start_y = 150
        gap = 100
        box_size = 80

        def _row_start_x(item_count: int, step_gap: float = gap, item_w: float = box_size) -> float:
            curr_w = _get_responsive_width()
            if item_count <= 0:
                return (curr_w - item_w) / 2
            content_w = item_w + (max(0, item_count - 1) * step_gap)
            return (curr_w - content_w) / 2

        if step_type == "range":
            start_val = step.get("start", 0)
            end_val = step.get("end", 0)
            base_y = 60

            header_row = ft.Row(
                controls=[
                    ft.Container(
                        content=ft.Text(str(start_val), size=20,
                                        weight="bold", color=ft.Colors.WHITE),
                        width=80,
                        height=80,
                        bgcolor=ft.Colors.ORANGE_500,
                        alignment=ft.Alignment(0, 0),
                        border_radius=10,
                    ),
                    ft.Icon(ft.Icons.ARROW_BACK,
                            color=ft.Colors.CYAN_200, size=30),
                    ft.Text("range", size=24, weight="bold",
                            color=ft.Colors.CYAN_200),
                    ft.Icon(ft.Icons.ARROW_FORWARD,
                            color=ft.Colors.CYAN_200, size=30),
                    ft.Container(
                        content=ft.Text(str(end_val), size=20,
                                        weight="bold", color=ft.Colors.WHITE),
                        width=80,
                        height=80,
                        bgcolor=ft.Colors.ORANGE_500,
                        alignment=ft.Alignment(0, 0),
                        border_radius=10,
                    ),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=10,
            )
            header_container = ft.Container(
                content=header_row,
                left=0,
                right=0,
                top=base_y,
                alignment=ft.Alignment(0, 0),
            )
            stack_controls.extend([header_container])
            stack_controls.append(
                ft.Text(
                    "Generated List",
                    size=20,
                    weight="bold",
                    color=_TEXT_PRIMARY,
                    left=0,
                    right=0,
                    text_align=ft.TextAlign.CENTER,
                    top=base_y + 100,
                )
            )

            main_container.content = ft.Stack(stack_controls, expand=True)
            page.update()
            sleep(1.0)

            generated_boxes: List[ft.Container] = []
            grid_gap_x = 90
            grid_gap_y = 90
            grid_start_y = base_y + 150
            total_count = len(values)
            spawn_left = (_get_responsive_width() / 2) - (box_size / 2)
            spawn_top = base_y

            for val in values:
                if page_mode.get("mode") != "run":
                    return

                _curr_w = _get_responsive_width()
                avail_w = max(_curr_w - 100, 200)
                max_cols = max(1, int(avail_w // grid_gap_x))
                actual_cols = min(total_count, max_cols)
                grid_w = actual_cols * grid_gap_x
                _grid_start_x = (_curr_w - grid_w) / 2

                idx = len(generated_boxes)
                row = idx // actual_cols
                col = idx % actual_cols
                target_left = _grid_start_x + (col * grid_gap_x)
                target_top = grid_start_y + (row * grid_gap_y)

                new_box = ft.Container(
                    content=ft.Text(str(val), size=20,
                                    weight="bold", color=ft.Colors.WHITE),
                    width=80,
                    height=80,
                    bgcolor=ft.Colors.GREEN_500,
                    alignment=ft.Alignment(0, 0),
                    border_radius=10,
                    animate_position=ft.Animation(
                        1000, ft.AnimationCurve.BOUNCE_OUT),
                    animate_opacity=ft.Animation(
                        300, ft.AnimationCurve.EASE_IN),
                    left=spawn_left,
                    top=spawn_top,
                    opacity=0,
                )
                main_container.content.controls.append(new_box)
                page.update()
                new_box.opacity = 1
                page.update()
                sleep(0.1)
                new_box.left = target_left
                new_box.top = target_top
                page.update()
                generated_boxes.append(new_box)
                sleep(0.9)

        elif step_type == "cons":
            element = step.get("element", "?")
            existing_list = step.get("values", [])
            final_list_len = len(existing_list) + 1
            curr_page_w = _get_responsive_width()
            center_x = curr_page_w / 2
            content_w = box_size + (max(0, final_list_len - 1) * gap)
            content_start_x = center_x - (content_w / 2)

            # Single pipeline: closed -> left opens -> extends left (right edge fixed) -> head enters -> closes.
            pipe_top = start_y - 12
            pipe_h = 92
            pipe_pad_right = 28
            pipe_pad_left = 28
            pipe_body_w = content_w + pipe_pad_left + pipe_pad_right
            pipe_left = content_start_x - pipe_pad_left
            pipe_right = pipe_left + pipe_body_w
            box_top = pipe_top + ((pipe_h - box_size) / 2)

            pipe_fill = ft.Container(
                width=pipe_body_w,
                height=pipe_h,
                bgcolor=ft.Colors.with_opacity(0.08, ft.Colors.BLUE_200),
                border_radius=16,
                left=pipe_left,
                top=pipe_top,
                animate_position=ft.Animation(800, ft.AnimationCurve.EASE_OUT),
                animate_size=ft.Animation(800, ft.AnimationCurve.EASE_OUT),
            )
            pipe_top_line = ft.Container(
                width=pipe_body_w,
                height=6,
                bgcolor=ft.Colors.BLUE_400,
                border_radius=4,
                left=pipe_left,
                top=pipe_top,
                animate_position=ft.Animation(800, ft.AnimationCurve.EASE_OUT),
                animate_size=ft.Animation(800, ft.AnimationCurve.EASE_OUT),
            )
            pipe_bottom_line = ft.Container(
                width=pipe_body_w,
                height=6,
                bgcolor=ft.Colors.BLUE_400,
                border_radius=4,
                left=pipe_left,
                top=pipe_top + pipe_h - 6,
                animate_position=ft.Animation(800, ft.AnimationCurve.EASE_OUT),
                animate_size=ft.Animation(800, ft.AnimationCurve.EASE_OUT),
            )
            pipe_right_cap = ft.Container(
                width=6,
                height=pipe_h,
                bgcolor=ft.Colors.BLUE_400,
                border_radius=4,
                left=pipe_right - 6,
                top=pipe_top,
            )
            pipe_left_cap = ft.Container(
                width=6,
                height=pipe_h,
                bgcolor=ft.Colors.BLUE_400,
                border_radius=4,
                left=pipe_left,
                top=pipe_top,
                opacity=1,
                animate_opacity=ft.Animation(
                    250, ft.AnimationCurve.EASE_IN_OUT),
                animate_position=ft.Animation(800, ft.AnimationCurve.EASE_OUT),
            )

            stack_controls.extend(
                [pipe_fill, pipe_top_line, pipe_bottom_line, pipe_right_cap, pipe_left_cap])

            element_box = ft.Container(
                content=ft.Text(str(element), size=20,
                                weight="bold", color=ft.Colors.WHITE),
                width=80,
                height=80,
                bgcolor=ft.Colors.ORANGE_500,
                alignment=ft.Alignment(0, 0),
                border_radius=10,
                left=content_start_x - 120,
                top=box_top,
                animate_position=ft.Animation(800, ft.AnimationCurve.EASE_OUT),
                animate_opacity=400,
            )
            stack_controls.append(element_box)
            for i, val in enumerate(existing_list):
                left_pos = content_start_x + ((i + 1) * gap)
                box = ft.Container(
                    content=ft.Text(str(val), size=20,
                                    weight="bold", color=ft.Colors.WHITE),
                    width=80,
                    height=80,
                    bgcolor=ft.Colors.BLUE_500,
                    alignment=ft.Alignment(0, 0),
                    border_radius=10,
                    left=left_pos,
                    top=box_top,
                    animate_position=ft.Animation(
                        800, ft.AnimationCurve.ELASTIC_OUT),
                    animate_opacity=300,
                )
                boxes.append({"ctrl": box, "val": val})
                stack_controls.append(box)
            main_container.content = ft.Stack(stack_controls, expand=True)
            page.update()

            # Open left side of the pipeline.
            pipe_left_cap.opacity = 0
            page.update()
            sleep(0.5)

            # Extend pipeline to the left while keeping right edge fixed.
            extend_left = 110
            pipe_fill.left = pipe_left - extend_left
            pipe_fill.width = pipe_body_w + extend_left
            pipe_top_line.left = pipe_left - extend_left
            pipe_top_line.width = pipe_body_w + extend_left
            pipe_bottom_line.left = pipe_left - extend_left
            pipe_bottom_line.width = pipe_body_w + extend_left
            pipe_left_cap.left = pipe_left - extend_left
            page.update()

            element_box.left = content_start_x
            page.update()
            sleep(0.8)

            # Close the left side once the new head has entered.
            pipe_left_cap.opacity = 1
            page.update()

            element_box.bgcolor = ft.Colors.GREEN_500
            element_box.border = ft.Border.all(4, ft.Colors.YELLOW)
            page.update()
            sleep(0.5)
            element_box.border = None
            for item in boxes:
                item["ctrl"].border = ft.Border.all(2, ft.Colors.BLUE_200)
                page.update()
            sleep(1.0)

        elif step_type == "first":
            out_val = step.get("out_value", None)
            if not values:
                continue
            start_x = _row_start_x(len(values))
            for i, val in enumerate(values):
                left_pos = start_x + (i * gap)
                box = ft.Container(
                    content=ft.Text(str(val), size=20,
                                    weight="bold", color=ft.Colors.WHITE),
                    width=80,
                    height=80,
                    bgcolor=ft.Colors.BLUE_500,
                    alignment=ft.Alignment(0, 0),
                    border_radius=10,
                    left=left_pos,
                    top=start_y,
                    animate_position=ft.Animation(
                        800, ft.AnimationCurve.ELASTIC_OUT),
                )
                boxes.append(box)
                stack_controls.append(box)
            main_container.content = ft.Stack(stack_controls, expand=True)
            page.update()
            sleep(1.0)
            if boxes:
                boxes[0].bgcolor = ft.Colors.GREEN_500
                boxes[0].border = ft.Border.all(4, ft.Colors.YELLOW)
                page.update()
                sleep(1.5)
            if out_val is not None and boxes:
                result = ft.Container(
                    content=ft.Text(str(out_val), size=40,
                                    weight="bold", color=ft.Colors.WHITE),
                    bgcolor=ft.Colors.TEAL_500,
                    padding=20,
                    border_radius=15,
                    alignment=ft.Alignment(0, 0),
                    left=boxes[0].left,
                    top=boxes[0].top + 120,
                    animate_position=ft.Animation(
                        800, ft.AnimationCurve.BOUNCE_OUT),
                    animate_opacity=400,
                )
                stack_controls.append(result)
                main_container.content = ft.Stack(stack_controls, expand=True)
                page.update()
                result.opacity = 1
                page.update()
                sleep(1.2)

        elif step_type == "rest":
            if not values:
                continue
            start_x = _row_start_x(len(values))
            for i, val in enumerate(values):
                left_pos = start_x + (i * gap)
                box = ft.Container(
                    content=ft.Text(str(val), size=20,
                                    weight="bold", color=ft.Colors.WHITE),
                    width=80,
                    height=80,
                    bgcolor=ft.Colors.BLUE_500,
                    alignment=ft.Alignment(0, 0),
                    border_radius=10,
                    left=left_pos,
                    top=start_y,
                    animate_position=ft.Animation(
                        800, ft.AnimationCurve.ELASTIC_OUT),
                )
                boxes.append(box)
                stack_controls.append(box)
            main_container.content = ft.Stack(stack_controls, expand=True)
            page.update()
            sleep(1.0)
            if boxes:
                first_box = boxes[0]
                first_box.border = ft.Border.all(4, ft.Colors.RED_400)
                first_box.bgcolor = ft.Colors.RED_400
                first_box.opacity = 0.4
                page.update()
                sleep(1.0)
            for b in boxes[1:]:
                b.bgcolor = ft.Colors.GREEN_500
            page.update()
            sleep(1.0)

        elif step_type == "empty?":
            total_count = len(values)
            curr_page_w = _get_responsive_width()
            center_x = curr_page_w / 2
            if total_count <= 1:
                box_w = 120
                gap_inner = 0
            else:
                # Fit all items inside the scanner pipe width on current viewport.
                avail_inner_w = max(220, curr_page_w - 180)
                gap_inner = 8 if total_count <= 6 else 6
                box_w = max(
                    44,
                    min(90, int(
                        (avail_inner_w - (gap_inner * (total_count - 1))) / total_count)),
                )

            content_w = (total_count * box_w) + \
                (max(0, total_count - 1) * gap_inner)
            pipe_w = min(max(260, content_w + 40), max(260, curr_page_w - 80))
            pipe_h = 120
            pipe_left = center_x - (pipe_w / 2)
            pipe_box = ft.Container(
                width=pipe_w,
                height=pipe_h,
                bgcolor=ft.Colors.with_opacity(0.05, ft.Colors.BLUE_200),
                border=ft.Border.all(6, ft.Colors.BLUE_400),
                border_radius=20,
                left=pipe_left,
                top=120,
                alignment=ft.Alignment(0, 0),
                animate_opacity=ft.Animation(500, ft.AnimationCurve.EASE_IN),
            )
            pipe_label = ft.Container(
                content=ft.Text("List values", size=16,
                                color=_TEXT_MUTED, weight="bold"),
                left=0,
                right=0,
                top=86,
                alignment=ft.Alignment(0, 0),
            )
            stack_controls.append(pipe_box)
            stack_controls.append(pipe_label)
            base_y = 120
            item_boxes: List[ft.Container] = []
            if total_count > 0:
                value_font_size = 20 if box_w >= 70 else (
                    16 if box_w >= 55 else 14)
                start_x_inner = center_x - (content_w / 2)
                box_top = base_y + ((pipe_h - 70) / 2)
                for i, val in enumerate(values):
                    left_pos = start_x_inner + (i * (box_w + gap_inner))
                    item_box = ft.Container(
                        content=ft.Text(
                            str(val), size=value_font_size, weight="bold", color=ft.Colors.WHITE),
                        width=box_w,
                        height=70,
                        bgcolor=ft.Colors.BLUE_500,
                        alignment=ft.Alignment(0, 0),
                        border_radius=10,
                        left=left_pos,
                        top=box_top,
                        opacity=0,
                        animate_opacity=ft.Animation(
                            800, ft.AnimationCurve.EASE_IN),
                    )
                    stack_controls.append(item_box)
                    item_boxes.append(item_box)
            main_container.content = ft.Stack(stack_controls, expand=True)
            page.update()
            sleep(1.0)
            pipe_box.opacity = 1
            page.update()
            sleep(1.0)
            for item_box in item_boxes:
                item_box.opacity = 1
            page.update()
            sleep(1.0)
            scanner_bar = ft.Container(
                width=8,
                height=pipe_h - 10,
                bgcolor=ft.Colors.AMBER_400,
                left=pipe_left + 5,
                top=base_y + 5,
                border_radius=4,
                opacity=0,
                shadow=ft.BoxShadow(
                    spread_radius=2, blur_radius=10, color=ft.Colors.AMBER_200),
                animate_position=ft.Animation(
                    2000, ft.AnimationCurve.EASE_IN_OUT),
                animate_opacity=ft.Animation(300, ft.AnimationCurve.EASE_IN),
            )
            check_text = ft.Text(
                "Checking if pipe is empty...", size=20, color=_TEXT_PRIMARY)
            check_container = ft.Container(
                content=check_text,
                left=center_x - 150,
                width=300,
                alignment=ft.Alignment(0, 0),
                top=base_y + pipe_h + 20,
                opacity=0,
                animate_opacity=ft.Animation(500, ft.AnimationCurve.EASE_IN),
            )
            stack_controls.extend([scanner_bar, check_container])
            main_container.content = ft.Stack(stack_controls, expand=True)
            page.update()
            check_container.opacity = 1
            scanner_bar.opacity = 1
            page.update()
            sleep(0.5)
            scanner_bar.left = pipe_left + pipe_w - 13
            page.update()
            sleep(2.2)
            scanner_bar.opacity = 0
            page.update()
            result_bool = step.get("out_value", False)
            if total_count > 0:
                pipe_box.border = ft.Border.all(8, ft.Colors.RED_400)
                check_text.value = "List is not empty!"
                check_text.color = ft.Colors.RED_400
                check_text.weight = "bold"
                page.update()
                sleep(2.0)
            else:
                pipe_box.border = ft.Border.all(8, ft.Colors.GREEN_400)
                check_text.value = "List is empty!"
                check_text.color = ft.Colors.GREEN_400
                check_text.weight = "bold"
                page.update()
                sleep(2.0)
            check_container.opacity = 0
            page.update()
            sleep(0.5)
            final_text_str = "The list is empty" if result_bool else "The list is not empty"
            bool_str = "#true" if result_bool else "#false"
            res_color = ft.Colors.TEAL_ACCENT_400 if result_bool else ft.Colors.RED_ACCENT_400
            res_y = base_y + pipe_h + 60
            result_stack = ft.Container(
                content=ft.Column(
                    [
                        ft.Text(final_text_str, size=24,
                                weight="bold", color=_TEXT_PRIMARY),
                        ft.Container(height=10),
                        ft.Container(
                            content=ft.Text(
                                bool_str, size=50, weight="bold", color=ft.Colors.WHITE),
                            padding=30,
                            bgcolor=res_color,
                            border_radius=20,
                            alignment=ft.Alignment(0, 0),
                            shadow=ft.BoxShadow(
                                spread_radius=1, blur_radius=10, color=ft.Colors.GREY_500),
                        ),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                left=center_x - 200,
                width=400,
                top=res_y,
                opacity=0,
                scale=0.1,
                animate_scale=ft.Animation(800, ft.AnimationCurve.ELASTIC_OUT),
                animate_opacity=ft.Animation(500, ft.AnimationCurve.EASE_IN),
            )
            stack_controls.append(result_stack)
            main_container.content = ft.Stack(stack_controls, expand=True)
            page.update()
            result_stack.opacity = 1
            result_stack.scale = 1.0
            page.update()
            sleep(3.0)

        elif step_type == "display":
            raw_val = str(step.get("value", ""))
            inner_text = raw_val
            has_quotes = False
            if raw_val.startswith('"') and raw_val.endswith('"'):
                inner_text = raw_val[1:-1]
                has_quotes = True
            elif raw_val.startswith("'") and raw_val.endswith("'"):
                inner_text = raw_val[1:-1]
                has_quotes = True
            font_size = 40
            char_w = 24
            content_w = (len(inner_text) * char_w) + 20
            top_y = 100
            bottom_y = 350
            text_color = ft.Colors.CYAN_200
            pipeline_visual = ft.Container(
                width=max(400, content_w + 100),
                height=80,
                border=ft.Border.all(2, ft.Colors.BLUE_GREY_400),
                border_radius=10,
                alignment=ft.Alignment(0, 0),
                bgcolor=ft.Colors.with_opacity(0.1, ft.Colors.BLUE_GREY_100),
            )
            pipeline_box_wrapper = ft.Container(
                content=pipeline_visual,
                left=0,
                right=0,
                top=top_y - 15,
                alignment=ft.Alignment(0, 0),
            )
            stack_controls.append(pipeline_box_wrapper)
            output_label = ft.Text(
                "Console / Screen Display", size=14, color=_TEXT_MUTED)
            output_box_visual = ft.Container(
                content=ft.Column([output_label], alignment=ft.MainAxisAlignment.START,
                                  horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                width=max(500, content_w + 150),
                height=150,
                border=ft.Border.only(
                    top=ft.border.BorderSide(3, ft.Colors.GREEN_400)),
                bgcolor=ft.Colors.with_opacity(0.05, ft.Colors.GREEN_500),
                alignment=ft.Alignment(0, -1),
                padding=10,
            )
            output_box_wrapper = ft.Container(
                content=output_box_visual,
                left=0,
                right=0,
                top=bottom_y,
                alignment=ft.Alignment(0, 0),
            )
            stack_controls.append(output_box_wrapper)
            content_obj = ft.Text(inner_text, size=font_size, weight="bold",
                                  color=text_color, text_align=ft.TextAlign.CENTER)
            content_container_wrapper = ft.Container(
                content=content_obj,
                left=0,
                right=0,
                top=top_y,
                alignment=ft.Alignment(0, 0),
                animate_position=ft.Animation(
                    1200, ft.AnimationCurve.BOUNCE_OUT),
                animate_opacity=ft.Animation(500, ft.AnimationCurve.EASE_IN),
            )
            stack_controls.append(content_container_wrapper)
            quotes_container_wrapper = None
            if has_quotes:
                q_left = ft.Text('"', size=font_size,
                                 weight="bold", color=text_color)
                q_right = ft.Text('"', size=font_size,
                                  weight="bold", color=text_color)
                gap_box = ft.Container(width=content_w)
                quotes_row = ft.Row(controls=[
                                    q_left, gap_box, q_right], alignment=ft.MainAxisAlignment.CENTER, spacing=0)
                quotes_container_wrapper = ft.Container(
                    content=quotes_row,
                    left=0,
                    right=0,
                    top=top_y,
                    alignment=ft.Alignment(0, 0),
                    animate_opacity=ft.Animation(
                        800, ft.AnimationCurve.EASE_IN),
                )
                stack_controls.append(quotes_container_wrapper)
            main_container.content = ft.Stack(stack_controls, expand=True)
            page.update()
            sleep(1.5)
            content_container_wrapper.top = bottom_y + 50
            page.update()
            sleep(1.5)
            if quotes_container_wrapper:
                quotes_container_wrapper.opacity = 0
            page.update()
            sleep(0.5)
            content_obj.color = ft.Colors.GREEN_400
            content_obj.text_align = ft.TextAlign.CENTER
            page.update()
            sleep(1.0)

        elif step_type == "map":
            func_name = step.get("func_name", "func")
            out_values = step.get("out_values", [])
            func_body = str(step.get("func_body") or "").strip()

            def _map_top_label_for_value(current_value: Any) -> str:
                if not func_body:
                    return str(func_name)
                rhs = func_body
                if "->" in rhs:
                    rhs = rhs.split("->", 1)[1].strip()
                rhs = rhs.replace("x", str(current_value))
                if rhs:
                    return f"{func_name} -> {rhs}"
                return str(func_name)

            curr_page_w = _get_responsive_width()
            center_x = curr_page_w / 2
            grid_gap_x = 100
            grid_gap_y = 100
            avail_w = max(curr_page_w - 100, 200)
            max_cols = max(1, int(avail_w // grid_gap_x))
            rows = (len(values) + max_cols - 1) // max_cols
            start_y = 150
            actual_cols = min(len(values), max_cols)
            grid_w = actual_cols * grid_gap_x
            start_left = (curr_page_w - grid_w) / 2
            for i, val in enumerate(values):
                row = i // max_cols
                col = i % max_cols
                left_pos = start_left + (col * grid_gap_x)
                top_pos = start_y + (row * grid_gap_y)
                box = ft.Container(
                    content=ft.Text(str(val), size=20,
                                    weight="bold", color=ft.Colors.WHITE),
                    width=80,
                    height=80,
                    bgcolor=ft.Colors.BLUE_500,
                    alignment=ft.Alignment(0, 0),
                    border_radius=10,
                    animate_position=ft.Animation(
                        500, ft.AnimationCurve.EASE_OUT),
                    left=left_pos,
                    top=top_pos,
                )
                target_val = out_values[i] if i < len(out_values) else val
                boxes.append({"ctrl": box, "val": val,
                             "target_val": target_val})
                stack_controls.append(box)
            first_box_left = start_left
            first_box_top = start_y
            scanner_label = ft.Text(
                str(func_name), weight="bold", color=ft.Colors.YELLOW)
            scanner = ft.Container(
                content=ft.Column(
                    [
                        scanner_label,
                        ft.Icon(ft.Icons.ARROW_DOWNWARD,
                                size=40, color=ft.Colors.YELLOW),
                    ],
                    spacing=0,
                ),
                left=first_box_left,
                top=first_box_top - 90,
                opacity=0,
                animate_opacity=300,
                animate_position=ft.Animation(
                    500, ft.AnimationCurve.EASE_IN_OUT),
            )
            stack_controls.append(scanner)
            main_container.content = ft.Stack(stack_controls, expand=True)
            page.update()
            scanner.opacity = 1
            page.update()
            sleep(1.0)
            for item in boxes:
                if page_mode.get("mode") != "run":
                    return
                scanner.left = item["ctrl"].left
                scanner_label.value = _map_top_label_for_value(item["val"])
                page.update()
                sleep(0.8)
                item["ctrl"].border = ft.Border.all(4, ft.Colors.YELLOW)
                page.update()
                sleep(0.5)
                t_val = item["target_val"]
                item["ctrl"].content.value = _format_map_output_value(t_val)
                item["ctrl"].bgcolor = ft.Colors.GREEN_500
                item["ctrl"].border = None
                page.update()
                sleep(1.5)
            scanner.opacity = 0
            page.update()

        elif step_type == "filter":
            predicate = step.get("predicate", "pred")
            out_values = step.get("out_values", []) or []

            def _norm_atom(value: Any) -> str:
                s = str(value).strip()
                while s and s[0] in "'(":
                    s = s[1:]
                while s and s[-1] == ")":
                    s = s[:-1]
                return s.strip()

            keep_counts = Counter(_norm_atom(v) for v in out_values)
            curr_page_w = _get_responsive_width()
            curr_page_h = _get_responsive_height()
            center_x = curr_page_w / 2
            source_count = max(1, len(values))
            result_count = max(1, len(out_values))
            max_count = max(source_count, result_count)

            safe_w = max(280.0, curr_page_w - 48.0)
            safe_h = max(360.0, curr_page_h - 72.0)
            base_needed_w = max(360.0, (max_count * 100.0) + 60.0)
            base_needed_h = 680.0
            fit_scale = min(1.0, safe_w / base_needed_w,
                            safe_h / base_needed_h)
            # Keep a reasonable minimum layout. Smaller than this may clip by design.
            fit_scale = max(0.72, fit_scale)

            item_w = int(round(80 * fit_scale))
            item_h = item_w
            item_gap = int(round(100 * fit_scale))
            lane_h = max(item_h + 26, int(round(110 * fit_scale)))

            source_w = max(int(220 * fit_scale), (source_count *
                           item_gap) - 20 + int(round(34 * fit_scale)))
            result_w = max(int(220 * fit_scale), (result_count *
                           item_gap) - 20 + int(round(34 * fit_scale)))
            source_w = min(int(safe_w), source_w)
            result_w = min(int(safe_w), result_w)

            source_left = center_x - (source_w / 2)
            result_left = center_x - (result_w / 2)

            title_top = max(26, int(48 * fit_scale))
            source_top = title_top + max(44, int(58 * fit_scale))
            gap_top_to_gate = max(18, int(40 * fit_scale))
            gate_top = source_top + lane_h + gap_top_to_gate
            gap_gate_to_result = max(24, int(52 * fit_scale))
            result_top = gate_top + item_h + gap_gate_to_result

            max_bottom = safe_h - 18
            overflow = (result_top + lane_h) - max_bottom
            if overflow > 0:
                reducible_bottom = max(0, gap_gate_to_result - 18)
                pull_bottom = min(overflow, reducible_bottom)
                gap_gate_to_result -= pull_bottom
                overflow -= pull_bottom
                result_top = gate_top + item_h + gap_gate_to_result
            if overflow > 0:
                reducible_top = max(0, gap_top_to_gate - 14)
                pull_top = min(overflow, reducible_top)
                gap_top_to_gate -= pull_top
                overflow -= pull_top
                gate_top = source_top + lane_h + gap_top_to_gate
                result_top = gate_top + item_h + gap_gate_to_result

            source_items_y = source_top + ((lane_h - item_h) / 2)
            result_items_y = result_top + ((lane_h - item_h) / 2)

            title_row = ft.Container(
                content=ft.Text(
                    f"Applying predicate: {predicate}",
                    size=20,
                    weight="bold",
                    color=_TEXT_PRIMARY,
                ),
                left=0,
                right=0,
                top=title_top,
                alignment=ft.Alignment(0, 0),
            )

            source_lane = ft.Container(
                width=source_w,
                height=lane_h,
                border=ft.Border.all(4, ft.Colors.CYAN_400),
                border_radius=16,
                bgcolor=ft.Colors.with_opacity(0.08, ft.Colors.CYAN_900),
                left=source_left,
                top=source_top,
            )

            gate_w = item_w
            gate_h = item_h
            gate_left = center_x - (gate_w / 2)
            gate_box = ft.Container(
                width=gate_w,
                height=gate_h,
                border=ft.Border.all(4, ft.Colors.AMBER_400),
                border_radius=10,
                bgcolor=ft.Colors.with_opacity(0.1, ft.Colors.AMBER_900),
                left=gate_left,
                top=gate_top,
                alignment=ft.Alignment(0, 0),
                content=ft.Text(str(predicate), size=16,
                                weight="bold", color=ft.Colors.AMBER_200),
            )

            result_lane = ft.Container(
                width=result_w,
                height=lane_h,
                border=ft.Border.all(4, ft.Colors.GREEN_400),
                border_radius=16,
                bgcolor=ft.Colors.with_opacity(0.08, ft.Colors.GREEN_900),
                left=result_left,
                top=result_top,
            )
            result_label = ft.Container(
                content=ft.Text("Result", size=16, weight="bold",
                                color=ft.Colors.GREEN_200),
                left=max(8, result_left - max(int(90 * fit_scale), 70)),
                top=result_top + (lane_h / 2) - 12,
            )

            connector_top_to_gate = ft.Container(
                width=4,
                height=max(8, gate_top - (source_top + lane_h)),
                bgcolor=ft.Colors.BLUE_GREY_200,
                left=center_x - 2,
                top=source_top + lane_h,
            )
            connector_gate_to_result = ft.Container(
                width=4,
                height=max(8, result_top - (gate_top + gate_h)),
                bgcolor=ft.Colors.BLUE_GREY_200,
                left=center_x - 2,
                top=gate_top + gate_h,
            )

            stack_controls.extend(
                [
                    title_row,
                    source_lane,
                    gate_box,
                    result_lane,
                    result_label,
                    connector_top_to_gate,
                    connector_gate_to_result,
                ]
            )

            source_row_w = item_w + (max(0, len(values) - 1) * item_gap)
            source_start_x = center_x - (source_row_w / 2)
            for i, val in enumerate(values):
                left_pos = source_start_x + (i * item_gap)
                box = ft.Container(
                    content=ft.Text(str(val), size=20,
                                    weight="bold", color=ft.Colors.WHITE),
                    width=item_w,
                    height=item_h,
                    bgcolor=ft.Colors.BLUE_500,
                    alignment=ft.Alignment(0, 0),
                    border_radius=10,
                    left=left_pos,
                    top=source_items_y,
                    animate_position=ft.Animation(
                        760, ft.AnimationCurve.EASE_IN_OUT),
                    animate_opacity=ft.Animation(
                        420, ft.AnimationCurve.EASE_IN_OUT),
                )
                boxes.append({"ctrl": box, "val": val})
                stack_controls.append(box)

            main_container.content = ft.Stack(stack_controls, expand=True)
            page.update()
            sleep(0.85)

            kept_so_far = 0
            gate_x = center_x - (item_w / 2)
            gate_y = gate_top + ((gate_h - item_h) / 2)
            result_row_w = item_w + (max(0, len(out_values) - 1) * item_gap)
            result_start_x = center_x - (result_row_w / 2)

            for item in boxes:
                if page_mode.get("mode") != "run":
                    return

                box = item["ctrl"]
                val = item["val"]
                box.border = ft.Border.all(4, ft.Colors.YELLOW_300)
                page.update()
                sleep(0.4)

                # Bring each source item into the predicate gate.
                box.left = gate_x
                box.top = gate_y
                page.update()
                sleep(0.7)

                key = _norm_atom(val)
                if keep_counts.get(key, 0) > 0:
                    keep_counts[key] -= 1
                    box.bgcolor = ft.Colors.GREEN_500
                    box.border = ft.Border.all(2, ft.Colors.GREEN_200)
                    box.left = result_start_x + (kept_so_far * item_gap)
                    box.top = result_items_y
                    kept_so_far += 1
                    page.update()
                    sleep(0.75)
                else:
                    box.bgcolor = ft.Colors.RED_500
                    box.border = ft.Border.all(2, ft.Colors.RED_200)
                    page.update()
                    sleep(0.35)
                    box.opacity = 0
                    page.update()
                    sleep(0.45)

            sleep(0.9)

        elif step_type == "take":
            n = int(step.get("n", 0) or 0)
            out_values = step.get("out_values", []) or []
            start_x = _row_start_x(len(values))

            info = ft.Container(
                content=ft.Text(
                    f"Taking first {n} elements", size=20, weight="bold", color=_TEXT_PRIMARY),
                left=0,
                right=0,
                top=70,
                alignment=ft.Alignment(0, 0),
            )
            stack_controls.append(info)

            for i, val in enumerate(values):
                left_pos = start_x + (i * gap)
                box = ft.Container(
                    content=ft.Text(str(val), size=20,
                                    weight="bold", color=ft.Colors.WHITE),
                    width=80,
                    height=80,
                    bgcolor=ft.Colors.BLUE_500,
                    alignment=ft.Alignment(0, 0),
                    border_radius=10,
                    left=left_pos,
                    top=start_y,
                    animate_position=ft.Animation(
                        900, ft.AnimationCurve.EASE_IN_OUT),
                    animate_opacity=ft.Animation(
                        500, ft.AnimationCurve.EASE_IN_OUT),
                )
                boxes.append({"ctrl": box, "idx": i})
                stack_controls.append(box)

            main_container.content = ft.Stack(stack_controls, expand=True)
            page.update()
            sleep(0.8)

            for item in boxes:
                if page_mode.get("mode") != "run":
                    return
                idx = item["idx"]
                box = item["ctrl"]
                if idx < n:
                    box.bgcolor = ft.Colors.GREEN_500
                    box.top = start_y + 140
                else:
                    box.bgcolor = ft.Colors.RED_400
                    box.opacity = 0.25
                page.update()
                sleep(0.55)

            if out_values:
                out_text = ft.Container(
                    content=ft.Text(
                        f"Result: ({' '.join(str(v) for v in out_values)})", color=_TEXT_PRIMARY, size=18),
                    left=0,
                    right=0,
                    top=start_y + 260,
                    alignment=ft.Alignment(0, 0),
                )
                stack_controls.append(out_text)
                main_container.content = ft.Stack(stack_controls, expand=True)
                page.update()
            sleep(1.0)

        elif step_type in ["foldr", "foldl"]:
            op = step.get("op", "+")
            base_val = step.get("base", 0)
            is_foldl = step_type == "foldl"
            curr_page_w = _get_responsive_width()
            center_x = curr_page_w / 2
            total_content_w = (len(values) * gap) + 150
            block_start_x = center_x - (total_content_w / 2)
            accum_x = block_start_x if is_foldl else block_start_x + \
                (len(values) * gap) + 20
            items_start_x = (
                block_start_x + 150) if is_foldl else block_start_x
            accum_box = ft.Container(
                content=ft.Column(
                    [
                        ft.Text("Accumulator", size=12,
                                color=ft.Colors.WHITE_70),
                        ft.Text(str(base_val), size=30,
                                weight="bold", color=ft.Colors.WHITE),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=2,
                ),
                width=120,
                height=120,
                bgcolor=ft.Colors.ORANGE_700,
                alignment=ft.Alignment(0, 0),
                border_radius=15,
                left=accum_x,
                top=start_y - 20,
                animate_position=ft.Animation(
                    800, ft.AnimationCurve.EASE_IN_OUT),
                animate_scale=ft.Animation(300, ft.AnimationCurve.BOUNCE_OUT),
            )
            for i, val in enumerate(values):
                left_pos = items_start_x + (i * gap)
                box = ft.Container(
                    content=ft.Text(str(val), size=20,
                                    weight="bold", color=ft.Colors.WHITE),
                    width=80,
                    height=80,
                    bgcolor=ft.Colors.BLUE_500,
                    alignment=ft.Alignment(0, 0),
                    border_radius=10,
                    left=left_pos,
                    top=start_y,
                    animate_position=ft.Animation(
                        800, ft.AnimationCurve.ELASTIC_OUT),
                    animate_opacity=300,
                )
                boxes.append({"ctrl": box, "val": val})
                stack_controls.append(box)
            stack_controls.append(accum_box)
            fold_name = "FoldL" if is_foldl else "FoldR"
            exp_text = ft.Text(
                f"Starting {fold_name}...",
                size=20,
                weight="bold",
                color=ft.Colors.CYAN,
                left=start_x,
                top=start_y + 120,
            )
            stack_controls.append(exp_text)
            main_container.content = ft.Stack(stack_controls, expand=True)
            page.update()
            sleep(1)
            items_to_process = boxes if is_foldl else list(reversed(boxes))
            accum_val = base_val
            for item in items_to_process:
                if page_mode.get("mode") != "run":
                    return
                val = item["val"]
                box = item["ctrl"]
                box.border = ft.Border.all(4, ft.Colors.YELLOW)
                page.update()
                exp_text.value = f"Combine: ({op} {val} {accum_val})"
                page.update()
                sleep(0.8)
                # Keep fold visuals consistent: accumulator travels to each item.
                accum_box.left = box.left - 20
                accum_box.top = box.top - 20
                page.update()
                try:
                    v_int = int(val)
                    if hasattr(accum_val, "__add__"):
                        if op == "+":
                            accum_val += v_int
                        elif op == "*":
                            accum_val *= v_int
                        elif op == "-":
                            accum_val = v_int - accum_val
                        elif op == "/":
                            accum_val = v_int / accum_val
                except Exception:
                    pass
                sleep(0.8)
                box.opacity = 0
                page.update()
                accum_box.content.controls[1].value = str(accum_val)
                accum_box.scale = 1.2
                page.update()
                sleep(0.2)
                accum_box.scale = 1.0
                page.update()
                exp_text.value = f"Result so far: {accum_val}"
                page.update()
                sleep(0.5)

        elif step_type == "sort":
            out_values = step.get("out_values", [])
            op_name = step.get("op", "<")
            start_x = _row_start_x(len(values))
            content_w = box_size + (max(0, len(values) - 1) * gap)
            for i, val in enumerate(values):
                left_pos = start_x + (i * gap)
                box = ft.Container(
                    content=ft.Text(str(val), size=20,
                                    weight="bold", color=ft.Colors.WHITE),
                    width=80,
                    height=80,
                    bgcolor=ft.Colors.BLUE_500,
                    alignment=ft.Alignment(0, 0),
                    border_radius=10,
                    left=left_pos,
                    top=start_y,
                    animate_position=ft.Animation(
                        1000, ft.AnimationCurve.EASE_IN_OUT),
                )
                boxes.append({"ctrl": box, "val": val, "original_idx": i})
                stack_controls.append(box)
            main_container.content = ft.Stack(stack_controls, expand=True)
            page.update()
            sleep(1)
            val_to_target_indices: Dict[Any, List[int]] = {}
            for idx, v in enumerate(out_values):
                val_to_target_indices.setdefault(v, []).append(idx)
            for item in boxes:
                val = item["val"]
                target_idx_list = val_to_target_indices.get(val)
                if target_idx_list:
                    target_idx = target_idx_list.pop(0)
                else:
                    target_idx = 0
                item["target_idx"] = target_idx

            title_text = f"Sorting ({op_name})..."
            _current_start_x = (_get_responsive_width() - content_w) / 2

            main_container.content.controls.append(
                ft.Text(title_text, size=24, color=ft.Colors.CYAN,
                        left=_current_start_x, top=start_y - 60)
            )
            page.update()
            sleep(0.5)

            # Width can change during run-mode resize; re-evaluate once before final placement.
            _current_start_x = (_get_responsive_width() - content_w) / 2
            for item in boxes:
                item["ctrl"].left = _current_start_x + \
                    (item["target_idx"] * gap)
                item["ctrl"].bgcolor = ft.Colors.GREEN_600

            page.update()
            sleep(1.5)

        else:
            main_container.content = ft.Container(
                content=ft.Text(
                    f"No visual for step: {step_type}", size=22, color=_TEXT_PRIMARY),
                alignment=ft.Alignment(0, 0),
                expand=True,
            )
            page.update()
            sleep(1.0)

    # End for
