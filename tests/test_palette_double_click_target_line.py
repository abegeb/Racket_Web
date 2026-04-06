import pytest


@pytest.mark.e2e
def test_palette_double_click_targets_last_interacted_line(http_post_json):
    """Palette double-click should target last interacted line, not always last line.

    This uses the app's deterministic E2E hook.
    """

    # Build two lines, each starts with a list pill.
    http_post_json("/e2e/apply", {"action": "clear"})
    http_post_json("/e2e/apply", {"action": "append_line"})
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "kw-list"})
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 1, "pill_id": "kw-list"})

    # Mark line 0 as last-interacted, then palette double-click append an element.
    http_post_json("/e2e/apply", {"action": "set_last_interacted_line", "line_idx": 0})
    before = http_post_json("/e2e/state", {})
    before_lines = before.get("lines") or []
    before_len0 = len(before_lines[0]) if len(before_lines) > 0 else 0
    before_len1 = len(before_lines[1]) if len(before_lines) > 1 else 0

    http_post_json("/e2e/apply", {"action": "double_click_palette", "pill_id": "num-custom"})

    state = http_post_json("/e2e/state", {})
    lines = state.get("lines") or []

    # Expect append to target line 0 only (line 1 unchanged).
    assert len(lines) >= 2
    assert len(lines[0]) > before_len0
    assert len(lines[1]) == before_len1
    assert lines[0][0].get("id") == "kw-list"
    assert all(p.get("id") == "num-custom" for p in lines[0][1:])


@pytest.mark.e2e
def test_add_line_selects_new_line_for_palette_append(http_post_json):
    """After Add Line, palette click-add should target the newly added line."""

    http_post_json("/e2e/apply", {"action": "clear"})

    # Build a first line that would reject an operator append after define.
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "kw-define"})
    http_post_json("/e2e/apply", {"action": "set_last_interacted_line", "line_idx": 0})

    # Add a new line and append from palette; this must go to line 1.
    http_post_json("/e2e/apply", {"action": "append_line"})
    result = http_post_json("/e2e/apply", {"action": "double_click_palette", "pill_id": "op-plus"})
    assert result.get("ok") is True
    assert result.get("appended") is True

    state = http_post_json("/e2e/state", {})
    lines = state.get("lines") or []
    assert len(lines) >= 2
    assert len(lines[0]) == 1
    assert len(lines[1]) == 1
    assert lines[1][0].get("id") == "op-plus"


@pytest.mark.e2e
def test_click_line_selects_target_for_palette_append(http_post_json):
    """Clicking a line should set the target for subsequent palette click-add."""

    http_post_json("/e2e/apply", {"action": "clear"})
    http_post_json("/e2e/apply", {"action": "append_line"})
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "kw-list"})
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 1, "pill_id": "kw-list"})

    http_post_json("/e2e/apply", {"action": "click_line", "line_idx": 0})
    before = http_post_json("/e2e/state", {})
    before_lines = before.get("lines") or []
    before_len0 = len(before_lines[0]) if len(before_lines) > 0 else 0
    before_len1 = len(before_lines[1]) if len(before_lines) > 1 else 0

    result = http_post_json("/e2e/apply", {"action": "double_click_palette", "pill_id": "num-custom"})
    assert result.get("ok") is True
    assert result.get("appended") is True

    state = http_post_json("/e2e/state", {})
    lines = state.get("lines") or []
    assert len(lines) >= 2
    assert len(lines[0]) > before_len0
    assert len(lines[1]) == before_len1
    assert all(p.get("id") == "num-custom" for p in lines[0][1:])
