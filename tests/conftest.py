from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from pathlib import Path

import pytest

from e2e_harness import start_flet_web_server, stop_flet_web_server


@pytest.fixture(scope="session")
def e2e_server():
    """Session-scoped PR-safe E2E server.

    Starts one Flet web server + Playwright-managed browser for the whole test
    session and tears everything down at the end.

    Philosophy: deterministic + isolated. If startup fails, fail fast.
    """

    server = start_flet_web_server(
        port=0,
        e2e_http_port=8765,
        env={
            "E2E_TEST_MODE": "1",
            "E2E_STUB_ONECOMPILER": "1",
            "RACKETLIST_EXAMPLES_DIR": str(Path(__file__).resolve().parent / "fixtures" / "examples"),
        },
        timeout_sec=60.0,
    )
    try:
        yield server
    finally:
        stop_flet_web_server(server)


@pytest.fixture()
def http_post_json(e2e_server):
    """POST JSON to the E2E hook and return decoded JSON.

    This fixture intentionally raises on non-200 responses.
    """

    def _post(path: str, payload: dict, *, timeout: float = 15.0) -> dict:
        base = (e2e_server.e2e_hook_url or "").rstrip("/")
        # `e2e_hook_url` should be the E2E hook base, so callers append '/state',
        # '/apply', etc. Keep this strict to avoid accidental double '/e2e' bases.
        url = f"{base}{path}"
        try:
            # The app implements /e2e/state as GET and /e2e/apply as POST.
            if path.rstrip("/") == "/e2e/state":
                req = urllib.request.Request(url, method="GET")
            else:
                req = urllib.request.Request(
                    url,
                    data=json.dumps(payload).encode("utf-8"),
                    method="POST",
                    headers={"Content-Type": "application/json"},
                )

            with urllib.request.urlopen(req, timeout=timeout) as resp:
                if int(getattr(resp, "status", 200)) != 200:
                    raise AssertionError(f"E2E request failed: HTTP {getattr(resp, 'status', '?')}")
                raw = resp.read()
                return json.loads(raw.decode("utf-8")) if raw else {"ok": True}
        except urllib.error.HTTPError as ex:
            body = ""
            try:
                body = ex.read().decode("utf-8")
            except Exception:
                pass
            raise AssertionError(f"E2E POST failed: {path} {payload} -> HTTP {ex.code} {ex.reason}. Body: {body}") from ex

    return _post


@pytest.fixture(autouse=True)
def _e2e_fail_fast_guard(request):
    """Fail fast if an E2E-marked test is misconfigured.

    - E2E tests require E2E_TEST_MODE=1 (the app hook is enabled).
    """

    if request.node.get_closest_marker("e2e") is None:
        return

    if os.environ.get("E2E_TEST_MODE") not in (None, "1"):
        # If user explicitly disabled it in env, don't silently skip.
        raise RuntimeError("E2E tests require E2E_TEST_MODE=1")


@pytest.fixture(autouse=True)
def _e2e_reset_mode_defaults(request):
    """Keep session-scoped E2E server tests isolated by resetting mode defaults.

    Some contract tests toggle beginner/run modes and rely on a shared e2e_server
    fixture. Reset these flags to a known baseline around each e2e-marked test.
    """

    if request.node.get_closest_marker("e2e") is None:
        yield
        return

    # Resolve e2e_server lazily so non-E2E lanes don't start the web server.
    e2e_server = request.getfixturevalue("e2e_server")

    base = (e2e_server.e2e_hook_url or "").rstrip("/")

    def _post(payload: dict) -> None:
        req = urllib.request.Request(
            f"{base}/e2e/apply",
            data=json.dumps(payload).encode("utf-8"),
            method="POST",
            headers={"Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=10.0):
                pass
        except urllib.error.HTTPError as ex:
            body = ""
            try:
                body = ex.read().decode("utf-8")
            except Exception:
                body = ""
            # Backward compatibility / startup timing: some app builds may not expose
            # set_mode yet (or may surface closure timing errors) when the reset hook runs.
            if payload.get("action") == "set_mode" and ex.code == 400:
                return
            raise RuntimeError(f"E2E mode reset failed for payload={payload!r}: HTTP {ex.code} {body}") from ex

    # Pre-test baseline.
    _post({"action": "set_beginner_mode", "enabled": False})
    _post({"action": "set_mode", "mode": "edit"})

    try:
        yield
    finally:
        # Post-test cleanup.
        _post({"action": "set_beginner_mode", "enabled": False})
        _post({"action": "set_mode", "mode": "edit"})
