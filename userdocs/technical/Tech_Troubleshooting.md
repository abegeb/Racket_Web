# Tech Troubleshooting

Title: Tech Troubleshooting
Version: 2.7.2
Status: Baseline
Owner: Suharda Silva & Gebrekidan Berhe (co-author GitHub Copilot - a mix of GPT, Claude, and Gemini models).
Last updated: 2026-04-05
Summary:
Engineering-focused troubleshooting for runtime and build issues.

## Runtime issues
- App doesn't start: verify `uv run flet run` output; ensure Python >= 3.10 per pyproject.toml
- UI not updating: call the centralized `_refresh_builder_ui()` helper (which calls `render_expression_lines_ui()`, `update_code_view()`, and `page.update()`).
- Clipboard warning/error in copy buttons:
	- Symptom: `DeprecationWarning: clipboard is deprecated ... Use Clipboard() instead.` or `Page object has no attribute set_clipboard`.
	- Fix: use `ft.Clipboard().set(...)` in async handlers; avoid `page.clipboard` and `page.set_clipboard` in new code.
- Shutdown warning on close:
	- Symptom: `RuntimeWarning: The executor did not finishing joining its threads within 300 seconds.`
	- Cause: long-running/cancelled run-mode render threads still alive during session/window close.
	- Fix: invalidate and cancel run-mode background tasks on mode switch and on page/window close events (`page.on_disconnect`, `page.on_close`, and `page.window.on_event` close path).
- Builder rejects callable after nested map under filter:
	- Symptom: after building `(filter even? map)`, appending a defined function variable is silently rejected.
	- Cause: program-level function-reference validation mismatch in nested map callable slots.
	- Fix: ensure callable variable is defined by a prior function-define line and validate against latest rules path (`validate_program()` nested map callable checks).
- Bracket overlays appear misaligned with expression starts/stops:
	- Symptom: top bars appear to start/end at wrong pills or flow inside line content.
	- Cause: stale/non-updated build or non-code-view-driven overlay assumptions.
	- Fix: verify the code-view-driven overlay implementation is deployed; rebuild, hard-refresh, and confirm overlays render as a separate top layer above line content.

## Build issues
- Missing tooling: run `uv sync`
- Wrong base URL on Uni GitLab Pages: default build target in this repo is `/racket-list/`; for forks use `uv run build-web -- --base-url "/<repo-name>/"`
- Clean/retry: remove stale `build/` artifacts and rebuild

## Logs & diagnostics
- Use simple `print()` statements in handlers for tracing events
- Capture terminal output from UV commands and attach to issues
 - Enable OneCompiler response logging via `.env`:
	 - Create `.env` (copy from `.env.example`) and set `LOG_ONECOMPILER=1`.
	 - Logs are written to `storage/temp/onecompiler_responses.log`.

## OneCompiler issues
- Timeouts or network errors: check connectivity; desktop uses stdlib urllib and web uses browser fetch (`pyfetch`), both using `ONECOMPILER_TIMEOUT_SEC` (default 10s).
- GitHub Pages web error `Network Error: unknown url type: https`: this indicates an older web bundle/runtime path; rebuild and redeploy latest `docs/` and hard-refresh/unregister service worker.
- GitHub Pages web error `Network Error: Failed to fetch`:
	- Local origins (`localhost`, `127.*`) route directly to `ONECOMPILER_API_URL`; verify direct API reachability and browser/network policy.
	- Non-local/deployed origins route to `ONECOMPILER_WEB_PROXY_URL`; ensure the proxy endpoint is reachable and CORS/origin-allow rules include your exact site origin.
	- Override `ONECOMPILER_WEB_PROXY_URL` if you use a different deployed proxy.
	- Ensure proxy URL is absolute and includes scheme, for example `https://racket-compiler.abegeb07.workers.dev`.
- API errors (non-2xx): the status and body are surfaced in the Evaluation/Status pane.
- Error line mapping: heuristic parsing of messages like `main.rkt:3:`; if mapping fails, highlight is not shown.

Related docs:
- [AI Troubleshooting](../ai/AI_Troubleshooting.md)
- [Tech Build & Run (UV-only)](Tech_BuildRun.md)
- [Document Registry](../Document_Registry.md)

Changelog:
- 2.7.2 (2026-04-06): Add diagnostics for nested filter-map callable rejection and code-view-driven bracket overlay alignment/layering issues.
- 2.7.1 (2026-04-05): Align troubleshooting Python floor with pyproject (`>=3.10`).
- 2.5.2 (2026-04-04): Add Flet clipboard API migration guidance (`Clipboard().set`) and executor-thread shutdown warning mitigation for run-mode cancellation hooks.
- 2.4.1 (2026-03-18): Split web `Failed to fetch` guidance by active route (localhost direct API vs non-local proxy) and align metadata.
- 2.2.2 (2026-03-17): Update `Failed to fetch` troubleshooting to reflect current default proxy-fallback behavior.
- 2.2.1 (2026-03-17): Clarify local `.env` requirement for proxy URL when troubleshooting `Failed to fetch`.
- 2.2.0 (2026-03-17): Add `Network Error: Failed to fetch` diagnostics and proxy/origin configuration guidance for static web builds.
- 2.1.0 (2026-03-16): Document web fetch (`pyfetch`) OneCompiler path and the GitHub Pages `unknown url type: https` recovery steps.
- 1.1.2 (2026-01-04): Document `_refresh_builder_ui()` as the preferred UI refresh path.
- 1.1.1 (2025-12-22): Add E2E browser-window troubleshooting (Playwright channel/debug).
- 1.1.0 (2025-09-28): Add .env logging toggle instructions and log path.
- 1.0.1 (2025-09-27): Added OneCompiler troubleshooting.

## E2E browser window issues (Playwright)

If E2E smoke tests open a tab in an already-open browser window, ensure you are using the
Playwright-managed browser mode.

- Recommended (Windows): run `scripts\\run_e2e_browser.cmd`.
- Pin a specific installed browser channel (Chromium only):
	- `E2E_PLAYWRIGHT_CHANNEL=msedge` or `E2E_PLAYWRIGHT_CHANNEL=chrome`
- Enable harness debug logs (prints launch details such as temp profile path):
	- `E2E_DEBUG=1`

Note: Opening the OS default browser is intentionally avoided in the harness because it can reuse an
existing browser profile/window and cannot be reliably closed by the test runner.
- 1.0.0 (2025-09-27): Baseline after review.
- 0.1.1 (2025-09-27): Added Related docs and Changelog sections.
- 0.1.0 (2025-09-27): Initial draft.



