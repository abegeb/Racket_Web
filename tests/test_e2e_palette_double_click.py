from __future__ import annotations

import pytest

pytestmark = [pytest.mark.e2e]


def test_e2e_palette_double_click_appends_when_valid(http_post_json):
    http_post_json("/e2e/apply", {"action": "clear"})

    # Start a line with an operator: (+ ...)
    resp1 = http_post_json("/e2e/apply", {"action": "double_click_palette", "pill_id": "op-plus"})
    assert resp1.get("ok") is True
    assert resp1.get("appended") is True

    # Append a number placeholder pill.
    http_post_json("/e2e/apply", {"action": "set_palette_state", "pill_id": "num-custom", "label": "1"})
    resp2 = http_post_json("/e2e/apply", {"action": "double_click_palette", "pill_id": "num-custom"})
    assert resp2.get("ok") is True
    assert resp2.get("appended") is True

    st = http_post_json("/e2e/state", {})
    code = st.get("code_view") or ""
    assert "(+" in code



def test_e2e_palette_double_click_is_noop_when_invalid(http_post_json):
    http_post_json("/e2e/apply", {"action": "clear"})
    http_post_json("/e2e/apply", {"action": "set_palette_state", "pill_id": "num-custom", "label": "num"})

    # Invalid: try to start a line with a number literal.
    resp = http_post_json("/e2e/apply", {"action": "double_click_palette", "pill_id": "num-custom"})
    assert resp.get("ok") is True
    assert resp.get("appended") is False

    st = http_post_json("/e2e/state", {})
    code = st.get("code_view") or ""
    # Line should still be empty.
    assert "num" not in code
    assert "(" not in code
