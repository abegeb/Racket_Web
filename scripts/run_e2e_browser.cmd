@echo off
setlocal

REM Runs PR-safe E2E tests using the Playwright-managed browser in visible mode.
REM The harness closes the Playwright browser after the tests (tabs included).

cd /d "%~dp0.."

set E2E_USE_PLAYWRIGHT=1
set E2E_ALLOW_VISIBLE=1
set E2E_OPEN_BROWSER=1
set E2E_HEADLESS=0
set E2E_PLAYWRIGHT_BROWSER=chromium
set E2E_PLAYWRIGHT_CHANNEL=msedge

uv run pytest -q -m e2e

endlocal
exit /b 0
