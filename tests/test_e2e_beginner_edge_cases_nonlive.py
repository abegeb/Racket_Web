from __future__ import annotations

import json
import urllib.error
import urllib.request

import pytest


pytestmark = [pytest.mark.e2e]


def _post_raw(server, payload: dict):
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


def test_e2e_beginner_rejects_nested_list_keyword_append_and_keeps_state(e2e_server):
    try:
        status, body = _post_raw(e2e_server, {"action": "clear"})
        assert status == 200
        assert body.get("ok") is True

        status, body = _post_raw(e2e_server, {"action": "set_beginner_mode", "enabled": True})
        assert status == 200
        assert body.get("ok") is True

        status, body = _post_raw(e2e_server, {"action": "append_pill", "line_idx": 0, "pill_id": "kw-list"})
        assert status == 200
        assert body.get("ok") is True

        before = _state(e2e_server)

        status, body = _post_raw(e2e_server, {"action": "append_pill", "line_idx": 0, "pill_id": "kw-list"})
        assert status == 400
        assert body.get("ok") is False

        after = _state(e2e_server)
        assert before.get("lines") == after.get("lines")
        assert before.get("code_view") == after.get("code_view")
    finally:
        _post_raw(e2e_server, {"action": "set_beginner_mode", "enabled": False})


def test_e2e_filter_map_continuation_accepts_callable_and_list_source(e2e_server):
    status, body = _post_raw(e2e_server, {"action": "clear"})
    assert status == 200
    assert body.get("ok") is True

    for payload in [
        {"action": "append_pill", "line_idx": 0, "pill_id": "func-filter"},
        {"action": "append_pill", "line_idx": 0, "pill_id": "cond-even"},
        {"action": "append_pill", "line_idx": 0, "pill_id": "func-map"},
        {"action": "append_pill", "line_idx": 0, "pill_id": "cond-even"},
        {"action": "append_pill", "line_idx": 0, "pill_id": "kw-list"},
        {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "1"},
        {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "2"},
        {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "3"},
    ]:
        status, body = _post_raw(e2e_server, payload)
        assert status == 200, (payload, body)
        assert body.get("ok") is True, (payload, body)

    st = _state(e2e_server)
    code = str(st.get("code_view") or "")
    assert "(filter even? (map even? (list 1 2 3)))" in code


def test_e2e_normal_mode_allows_nested_list_keyword_append(e2e_server):
    status, body = _post_raw(e2e_server, {"action": "clear"})
    assert status == 200
    assert body.get("ok") is True

    status, body = _post_raw(e2e_server, {"action": "set_beginner_mode", "enabled": False})
    assert status == 200
    assert body.get("ok") is True

    status, body = _post_raw(e2e_server, {"action": "append_pill", "line_idx": 0, "pill_id": "kw-list"})
    assert status == 200
    assert body.get("ok") is True

    status, body = _post_raw(e2e_server, {"action": "append_pill", "line_idx": 0, "pill_id": "kw-list"})
    assert status == 200
    assert body.get("ok") is True

    st = _state(e2e_server)
    labels = [p.get("label") for p in (st.get("lines") or [[]])[0]]
    assert labels[:2] == ["list", "list"]


def test_e2e_normal_mode_filter_map_continuation_stays_valid(e2e_server):
    status, body = _post_raw(e2e_server, {"action": "clear"})
    assert status == 200
    assert body.get("ok") is True

    status, body = _post_raw(e2e_server, {"action": "set_beginner_mode", "enabled": False})
    assert status == 200
    assert body.get("ok") is True

    for payload in [
        {"action": "append_pill", "line_idx": 0, "pill_id": "func-filter"},
        {"action": "append_pill", "line_idx": 0, "pill_id": "cond-even"},
        {"action": "append_pill", "line_idx": 0, "pill_id": "func-map"},
        {"action": "append_pill", "line_idx": 0, "pill_id": "cond-even"},
        {"action": "append_pill", "line_idx": 0, "pill_id": "kw-list"},
        {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "4"},
        {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "5"},
    ]:
        status, body = _post_raw(e2e_server, payload)
        assert status == 200, (payload, body)
        assert body.get("ok") is True, (payload, body)

    st = _state(e2e_server)
    code = str(st.get("code_view") or "")
    assert "(filter even? (map even? (list 4 5)))" in code
