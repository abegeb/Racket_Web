from __future__ import annotations

import os
import socket
import subprocess
import time
import urllib.request
import re
from dataclasses import dataclass
from pathlib import Path
import tempfile
import sys


@dataclass(frozen=True)
class FletWebServer:
    process: subprocess.Popen
    url: str
    e2e_hook_url: str
    browser_process: subprocess.Popen | None = None
    playwright: object | None = None
    playwright_browser: object | None = None
    playwright_context: object | None = None
    playwright_page: object | None = None


def _env_flag(name: str, default: bool = False) -> bool:
    val = os.environ.get(name)
    if val is None:
        return default
    return str(val).strip().lower() in {"1", "true", "yes", "y", "on"}


def _e2e_log(msg: str) -> None:
    if not _env_flag("E2E_DEBUG", default=False):
        return
    try:
        print(f"[e2e_harness] {msg}", file=sys.stderr, flush=True)
    except Exception:
        pass


def _open_browser_window(url: str) -> subprocess.Popen | None:
    """Open a dedicated browser window for the test session.

    On Windows, we can launch Edge/Chrome with --new-window.

    Controlled by env var: E2E_OPEN_BROWSER=1

    NOTE: This is legacy/non-Playwright behavior. Prefer Playwright.
    """

    if not _env_flag("E2E_OPEN_BROWSER", default=False):
        return None

    if _is_e2e_pytest_run():
        raise RuntimeError(
            "E2E misconfiguration: legacy external browser launch requested during pytest run. "
            "Unset E2E_OPEN_BROWSER or set E2E_USE_PLAYWRIGHT=1 (recommended)."
        )

    # Prefer explicit browser executable if provided.
    browser_exe = os.environ.get("E2E_BROWSER_EXE")
    if browser_exe:
        try:
            return subprocess.Popen([browser_exe, "--new-window", url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception:
            pass

    # Try common Windows browsers.
    for exe in ("msedge.exe", "chrome.exe"):
        try:
            return subprocess.Popen([exe, "--new-window", url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except Exception:
            continue

    raise RuntimeError(
        "No supported browser executable found for legacy launch. "
        "Set E2E_USE_PLAYWRIGHT=1 (recommended) to run E2E tests."
    )


def _use_playwright_browser() -> bool:
    # For PR-safe (non-live) tests we want headless + fast by default, and we do
    # not require any browser automation. Therefore, default to NOT using
    # Playwright unless explicitly requested.
    return _env_flag("E2E_USE_PLAYWRIGHT", default=False)


def _is_e2e_pytest_run() -> bool:
    """Best-effort detection of a pytest E2E run.

    We treat the presence of these env vars as an indicator that the harness is
    being invoked from the automated test suite.
    """

    return (
        _env_flag("E2E_TEST_MODE", default=False)
        or os.environ.get("PYTEST_CURRENT_TEST") is not None
        or os.environ.get("PYTEST_VERSION") is not None
    )


def _fail_fast_if_misconfigured() -> None:
    """Fail fast for PR-safe regression runs.

    Goals:
    - Avoid opening tabs in an already-open user browser session.
    - Avoid legacy non-Playwright behavior for PR-safe runs.
    - Encourage deterministic, isolated Playwright-managed browser sessions.
    """

    if not _is_e2e_pytest_run():
        return

    if _env_flag("E2E_ALLOW_VISIBLE", default=False):
        # Explicit escape hatch for manual debugging under pytest.
        return

    # PR-safe E2E hook tests do not require a browser. They can run headless and
    # fast by interacting only with the E2E HTTP hook.

    # Guard against any future fallbacks that might reuse external browsers.
    if _env_flag("E2E_OPEN_BROWSER", default=False):
        raise RuntimeError(
            "E2E misconfiguration: visible browser launch is disabled for pytest runs. "
            "Unset E2E_OPEN_BROWSER or set E2E_ALLOW_VISIBLE=1 to override."
        )


def _should_manage_browser() -> bool:
    """True when we must manage a browser instance deterministically.

    We treat E2E_OPEN_BROWSER=1 as a request for a dedicated, isolated window
    that the harness can also reliably close.
    """

    # In automated pytest runs, do not open/manage a browser by default.
    # PR-safe expectation: headless, fast, no browser dependency.
    if _is_e2e_pytest_run():
        if _env_flag("E2E_ALLOW_VISIBLE", default=False):
            return _env_flag("E2E_OPEN_BROWSER", default=False) or _use_playwright_browser()
        return _env_flag("E2E_OPEN_BROWSER", default=False) or _use_playwright_browser()

    # For manual runs, keep the historical behavior.
    return _env_flag("E2E_OPEN_BROWSER", default=True) or _use_playwright_browser()


def _open_playwright_window(url: str):
    """Open URL in a Playwright-managed browser and return handles.

    This is the most reliable way to ensure the browser is isolated and closed after tests.
    Controlled by env var: E2E_USE_PLAYWRIGHT (default: 1)

    Optional env vars:
    - E2E_PLAYWRIGHT_BROWSER: chromium|firefox|webkit (default: chromium)
    - E2E_PLAYWRIGHT_CHANNEL: chrome|msedge|chrome-beta|msedge-beta (chromium-only)
    - E2E_HEADLESS: 1/0 (default: 0 unless E2E_OPEN_BROWSER=0)
    """

    from playwright.sync_api import sync_playwright

    browser_name = (os.environ.get("E2E_PLAYWRIGHT_BROWSER") or "chromium").strip().lower()
    open_browser = _env_flag("E2E_OPEN_BROWSER", default=(False if _is_e2e_pytest_run() else True))
    headless = _env_flag("E2E_HEADLESS", default=not open_browser)

    channel = (os.environ.get("E2E_PLAYWRIGHT_CHANNEL") or "").strip() or None

    pw = sync_playwright().start()
    browser_type = getattr(pw, browser_name, None)
    if browser_type is None:
        pw.stop()
        raise ValueError(f"Unknown Playwright browser: {browser_name}")

    # Use a dedicated, temporary user-data-dir so we never attach to an existing
    # user browser window/profile. This guarantees a separate window and reliable close.
    user_data_dir = tempfile.mkdtemp(prefix="racketlist-e2e-")

    launch_kwargs = {
        "user_data_dir": user_data_dir,
        "headless": headless,
        "args": ["--new-window"],
    }
    if channel is not None and browser_name == "chromium":
        launch_kwargs["channel"] = channel

    _e2e_log(
        f"Playwright launch: browser={browser_name} channel={channel or 'default'} headless={headless} "
        f"open_browser={open_browser} user_data_dir={user_data_dir} url={url}"
    )

    context = browser_type.launch_persistent_context(
        user_data_dir=user_data_dir,
        headless=headless,
        args=["--new-window"],
        **({"channel": channel} if channel is not None and browser_name == "chromium" else {}),
    )
    page = context.new_page()
    page.goto(url, wait_until="domcontentloaded")

    # For persistent context, Playwright returns a BrowserContext (not Browser).
    # We store it in playwright_context and keep playwright_browser as None.
    return pw, None, context, page


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


def _find_free_local_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return int(s.getsockname()[1])


def _is_port_listening(port: int) -> bool:
    try:
        p = int(port)
    except Exception:
        return False
    if p <= 0:
        return False
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.15)
        return s.connect_ex(("127.0.0.1", p)) == 0


def start_flet_web_server(*, port: int = 5176, e2e_http_port: int = 8765, env: dict | None = None, timeout_sec: float = 25.0) -> FletWebServer:
    """Start the Flet app in web mode on a known port.

    Uses `uv run flet run -w --port <port>` (Flet CLI).

    Environment variables:
    - E2E_TEST_MODE=1 (enables E2E toolbar)
    - E2E_STUB_ONECOMPILER=1 (ensures PR-safe tests don't call OneCompiler)

    Returns:
        FletWebServer with underlying process handle and base URL.
    """

    repo = _repo_root()
    if port == 0:
        port = _find_free_local_port()

    cmd = [
        "uv",
        "run",
        "--no-sync",
        "flet",
        "run",
        "-w",
        "--port",
        str(port),
    ]

    # In automated runs we never want Flet/Flutter to auto-open a system browser.
    # The Flet CLI doesn't have a "no browser" flag for web mode; instead we run
    # headless via its "hidden" flag so it serves HTTP without launching UI.
    if _is_e2e_pytest_run() and not _env_flag("E2E_OPEN_BROWSER", default=False):
        cmd.append("--hidden")

    full_env = os.environ.copy()
    if env:
        full_env.update({k: str(v) for k, v in env.items()})

    # Ensure the live source tree is imported (not any cached build copy).
    src_path = str(repo / "src")
    full_env["PYTHONPATH"] = f"{src_path}{os.pathsep}{full_env.get('PYTHONPATH', '')}"
    # Avoid stale bytecode when iterating locally during tests.
    full_env.setdefault("PYTHONDONTWRITEBYTECODE", "1")

    # Default for E2E runs
    full_env.setdefault("E2E_TEST_MODE", "1")

    # Force headless/non-visible behavior for pytest unless explicitly overridden.
    if _is_e2e_pytest_run() and not _env_flag("E2E_ALLOW_VISIBLE", default=False):
        full_env["E2E_OPEN_BROWSER"] = "0"
        full_env["E2E_HEADLESS"] = "1"

    requested_hook_port_raw = full_env.get("E2E_HTTP_PORT")
    if requested_hook_port_raw is None:
        requested_hook_port = int(e2e_http_port)
    else:
        try:
            requested_hook_port = int(str(requested_hook_port_raw).strip())
        except Exception:
            requested_hook_port = int(e2e_http_port)

    if requested_hook_port <= 0 or _is_port_listening(requested_hook_port):
        previous = requested_hook_port
        requested_hook_port = _find_free_local_port()
        _e2e_log(f"Selected free E2E hook port {requested_hook_port} (requested={previous})")

    # Force a concrete, available port to keep startup deterministic.
    full_env["E2E_HTTP_PORT"] = str(requested_hook_port)

    # Reinforce headless behavior: ensure Flet doesn't try to launch a browser.
    if _is_e2e_pytest_run() and not _env_flag("E2E_OPEN_BROWSER", default=False):
        full_env["FLET_FORCE_WEB_SERVER"] = "true"

    # Fail fast on misconfiguration in PR-safe regression tests.
    # Note: PR-safe runs do not require Playwright; they should be runnable with
    # only the Flet web server + E2E hook.
    _fail_fast_if_misconfigured()

    proc = subprocess.Popen(
        cmd,
        cwd=str(repo),
        env=full_env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )

    url = f"http://127.0.0.1:{port}/"
    # The app may fall back to an ephemeral hook port if the requested one is busy.
    actual_hook_port = requested_hook_port
    # e2e_hook_url is the base URL of the E2E HTTP hook server.
    # The hook endpoints are rooted at '/e2e' (e.g. '/e2e/state', '/e2e/apply').
    e2e_hook_url = f"http://127.0.0.1:{actual_hook_port}"

    # Readiness wait: poll the HTTP endpoint until it responds.
    # Helper: read stdout incrementally to discover actual hook port.
    # The app sets os.environ["E2E_HTTP_PORT_ACTUAL"] internally; we surface it
    # to the harness by printing it during startup.
    def _try_parse_actual_hook_port_from_output(chunk: str) -> int | None:
        if not chunk:
            return None
        m = re.search(r"E2E_HTTP_PORT_ACTUAL\s*=\s*(\d+)", chunk)
        if not m:
            return None
        try:
            return int(m.group(1))
        except Exception:
            return None

    def _hook_state_url(base: str) -> str:
        return f"{base}/e2e/state"

    def _try_hook_ready(base: str) -> bool:
        # The hook's /e2e/state is implemented as a GET endpoint in some versions.
        # However, our tests consistently POST to /e2e/state via urllib. Treat both
        # as acceptable by trying POST first then falling back to GET.
        state_url = _hook_state_url(base)
        try:
            req = urllib.request.Request(state_url, data=b"{}", method="POST", headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=1.0) as hook_resp:
                return 200 <= int(getattr(hook_resp, "status", 200)) < 500
        except Exception:
            try:
                with urllib.request.urlopen(state_url, timeout=1.0) as hook_resp:
                    return 200 <= int(getattr(hook_resp, "status", 200)) < 500
            except Exception:
                return False

    start = time.time()
    last_err: str | None = None
    seen_output: str = ""
    while time.time() - start < timeout_sec:
        if proc.poll() is not None:
            out = ""
            try:
                out = (proc.stdout.read() if proc.stdout else "")
            except Exception:
                pass
            raise RuntimeError(f"Flet web server exited early. Output:\n{out}")

        # Do not read stdout here: blocking reads can deadlock startup on Windows
        # when no line is immediately available. We rely on explicit hook probing.

        # Readiness: the canonical signal is the E2E hook becoming reachable.
        # The Flet web UI endpoint can be slower/flaky to respond during startup.
        base = f"http://127.0.0.1:{actual_hook_port}"
        if _try_hook_ready(base):
            e2e_hook_url = base
            if _should_manage_browser():
                pw, browser, context, page = _open_playwright_window(url)
                return FletWebServer(
                    process=proc,
                    url=url,
                    e2e_hook_url=e2e_hook_url,
                    browser_process=None,
                    playwright=pw,
                    playwright_browser=browser,
                    playwright_context=context,
                    playwright_page=page,
                )
            return FletWebServer(process=proc, url=url, e2e_hook_url=e2e_hook_url)

        # If we're still waiting, optionally probe the originally requested port too
        # (in case stdout hasn't surfaced the actual one yet).
        if actual_hook_port != requested_hook_port:
            requested_base = f"http://127.0.0.1:{requested_hook_port}"
            if _try_hook_ready(requested_base):
                actual_hook_port = requested_hook_port
                e2e_hook_url = requested_base
                if _should_manage_browser():
                    pw, browser, context, page = _open_playwright_window(url)
                    return FletWebServer(
                        process=proc,
                        url=url,
                        e2e_hook_url=e2e_hook_url,
                        browser_process=None,
                        playwright=pw,
                        playwright_browser=browser,
                        playwright_context=context,
                        playwright_page=page,
                    )
                return FletWebServer(process=proc, url=url, e2e_hook_url=e2e_hook_url)

        last_err = f"hook not ready at port {actual_hook_port}"
        time.sleep(0.25)

    # Include recent output to aid debugging.
    tail = seen_output[-2000:] if seen_output else ""
    raise TimeoutError(
        f"Timed out waiting for Flet web server at {url}. Last error: {last_err}\n"
        f"Requested hook port: {requested_hook_port}, last known hook port: {actual_hook_port}\n"
        f"Recent server output:\n{tail}"
    )




def stop_flet_web_server(server: FletWebServer, *, timeout_sec: float = 10.0) -> None:
    # Close Playwright-managed browser first (most important for window/tab cleanup)
    if getattr(server, "playwright", None) is not None:
        try:
            if getattr(server, "playwright_page", None) is not None:
                server.playwright_page.close()
        except Exception:
            pass
        try:
            if getattr(server, "playwright_context", None) is not None:
                server.playwright_context.close()
        except Exception:
            pass
        try:
            if getattr(server, "playwright_browser", None) is not None:
                server.playwright_browser.close()
        except Exception:
            pass
        try:
            server.playwright.stop()
        except Exception:
            pass

    if getattr(server, "browser_process", None) is not None:
        bp = server.browser_process
        if bp and bp.poll() is None:
            try:
                bp.terminate()
                bp.wait(timeout=3.0)
            except Exception:
                try:
                    bp.kill()
                except Exception:
                    pass

    proc = server.process
    if proc.poll() is not None:
        return
    proc.terminate()
    try:
        proc.wait(timeout=timeout_sec)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.wait(timeout=timeout_sec)
