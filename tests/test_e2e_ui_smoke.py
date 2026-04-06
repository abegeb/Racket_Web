from __future__ import annotations

import pytest

@pytest.mark.e2e
def test_e2e_can_build_program_via_hook_and_check_syntax(http_post_json):
    # NOTE: Flet web UI runs on Flutter canvaskit and is not DOM-testable.
    # The E2E hook provides deterministic control/verification.

    http_post_json("/e2e/apply", {"action": "clear"})
    # Build: (define x 1)
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "kw-define"})
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "var-custom", "label": "x"})
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "1"})

    http_post_json("/e2e/apply", {"action": "append_line"})
    # Build: (+ x 2)
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 1, "pill_id": "op-plus"})
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 1, "pill_id": "num-custom", "label": "1"})
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 1, "pill_id": "num-custom", "label": "2"})

    st = http_post_json("/e2e/state", {})
    assert st.get("ok") is True
    code = st.get("code_view") or ""
    assert "define" in code
    assert "(+" in code

    http_post_json("/e2e/apply", {"action": "check_syntax"}, timeout=10.0)

    state = http_post_json("/e2e/state", {})
    assert "stubbed OneCompiler OK" in (state.get("status") or "")
