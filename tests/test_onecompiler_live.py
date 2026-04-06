"""Minimal live integration tests against the real OneCompiler API.

These tests deliberately use the network and depend on the external
OneCompiler service. They should not be run in environments without
internet access or where contacting third-party services is forbidden.

We keep these tests intentionally minimal and mark them so they can be
selected explicitly.
"""

import json
import socket
import urllib.error
import urllib.request

import pytest

from main import ONECOMPILER_API_URL, ONECOMPILER_STATIC_ID


def _has_network(host: str = "onecompiler.com", timeout: float = 3.0) -> bool:
    """Best-effort connectivity check to the given host (TCP)."""
    try:
        socket.setdefaulttimeout(timeout)
        with socket.create_connection((host, 443), timeout=timeout):
            return True
    except OSError:
        return False


def _run_onecompiler_racket(code: str) -> dict:
    """Run Racket code on OneCompiler and return the parsed JSON response."""

    payload = {
        "_id": ONECOMPILER_STATIC_ID,
        "type": "code",
        "title": ONECOMPILER_STATIC_ID,
        "visibility": "public",
        "properties": {
            "language": "racket",
            "files": [
                {
                    "name": "main.rkt",
                    "content": code,
                }
            ],
            "stdin": None,
        },
        "user": {"_id": None},
    }

    data_bytes = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        ONECOMPILER_API_URL,
        data=data_bytes,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    with urllib.request.urlopen(req, timeout=10) as resp:
        status = resp.getcode()
        body = resp.read().decode("utf-8", errors="replace")

    assert 200 <= status < 300, f"Unexpected HTTP status from OneCompiler: {status}"
    return json.loads(body)


def _stdout_text(data: dict) -> str:
    stdout = data.get("stdout") or ""
    return str(stdout).strip()


def _assert_stdout_contains_in_order(stdout: str, parts: list[str]):
    pos = 0
    for part in parts:
        idx = stdout.find(part, pos)
        assert idx != -1, f"Expected stdout to contain {part!r} after position {pos}; got: {stdout!r}"
        pos = idx + len(part)


@pytest.mark.e2e_live
@pytest.mark.onecompiler
def test_onecompiler_racket_program_simple_list_and_map():
    """Send a small Racket program and assert on a reasonable response shape.

    This does NOT assert on exact stdout text (the service may evolve); it only
    checks that the request succeeds and returns a JSON object with the usual
    fields present.
    """

    assert _has_network(), "Network/OneCompiler host not reachable"

    code = """#lang racket/base
(define x (list 0 1))
(map even? x)
"""

    try:
        data = _run_onecompiler_racket(code)
    except urllib.error.HTTPError as ex:
        print(f"OneCompiler HTTPError: {ex.code} {ex.reason}")
        pytest.skip(f"OneCompiler HTTP {ex.code}: {ex.reason}")
    except urllib.error.URLError as ex:
        print(f"OneCompiler URLError: {ex.reason}")
        pytest.skip(f"OneCompiler unreachable: {ex.reason}")

    assert "stdout" in data
    assert "stderr" in data
    assert "exception" in data

    # Optional output assertion (tolerant): we expect a list-like output
    # containing both #t and #f.
    out = _stdout_text(data)
    _assert_stdout_contains_in_order(out, ["(", "#t", "#f", ")"])
