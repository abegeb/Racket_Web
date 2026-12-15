# Tech API: OneCompiler Integration

Title: Tech API: OneCompiler Integration
Version: 2.7.0
Status: Baseline
Owner: Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models).
Last updated: 2026-04-03
Summary:
Document the OneCompiler exec API call we use for Racket, including request/response structure and how we map it to the UI.

## Endpoint
- URL: https://onecompiler.com/api/code/exec
- Method: POST
- Content-Type: application/json
- Auth: none

Configuration:
- Defaults live in `src/racket_list/config.py`.
- Override via env vars: `ONECOMPILER_API_URL`, `ONECOMPILER_WEB_PROXY_URL`, `ONECOMPILER_STATIC_ID`, `ONECOMPILER_TIMEOUT_SEC`.
- Runtime source note:
  - `src/main.py` includes a minimal `.env` loader for local runs (`.env.example` is template-only and is not read at runtime).
  - OneCompiler settings are resolved at call time in `src/main.py` after `.env` loading, so local `.env` overrides are honored.
  - Current default web proxy endpoint in config: `https://racket-compiler.abegeb07.workers.dev`.

Runtime transport:
- Desktop/native runtime: uses stdlib `urllib` POST with headers `Content-Type`, `User-Agent`, and `Accept`.
- Web/Pyodide runtime (Flet web / GitHub Pages): uses browser fetch via `pyodide.http.pyfetch`.
  - Target URL in web mode is selected from browser origin at runtime:
    - Local origins (`localhost`, `127.*`) target `ONECOMPILER_API_URL` directly.
    - Non-local origins (for example deployed/static web) target `ONECOMPILER_WEB_PROXY_URL` (with config default fallback).
  - Browser-managed headers apply; we do not set `User-Agent` manually in web mode.
  - Routing is automatic and host-aware via `select_onecompiler_web_target(...)` used by `src/main.py`.

## Request structure (example)
```json
{
  "_id": "<static-or-random-id>",
  "type": "code",
  "title": "<same-as-_id>",
  "visibility": "public",
  "properties": {
    "language": "racket",
    "files": [
      {
        "name": "main.rkt",
        "content": "#lang racket/base\n(require racket/list)\n(define x 1)\n(even? x)"
      }
    ],
    "stdin": null
  },
  "user": {"_id": null}
}
```
Notes:
- We always prepend a small header to the first file we send:

  ```racket
  #lang racket/base
  (require racket/list)
  <student-code-here>
  ```

  - `#lang racket/base` keeps the environment minimal and fast.
  - `(require racket/list)` ensures list helpers such as `map`, `filter`, `foldr`, etc. are always available.

- We currently send a single file `main.rkt` in our OneCompiler request.

### Trace variant (backend-only)
- Purpose: capture ordered call/return traces and final outputs for predicates/list operations to drive future dataflow/animation features.
- Extra header: also `(require racket/trace)`.
- Wrapper pattern per covered built-in (prefix `rl-`): `(define (rl-even? . args) (apply even? args))`; traced with `(trace rl-even?)` and untraced at the end.
- Covered built-ins (current pills): `even?`, `odd?`, `empty?`, `filter`, `map`, `foldr`, `cons`, `first`, `rest`, `list`, `display`.
- User-defined functions are traced directly (no wrapper) by inserting `(trace <fn>)` after their `define` lines.
- Call sites for covered built-ins are substituted to their `rl-` wrappers before sending.
- `_id` is randomized per call (9-char alnum) for trace requests.
- Parsing: stdout is split into ordered events (call/return/output), per-function aggregation, a `result` string from non-trace lines (order preserved), plus `raw_stdout` for debugging.

## Response structure (observed)
```json
{
  "exception": "Error: Command failed: timeout 7 racket main.rkt\n..." | null,
  "stdout": "#t\n" | "#f\n" | "..." | null,
  "stderr": "<compiler/runtime messages>" | null,
  "executionTime": 157,
  "job": {
    "_id": "...",
    "type": "code",
    "title": "...",
    "visibility": "public",
    "properties": {
      "language": "racket",
      "files": [{"name": "main.rkt", "content": "..."}],
      "stdin": null,
      "codeId": "...",
      "outbound": "..."
    },
    "user": {"_id": null}
  },
  "newVisibility": null
}
```

