from __future__ import annotations

import json
import urllib.error
import urllib.request

import pytest

from e2e_harness import start_flet_web_server, stop_flet_web_server


@pytest.mark.e2e_live
@pytest.mark.onecompiler
def test_e2e_check_syntax_hits_onecompiler_manual():
    """Manual/optional: exercises the real OneCompiler path via UI.

    Skipped by default in CI/PRs. Run explicitly with:
        uv run pytest -q -m e2e_live

    Requirements:
    - Network access
    - Valid OneCompiler configuration (if needed)
    """

    server = start_flet_web_server(
        port=0,
        e2e_http_port=8766,
        env={
            "E2E_TEST_MODE": "1",
            # Important: DO NOT stub OneCompiler here
            "E2E_STUB_ONECOMPILER": "0",
        },
        timeout_sec=60.0,
    )
    try:
        assert server.e2e_hook_url

        def _apply(payload: dict, *, timeout: float = 5.0) -> None:
            req = urllib.request.Request(
                f"{server.e2e_hook_url}/e2e/apply",
                data=json.dumps(payload).encode("utf-8"),
                method="POST",
                headers={"Content-Type": "application/json"},
            )
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                assert resp.status == 200

        _apply({"action": "clear"})
        _apply({"action": "append_pill", "line_idx": 0, "pill_id": "op-plus"})
        _apply({"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "1"})
        _apply({"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "2"})

        req = urllib.request.Request(
            f"{server.e2e_hook_url}/e2e/apply",
            data=json.dumps({"action": "check_syntax"}).encode("utf-8"),
            method="POST",
            headers={"Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                assert resp.status == 200
        except urllib.error.HTTPError as ex:
            print(f"OneCompiler live check_syntax HTTPError: {ex.code} {ex.reason}")
            pytest.skip(f"OneCompiler live endpoint unavailable: HTTP {ex.code}")
        except urllib.error.URLError as ex:
            print(f"OneCompiler live check_syntax URLError: {ex.reason}")
            pytest.skip(f"OneCompiler live endpoint unreachable: {ex.reason}")

        with urllib.request.urlopen(f"{server.e2e_hook_url}/e2e/state", timeout=5) as resp:
            state = json.loads(resp.read().decode("utf-8"))
            text = (state.get("status") or "").strip()
            assert text
            assert "stubbed OneCompiler OK" not in text
    finally:
        stop_flet_web_server(server)
