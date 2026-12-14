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


@pytest.mark.parametrize(
    "group_names,example_name,expected_snippet",
    [
        (("Tests",), "map even?", "(map even? (range 0 20 3))"),
        (("Lists & Display", "ListsAndDisplay"), "cons-front", "(cons 1 (list 2 3 4))"),
        (("Reducers",), "foldr-sum", "(foldr + 0 (list 1 2 3 4))"),
    ],
)
def test_e2e_import_selected_example_and_stubbed_check_syntax(
    e2e_server,
    group_names: tuple[str, ...],
    example_name: str,
    expected_snippet: str,
):
    status, body = _post_raw(e2e_server, "/e2e/apply", {"action": "clear"})
    assert status == 200
    assert body.get("ok") is True

    status, body = 400, {"ok": False}
    for group_name in group_names:
        status, body = _post_raw(
            e2e_server,
            "/e2e/apply",
            {
                "action": "import_example",
                "group_name": group_name,
                "example_name": example_name,
            },
        )
        if status == 200 and body.get("ok") is True:
            break

    assert status == 200
    assert body.get("ok") is True
    assert body.get("group_name") in group_names
    assert body.get("example_name") == example_name
    assert int(body.get("line_count") or 0) >= 1

    state = _get_state(e2e_server)
    code = str(state.get("code_view") or "")
    assert expected_snippet in code

    status, body = _post_raw(e2e_server, "/e2e/apply", {"action": "check_syntax"})
    assert status == 200
    assert body.get("ok") is True
    assert body.get("stubbed") is True

    state_after_check = _get_state(e2e_server)
    assert "stubbed OneCompiler OK" in str(state_after_check.get("status") or "")


def test_e2e_import_example_unknown_reference_returns_structured_error(e2e_server):
    status, body = _post_raw(
        e2e_server,
        "/e2e/apply",
        {
            "action": "import_example",
            "group_name": "Nope",
            "example_name": "missing",
        },
    )

    assert status == 400
    assert body.get("ok") is False
    assert "Example not found" in str(body.get("error") or "")


def test_e2e_import_example_requires_key_or_group_and_name(e2e_server):
    status, body = _post_raw(
        e2e_server,
        "/e2e/apply",
        {
            "action": "import_example",
        },
    )

    assert status == 400
    assert body.get("ok") is False
    assert "Example not found" in str(body.get("error") or "")
