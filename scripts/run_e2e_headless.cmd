@echo off
setlocal

REM Runs PR-safe E2E tests using the Playwright-managed browser in headless mode.
REM This avoids leaving browser windows/tabs open after tests.

cd /d "%~dp0.."

set "E2E_USE_PLAYWRIGHT=1"
set "E2E_HEADLESS=1"

uv run pytest -q -m e2e

endlocal
