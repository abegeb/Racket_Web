from __future__ import annotations

import json
import urllib.error
import urllib.request

import pytest


pytestmark = [pytest.mark.e2e]


def _post_raw(server, path: str, payload: dict | None = None, *, raw_body: bytes | None = None):
    base = (server.e2e_hook_url or "").rstrip("/")
    url = f"{base}{path}"

    if raw_body is not None:
        req = urllib.request.Request(
            url,
            data=raw_body,
            method="POST",
            headers={"Content-Type": "application/json"},
        )
    else:
        data = json.dumps(payload or {}).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=data,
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


def _get_state(server) -> dict:
    base = (server.e2e_hook_url or "").rstrip("/")
    with urllib.request.urlopen(f"{base}/e2e/state", timeout=10.0) as resp:
        return json.loads(resp.read().decode("utf-8"))


def test_e2e_apply_unknown_action_returns_structured_error(e2e_server):
    status, body = _post_raw(e2e_server, "/e2e/apply", {"action": "unknown-action"})

    assert status == 400
    assert body.get("ok") is False
    assert "Unknown action" in str(body.get("error") or "")


def test_e2e_apply_invalid_json_returns_structured_error(e2e_server):
    status, body = _post_raw(e2e_server, "/e2e/apply", raw_body=b"{")

    assert status == 400
    assert body.get("ok") is False
    assert "Invalid JSON" in str(body.get("error") or "")


def test_e2e_apply_invalid_path_returns_not_found(e2e_server):
    status, body = _post_raw(e2e_server, "/e2e/nope", {"action": "clear"})

    assert status == 404
    assert body.get("ok") is False
    assert "Not found" in str(body.get("error") or "")


def test_e2e_set_beginner_mode_response_contract_and_state_read(e2e_server):
    try:
        status, body = _post_raw(e2e_server, "/e2e/apply", {"action": "set_beginner_mode", "enabled": True})

        assert status == 200
        assert body.get("ok") is True
        assert body.get("enabled") is True

        st = _get_state(e2e_server)
        assert st.get("ok") is True
        assert "lines" in st
    finally:
        _post_raw(e2e_server, "/e2e/apply", {"action": "set_beginner_mode", "enabled": False})


def test_e2e_legacy_set_teaching_mode_action_still_supported(e2e_server):
    try:
        status, body = _post_raw(e2e_server, "/e2e/apply", {"action": "set_teaching_mode", "enabled": True})

        assert status == 200
        assert body.get("ok") is True
        assert body.get("enabled") is True
    finally:
        _post_raw(e2e_server, "/e2e/apply", {"action": "set_beginner_mode", "enabled": False})


def test_e2e_append_pill_missing_id_returns_error(e2e_server):
    status, body = _post_raw(e2e_server, "/e2e/apply", {"action": "append_pill", "line_idx": 0})

    assert status == 400
    assert body.get("ok") is False
    assert "pill_id" in str(body.get("error") or "")


def test_e2e_click_line_out_of_bounds_returns_error(e2e_server):
    _post_raw(e2e_server, "/e2e/apply", {"action": "clear"})
    status, body = _post_raw(e2e_server, "/e2e/apply", {"action": "click_line", "line_idx": 99})

    assert status == 400
    assert body.get("ok") is False
    assert "out of bounds" in str(body.get("error") or "")


def test_e2e_import_example_action_contract(e2e_server):
    _post_raw(e2e_server, "/e2e/apply", {"action": "clear"})

    status, body = _post_raw(
        e2e_server,
        "/e2e/apply",
        {
            "action": "import_example",
            "key": "Tests/map even?",
        },
    )

    assert status == 200
    assert body.get("ok") is True
    assert body.get("group_name") == "Tests"
    assert body.get("example_name") == "map even?"
    assert int(body.get("line_count") or 0) >= 1

    state = _get_state(e2e_server)
    assert state.get("ok") is True
    labels_line_0 = [p.get("label") for p in (state.get("lines") or [[]])[0]]
    assert labels_line_0[:3] == ["map", "even?", "range"]