## Mapping to UI
- Success condition: `stderr` is empty and `exception` is null.
  - We show status: "Code ran successfully." (green)
  - Details: `stdout` normalized:
    - `#t` -> `true`, `#f` -> `false`, lines trimmed; if no output -> "No output. This is normal for definitions like (define ...)."
- Error condition: `stderr` non-empty or `exception` present.
  - We compose an error text from `stderr` + `exception`.
  - We strip noisy lines (e.g., "Error: Command failed: ...").
  - If pattern `"<fn>: contract violation\n  expected: <type>\n  given: <value>"` is found, we show:
    - "Type mismatch in '<fn>': expected <friendly-type>, but got <value>."
  - Otherwise we show a shortened first few lines.
  - Status: "There is an issue in your code." (red)
- Line highlight (heuristic):
  - We parse messages like `main.rkt:<n>:` or `line <n>` and highlight line n-1 in the builder.

## Timeouts and errors
- Network errors and HTTP non-2xx responses are surfaced in the Evaluation/Status pane.
- Timeout: OneCompiler appears to run with a short timeout internally (observed `timeout 7` in `exception`). Our own client timeout is controlled by `ONECOMPILER_TIMEOUT_SEC` (default 10s) for both desktop and web paths.
- Web `Network Error: Failed to fetch`: indicates browser-level blocking/unreachable endpoint in web mode.
  - Local origins (`localhost`, `127.*`) use direct API calls; this usually indicates direct API reachability/CORS issues.
  - Non-local origins use the configured proxy endpoint; this usually means the proxy URL is unreachable, blocked, or missing required CORS/origin allowance.
- Web HTTP 403: app surfaces a specific message recommending `ONECOMPILER_WEB_PROXY_URL` for non-local/static web builds when proxy routing is active.
- Reference proxy implementation for deployment: `scripts/cloudflare-worker/onecompiler-proxy.js`.

## Logging (optional)
- Controlled by env var `LOG_ONECOMPILER` (0/1); default 0.
- When enabled, responses are appended to `storage/temp/onecompiler_responses.log` as JSON lines, with a timestamp and minimal payload metadata.

Related docs:
- [Tech Build & Run (UV-only)](Tech_BuildRun.md)
- [Tech Architecture](Tech_Architecture.md)
- [Tech Troubleshooting](Tech_Troubleshooting.md)
- [Document Registry](../Document_Registry.md)

Changelog:
- 2.4.1 (2026-03-18): Document host-aware web target selection (local direct API vs non-local proxy) and route-specific web fetch troubleshooting.
- 2.2.2 (2026-03-17): Clarify default proxy fallback behavior and update web `Failed to fetch` guidance.
- 2.2.1 (2026-03-17): Clarify runtime config source (`.env` vs `.env.example`) and call-time OneCompiler env resolution.
- 2.2.0 (2026-03-17): Add proxy URL configuration and web-target routing details; document `Failed to fetch` and HTTP 403 guidance for static web builds.
- 2.1.0 (2026-03-16): Document runtime-specific transport (desktop `urllib`, web `pyfetch`) and browser-header behavior in web mode.
- 2.0.1 (2026-02-26): Document trace-enabled backend path, wrapper/tracing rules, random `_id`, and parsed output shape.
- 1.2.1 (2025-12-21): Clarify we send a single `main.rkt` file (request structure), not a repo file.
- 1.2.0 (2025-12-21): Note centralized config module and env-var overrides for OneCompiler settings.
- 1.1.0 (2025-12-04): Document explicit `(require racket/list)` wrapper in the Racket file we send.
- 1.0.0 (2025-09-28): Initial version documenting request/response and UI mapping.



