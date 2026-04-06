from __future__ import annotations

import json
import urllib.error
import urllib.request

import pytest

from e2e_harness import start_flet_web_server, stop_flet_web_server


def _apply(server, payload: dict, *, timeout: float = 5.0) -> dict:
    req = urllib.request.Request(
        f"{server.e2e_hook_url}/e2e/apply",
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            assert resp.status == 200
            raw = resp.read()
            return json.loads(raw.decode("utf-8")) if raw else {"ok": True}
    except urllib.error.HTTPError as ex:
        body = ""
        try:
            body = ex.read().decode("utf-8")
        except Exception:
            pass
        raise AssertionError(f"E2E apply failed: {payload} -> HTTP {ex.code} {ex.reason}. Body: {body}") from ex


def _state(server, *, timeout: float = 5.0) -> dict:
    with urllib.request.urlopen(f"{server.e2e_hook_url}/e2e/state", timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


@pytest.mark.e2e_live
def test_e2e_beginner_mode_toggle_is_exposed_and_does_not_break_code_view():
    server = start_flet_web_server(
        port=0,
        e2e_http_port=8765,
        env={
            "E2E_TEST_MODE": "1",
            "E2E_STUB_ONECOMPILER": "1",
        },
    )
    try:
        _apply(server, {"action": "clear"})
        _apply(server, {"action": "set_beginner_mode", "enabled": True})

        # Build: (define x 1)
        _apply(server, {"action": "append_pill", "line_idx": 0, "pill_id": "kw-define"})
        _apply(server, {"action": "append_pill", "line_idx": 0, "pill_id": "var-custom", "label": "x"})
        _apply(server, {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "1"})

        st = _state(server)
        code = st.get("code_view") or ""
        assert "(define x 1)" in code

        _apply(server, {"action": "set_beginner_mode", "enabled": False})
        st2 = _state(server)
        assert "(define x 1)" in (st2.get("code_view") or "")
    finally:
        stop_flet_web_server(server)


@pytest.mark.e2e_live
def test_e2e_op_and_even_can_be_set_and_reflected_in_code_view():
    server = start_flet_web_server(
        port=0,
        e2e_http_port=8765,
        env={
            "E2E_TEST_MODE": "1",
            "E2E_STUB_ONECOMPILER": "1",
        },
    )
    try:
        _apply(server, {"action": "clear"})
        _apply(server, {"action": "append_pill", "line_idx": 0, "pill_id": "op-plus"})
        _apply(server, {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "2"})
        _apply(server, {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "3"})

        # Change operator to "*" (op-plus is a dropdown pill in UI)
        _apply(server, {"action": "edit_pill", "line_idx": 0, "pill_idx": 0, "label": "*"})
        st = _state(server)
        assert "(* 2 3)" in (st.get("code_view") or "")

        # Switch to a predicate call: (even? 2)
        _apply(server, {"action": "clear"})
        _apply(server, {"action": "append_pill", "line_idx": 0, "pill_id": "cond-even"})
        _apply(server, {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "2"})
        st2 = _state(server)
        assert "(even? 2)" in (st2.get("code_view") or "")

        # Change even? -> odd?
        _apply(server, {"action": "edit_pill", "line_idx": 0, "pill_idx": 0, "label": "odd?"})
        st3 = _state(server)
        assert "(odd? 2)" in (st3.get("code_view") or "")
    finally:
        stop_flet_web_server(server)


@pytest.mark.e2e_live
def test_e2e_edit_custom_var_and_num_updates_code_view():
    server = start_flet_web_server(
        port=0,
        e2e_http_port=8765,
        env={
            "E2E_TEST_MODE": "1",
            "E2E_STUB_ONECOMPILER": "1",
        },
    )
    try:
        _apply(server, {"action": "clear"})
        _apply(server, {"action": "append_pill", "line_idx": 0, "pill_id": "kw-define"})
        _apply(server, {"action": "append_pill", "line_idx": 0, "pill_id": "var-custom", "label": "x"})
        _apply(server, {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "1"})

        # Edit x -> y
        _apply(server, {"action": "edit_pill", "line_idx": 0, "pill_idx": 1, "label": "y"})
        st = _state(server)
        assert "(define y 1)" in (st.get("code_view") or "")

        # Edit 1 -> 2
        _apply(server, {"action": "edit_pill", "line_idx": 0, "pill_idx": 2, "label": "2"})
        st2 = _state(server)
        assert "(define y 2)" in (st2.get("code_view") or "")
    finally:
        stop_flet_web_server(server)


@pytest.mark.e2e_live
def test_e2e_move_pill_within_and_between_lines_updates_code_view():
    server = start_flet_web_server(
        port=0,
        e2e_http_port=8765,
        env={
            "E2E_TEST_MODE": "1",
            "E2E_STUB_ONECOMPILER": "1",
        },
    )
    try:
        _apply(server, {"action": "clear"})

        # Line 0: (define x 1)
        _apply(server, {"action": "append_pill", "line_idx": 0, "pill_id": "kw-define"})
        _apply(server, {"action": "append_pill", "line_idx": 0, "pill_id": "var-custom", "label": "x"})
        _apply(server, {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "1"})

        _apply(server, {"action": "append_line"})

        # Line 1: (+ 1 2)
        _apply(server, {"action": "append_pill", "line_idx": 1, "pill_id": "op-plus"})
        _apply(server, {"action": "append_pill", "line_idx": 1, "pill_id": "num-custom", "label": "1"})
        _apply(server, {"action": "append_pill", "line_idx": 1, "pill_id": "num-custom", "label": "2"})

        st0 = _state(server)
        code0 = st0.get("code_view") or ""
        assert "(define x 1)" in code0
        assert "(+ 1 2)" in code0

        # Within-line reorder: move the trailing "2" to become the first arg after operator.
        # This should be rejected by rules (operator expects args; still OK as both are values),
        # but it changes order: (+ 2 x)
        _apply(server, {"action": "move_pill", "from_line": 1, "from_index": 2, "to_line": 1, "to_index": 1})
        st1 = _state(server)
        assert "(+ 2 1)" in (st1.get("code_view") or "")

        # Between-line move: move num "1" from define line into expression line (should fail validation).
        # We expect a 400.
        with pytest.raises(AssertionError):
            _apply(server, {"action": "move_pill", "from_line": 0, "from_index": 2, "to_line": 1, "to_index": 3})
    finally:
        stop_flet_web_server(server)
