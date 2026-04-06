from __future__ import annotations

import json
import urllib.error
import urllib.request

import pytest


pytestmark = [pytest.mark.e2e]


def _post(server, payload: dict):
    base = (server.e2e_hook_url or "").rstrip("/")
    req = urllib.request.Request(
        f"{base}/e2e/apply",
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=10.0) as resp:
            body = resp.read().decode("utf-8") if resp else "{}"
            return int(getattr(resp, "status", 200)), json.loads(body or "{}")
    except urllib.error.HTTPError as ex:
        body = ex.read().decode("utf-8") if ex else "{}"
        return int(ex.code), json.loads(body or "{}")


def _state(server) -> dict:
    base = (server.e2e_hook_url or "").rstrip("/")
    with urllib.request.urlopen(f"{base}/e2e/state", timeout=10.0) as resp:
        return json.loads(resp.read().decode("utf-8"))


def test_mutation_success_sequence_keeps_code_view_in_sync(e2e_server):
    assert _post(e2e_server, {"action": "clear"})[0] == 200

    assert _post(e2e_server, {"action": "append_pill", "line_idx": 0, "pill_id": "op-plus"})[0] == 200
    assert _post(e2e_server, {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "1"})[0] == 200
    assert _post(e2e_server, {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "2"})[0] == 200

    status, body = _post(
        e2e_server,
        {"action": "move_pill", "from_line": 0, "from_index": 2, "to_line": 0, "to_index": 1},
    )
    assert status == 200
    assert body.get("ok") is True

    st = _state(e2e_server)
    assert st.get("ok") is True
    assert "(+ 2 1)" in str(st.get("code_view") or "")


def test_mutation_out_of_bounds_move_returns_error_without_state_corruption(e2e_server):
    _post(e2e_server, {"action": "clear"})
    _post(e2e_server, {"action": "append_pill", "line_idx": 0, "pill_id": "op-plus"})
    _post(e2e_server, {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "1"})

    before = _state(e2e_server)

    status, body = _post(
        e2e_server,
        {"action": "move_pill", "from_line": 0, "from_index": 99, "to_line": 0, "to_index": 1},
    )
    assert status == 400
    assert body.get("ok") is False
    assert "out of bounds" in str(body.get("error") or "")

    after = _state(e2e_server)
    assert after.get("ok") is True
    assert before.get("code_view") == after.get("code_view")


def test_mutation_custom_number_blur_error_and_recovery_paths(e2e_server):
    _post(e2e_server, {"action": "clear"})
    _post(e2e_server, {"action": "append_pill", "line_idx": 0, "pill_id": "op-plus"})
    _post(e2e_server, {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "1"})

    # Simulate in-progress invalid builder edit.
    _post(
        e2e_server,
        {"action": "set_pill_label_unvalidated", "line_idx": 0, "pill_idx": 1, "label": "1 2"},
    )
    status_bad, body_bad = _post(
        e2e_server,
        {"action": "commit_custom_number_blur", "line_idx": 0, "pill_idx": 1},
    )
    assert status_bad == 400
    assert body_bad.get("ok") is False
    assert "Bulk input" in str(body_bad.get("error") or "")

    # Recover with a valid single numeric value.
    _post(
        e2e_server,
        {"action": "set_pill_label_unvalidated", "line_idx": 0, "pill_idx": 1, "label": "42"},
    )
    status_ok, body_ok = _post(
        e2e_server,
        {"action": "commit_custom_number_blur", "line_idx": 0, "pill_idx": 1},
    )
    assert status_ok == 200
    assert body_ok.get("ok") is True
    assert body_ok.get("expanded") is False

    st = _state(e2e_server)
    assert "(+ 42)" in str(st.get("code_view") or "")
