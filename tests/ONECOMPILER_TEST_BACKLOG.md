# OneCompiler Test Backlog

Scope: non-live coverage for both OneCompiler flows.

- Flow A: standard check/eval input-output path.
- Flow B: trace/wrapper input-output path.

## P0 (High)

- OC-P0-IN-001: Payload contract shape for standard flow.
  - File: tests/test_core.py
  - Status: implemented
- OC-P0-IN-002: Standard source prelude + student code content integrity.
  - File: tests/test_core.py
  - Status: implemented
- OC-P0-IN-003: Trace source wrapper + custom-function trace correctness.
  - File: tests/test_core.py
  - Status: implemented
- OC-P0-OUT-001: Parse successful stdout for standard flow.
  - File: tests/test_core.py
  - Status: implemented
- OC-P0-OUT-002: Parse no-output sentinel behavior.
  - File: tests/test_core.py
  - Status: implemented
- OC-P0-OUT-003: Parse stderr/exception and map error line index.
  - File: tests/test_core.py
  - Status: implemented
- OC-P0-OUT-004: Parse trace-mode output to trace/result fields.
  - File: tests/test_core.py
  - Status: implemented

## P1 (Medium)

- OC-P1-ERR-001: HTTP non-2xx normalization result contract.
  - File: tests/test_core.py
  - Status: implemented
- OC-P1-ERR-002: Cloudflare 1010 friendly message normalization.
  - File: tests/test_core.py
  - Status: implemented
- OC-P1-ERR-003: Timeout and URL error normalization.
  - File: tests/test_core.py
  - Status: implemented
- OC-P1-ERR-004: Web fetch failed message differs for proxy vs direct mode.
  - File: tests/test_core.py
  - Status: implemented
- OC-P1-ERR-005: Processing-error normalization contract.
  - File: tests/test_core.py
  - Status: implemented
- OC-P1-INT-001: Mocked HTTP request contract for standard flow (method/url/body/headers).
  - File: tests/test_onecompiler_transport_nonlive.py
  - Status: implemented
- OC-P1-INT-002: Mocked HTTP request contract for trace flow content integrity.
  - File: tests/test_onecompiler_transport_nonlive.py
  - Status: implemented

## Updated Source Files

- src/racket_list/core.py
  - Added pure payload, source, response parser, and error-normalization helpers.
- src/main.py
  - Routed OneCompiler payload/source/response/error handling through pure helpers for testability and consistency.
