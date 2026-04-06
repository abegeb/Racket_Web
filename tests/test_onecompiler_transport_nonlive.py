import json

from racket_list.core import (
    build_onecompiler_payload,
    build_onecompiler_standard_source,
    build_onecompiler_http_request,
)


def test_oc_p1_int_001_http_request_contract_standard_flow():
    """TEST-ID: OC-P1-INT-001."""
    source = build_onecompiler_standard_source("(map even? x)")
    payload = build_onecompiler_payload(source, "REQ123")

    req, body = build_onecompiler_http_request("https://onecompiler.com/api/code/exec", payload)

    assert req.get_method() == "POST"
    assert req.full_url == "https://onecompiler.com/api/code/exec"
    assert json.loads(body.decode("utf-8")) == payload

    # urllib canonicalizes header names to lowercase keys internally.
    assert req.headers.get("Content-type") == "application/json"
    assert req.headers.get("Accept") == "*/*"
    assert "Mozilla/5.0" in (req.headers.get("User-agent") or "")


def test_oc_p1_int_002_http_request_contract_trace_flow_custom_functions():
    """TEST-ID: OC-P1-INT-002."""
    traced_source = "\n".join(
        [
            "#lang racket/base",
            "(require racket/list)",
            "(require racket/trace)",
            "(define (item x) (* x x))",
            "(trace item)",
            "(foldr + 0 (map item (list 1 2 3)))",
        ]
    )

    payload = build_onecompiler_payload(traced_source, "TRACE999")
    req, body = build_onecompiler_http_request("https://onecompiler.com/api/code/exec", payload)

    sent = json.loads(body.decode("utf-8"))
    assert sent["_id"] == "TRACE999"
    assert sent["properties"]["files"][0]["name"] == "main.rkt"
    assert "(trace item)" in sent["properties"]["files"][0]["content"]
    assert "(foldr + 0 (map item (list 1 2 3)))" in sent["properties"]["files"][0]["content"]
    assert req.get_method() == "POST"
