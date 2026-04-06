"""Application entrypoint and UI orchestration for RacketList.

This module owns UI composition, state transitions, drag/drop builder behavior,
Run-mode orchestration, and OneCompiler transport calls.

Dependencies:
- `racket_list.rules`: program/line validation and allowed-next hints.
- `racket_list.core`: pure codegen, trace-source generation, output formatting,
  and OneCompiler payload/response normalization.
- `racket_list.visual_engine`: Run-mode animation rendering.
- `racket_list.run_mode` + `racket_list.run_trace_adapter`: trace-to-steps mapping.
- `racket_list.custom_inputs`: palette/builder custom input normalization.

Linked functions and flows:
- Syntax/Check flow: `check_syntax_action_onecompiler` -> `_post_onecompiler_payload`
- Run trace flow: `check_syntax_action_onecompiler_trace` -> traced payload path
- Builder refresh glue: `_refresh_builder_ui` -> `render_expression_lines_ui` + `update_code_view`

Requirement traceability (selected):
- REQ-UI-FUNC-001..009: expression builder interactions and append semantics.
- REQ-CORE-FUNC-001..003: code view generation and syntax/OneCompiler checks.
- REQ-UI-FUNC-027: evaluation/status persistence across mode switching.
- REQ-UI-FUNC-029/030: run-sequence controls and state-aware affordances.
- REQ-E2E-FUNC-001..003 / REQ-E2E-POL-001..002: local-only E2E hook behavior.
"""

import flet as ft
import asyncio
import json
import re
import random
import string
import urllib.request
import urllib.error
import struct
import sys
import importlib

import os
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from racket_list import visual_engine
from racket_list import __version__ as RACKETLIST_VERSION

from racket_list.config import (
    ONECOMPILER_API_URL,
    ONECOMPILER_WEB_PROXY_URL,
    ONECOMPILER_STATIC_ID,
    ONECOMPILER_TIMEOUT_SEC,
)

from racket_list.pills import PILLS

from racket_list.custom_inputs import (
    is_valid_custom_number_text as _is_valid_custom_number_text_pure,
    normalize_custom_number_text as _normalize_custom_number_text_pure,
    parse_custom_number_list_text as _parse_custom_number_list_text_pure,
    sanitize_custom_number_list_palette_input as _sanitize_custom_number_list_palette_input_pure,
    sanitize_custom_number_builder_input as _sanitize_custom_number_builder_input_pure,
    is_valid_custom_string_text as _is_valid_custom_string_text_pure,
    normalize_custom_string_text as _normalize_custom_string_text_pure,
    is_valid_custom_variable_name as _is_valid_custom_variable_name_pure,
    normalize_custom_variable_name as _normalize_custom_variable_name_pure,
    quote_racket_string as _quote_racket_string_pure,
    unquote_racket_string as _unquote_racket_string_pure,
)
from racket_list.examples_loader import (
    ExampleEntry,
    find_example_entry,
    load_examples_catalog,
)

# Color palette for pills
PILL_COLORS = {
    "function": ft.Colors.PURPLE_400,
    "operator": "#d8bee5",
    "condition": "#82cdff",
    "logic": "#7986cb",
    "variable": ft.Colors.ORANGE_200,
    "number": ft.Colors.ORANGE_400,
    "string": ft.Colors.GREEN_200,
    "keyword": ft.Colors.GREY_400,
    "bool_null": ft.Colors.TEAL_ACCENT_400,
}

# Pill definitions: Now a list of dictionaries
# Each pill includes:
#   id (str): unique identifier, e.g., "func-cons"
#   label (str): text displayed on the pill, e.g., "cons"
#   category (str): 'keyword', 'function', 'operator', 'condition', 'variable', 'number', 'string', 'bool_null'
#   expects (Optional[list[Optional[str]]]): list of categories for expected arguments. None means any category.
#   isTerminal (Optional[bool]): True if no more pills are expected after this one.
#   dropdown_options (Optional[list[str]]): For pills that are also dropdowns in the palette.

"""UI is driven by the pill catalog in `racket_list.pills`."""


def main(page: ft.Page):
    # Section map for main():
    # 1) Runtime state, env/bootstrap, and feature flags.
    # 2) E2E hook/control plane for deterministic automation.
    # 3) Builder grammar helpers, pill widgets, palette interactions.
    # 4) Line rendering + drag/drop + insertion/append validation.
    # 5) Syntax/evaluation/OneCompiler + trace/run-mode orchestration.
    # 6) Layout composition, toolbar mode-switching, and lifecycle wiring.

    def _log_ui(message: str):
        try:
            print(f"[UI] {message}")
        except Exception:
            pass

    # === 1) Runtime State and Shared UI References ===
    # Central mutable state used by builder, palette, mode switching, and run controls.

    # State for expression builder
    # Now a list of lists, initialized with one empty line.
    expression_lines = [[]]
    page_mode = {'mode': 'edit'}
    beginner_mode_state = {'enabled': False}
    beginner_mode_switch: ft.Switch | None = None
    in_app_zoom_enabled = not bool(getattr(page, "web", False))
    zoom_levels = [1.0, 1.25, 1.5]
    zoom_state = {'idx': 0}
    root_shell_container: ft.Container | None = None
    root_shell_host_container: ft.Container | None = None

    def _apply_beginner_mode_state(enabled: bool, *, sync_switch: bool = True) -> None:
        """Set beginner mode state and keep the app bar switch in sync."""
        beginner_mode_state["enabled"] = bool(enabled)
        _set_beginner_mode(beginner_mode_state["enabled"])
        if sync_switch and beginner_mode_switch is not None:
            beginner_mode_switch.value = beginner_mode_state["enabled"]

    def _apply_native_shell_fit_for_zoom(scale: float) -> None:
        """Keep scaled native UI within viewport by pre-sizing shell inversely."""
        if root_shell_container is None:
            return

        try:
            viewport_w = float(getattr(page, "width", 0) or 0)
            viewport_h = float(getattr(page, "height", 0) or 0)
            if viewport_w <= 1 or viewport_h <= 1:
                return

            # Reserve a little space for platform chrome and keep sensible minima.
            usable_w = max(420.0, viewport_w - 8.0)
            usable_h = max(320.0, viewport_h - 8.0)
            inv_scale = 1.0 / max(0.01, float(scale))

            root_shell_container.expand = False
            root_shell_container.width = usable_w * inv_scale
            root_shell_container.height = usable_h * inv_scale
        except Exception as ex:
            _log_ui(f"_apply_native_shell_fit_for_zoom failed: {ex}")

    def _resolve_zoom_idx_from_percent(raw: str | None) -> int | None:
        if raw is None:
            return None
        txt = str(raw).strip().lower().replace("%", "")
        if txt in {"100", "1", "1.0", "1.00"}:
            return 0
        if txt in {"125", "1.25"}:
            return 1
        if txt in {"150", "1.5", "1.50"}:
            return 2
        return None

    def _is_projector_likely_connected() -> bool:
        """Best-effort projector/external display detection for startup zoom defaults."""
        try:
            if bool(getattr(page, "web", False)):
                return False
            if os.name == "nt":
                import ctypes
                # SM_CMONITORS (80): number of display monitors.
                monitor_count = int(
                    ctypes.windll.user32.GetSystemMetrics(80) or 1)
                return monitor_count > 1
        except Exception as ex:
            _log_ui(f"_is_projector_likely_connected failed: {ex}")
        return False

    def _resolve_startup_zoom_idx() -> int:
        """Resolve startup zoom with env override and optional projector-aware default."""
        if not in_app_zoom_enabled:
            return 0
        try:
            env_zoom = _resolve_zoom_idx_from_percent(
                os.environ.get("RACKETLIST_STARTUP_ZOOM"))
            if env_zoom is not None:
                return env_zoom
            auto_zoom_enabled = str(os.environ.get("RACKETLIST_AUTO_ZOOM_PROJECTOR", "1")).strip(
            ).lower() not in {"0", "false", "no", "off"}
            if auto_zoom_enabled and _is_projector_likely_connected():
                return 1
        except Exception as ex:
            _log_ui(f"_resolve_startup_zoom_idx failed: {ex}")
        return 0

    def _apply_zoom_to_root(*, update_page: bool) -> None:
        scale = float(zoom_levels[int(zoom_state['idx'])])
        pct = int(round(scale * 100))
        zoom_btn = getattr(page, "zoom_cycle_button", None)
        if in_app_zoom_enabled and zoom_btn is not None:
            zoom_btn.tooltip = f"Zoom: {pct}% (click to cycle 100/125/150)"
            try:
                zoom_btn.update()
            except Exception:
                pass

        if root_shell_container is not None:
            # Web uses browser-native zoom only (outside app control); native keeps in-app zoom.
            if not in_app_zoom_enabled:
                root_shell_container.scale = 1.0
                root_shell_container.expand = True
                root_shell_container.width = None
                root_shell_container.height = None
            else:
                root_shell_container.scale = ft.Scale(
                    scale=scale,
                    alignment=ft.Alignment(0, -1),
                )
                _apply_native_shell_fit_for_zoom(scale)
        if update_page:
            page.update()

    def _cycle_zoom_level(e: ft.ControlEvent | None = None) -> None:
        if not in_app_zoom_enabled:
            return
        zoom_state['idx'] = (int(zoom_state['idx']) + 1) % len(zoom_levels)
        _apply_zoom_to_root(update_page=True)

    def _page_session_token() -> str:
        sid = getattr(page, "session_id", None)
        if sid is not None and str(sid).strip():
            return str(sid)
        session = getattr(page, "session", None)
        if session is not None:
            for attr in ("id", "session_id"):
                val = getattr(session, attr, None)
                if val is not None and str(val).strip():
                    return str(val)
        return "session"

    # This will hold the ft.Column control that contains all the lines
    # It will be created in build_main_content and updated by render_expression_lines_ui
    lines_container_ctrl = ft.Column([], spacing=4)
    # Removed builder_row global variable

    # Palette-only state: store mutable values for palette pills without mutating shared PILLS template.
    # This persists across UI rebuilds and can be used in drag payloads.
    palette_state: dict[str, str] = {}

    # Examples loader state (teacher-authored examples in src/examples/*.xml).
    examples_catalog_state: dict[str, object] = {
        "groups": [],
        "entry_by_key": {},
        "error": "",
    }
    examples_loader_state: dict[str, object] = {
        "open": False,
        "selected_key": "",
    }

    # Palette UX: append on single click with a tiny misclick guard to avoid
    # accidental instant second-click duplicates.
    _palette_click_state = {
        "last_ts_ms": 0,
        "last_pill_id": "",
    }
    _PALETTE_MISSCLICK_GUARD_MS = 200  # Higher the slower

    def _ensure_examples_catalog_loaded(*, force_reload: bool = False) -> None:
        groups = examples_catalog_state.get("groups") or []
        if groups and (not force_reload):
            return

        try:
            loaded_groups = load_examples_catalog()
            entry_by_key: dict[str, ExampleEntry] = {}
            for group in loaded_groups:
                for entry in group.examples:
                    entry_by_key[entry.key] = entry

            examples_catalog_state["groups"] = loaded_groups
            examples_catalog_state["entry_by_key"] = entry_by_key
            examples_catalog_state["error"] = ""

            selected_key = str(examples_loader_state.get("selected_key") or "")
            if selected_key not in entry_by_key:
                examples_loader_state["selected_key"] = next(
                    iter(entry_by_key.keys()), "")
        except Exception as ex:
            examples_catalog_state["groups"] = []
            examples_catalog_state["entry_by_key"] = {}
            examples_catalog_state["error"] = str(ex)
            examples_loader_state["selected_key"] = ""

    def _selected_example_entry() -> ExampleEntry | None:
        selected_key = str(examples_loader_state.get("selected_key") or "")
        entry_by_key = examples_catalog_state.get("entry_by_key") or {}
        if not isinstance(entry_by_key, dict):
            return None
        return entry_by_key.get(selected_key)

    def _open_examples_loader(e: ft.ControlEvent | None = None) -> None:
        _ensure_examples_catalog_loaded(force_reload=False)
        examples_loader_state["open"] = True
        try:
            set_mode(page_mode.get("mode") or "edit")
        except NameError:
            page.update()

    def _close_examples_loader(e: ft.ControlEvent | None = None) -> None:
        examples_loader_state["open"] = False
        try:
            set_mode(page_mode.get("mode") or "edit")
        except NameError:
            page.update()

    def _select_example_key(example_key: str) -> None:
        examples_loader_state["selected_key"] = str(example_key or "")
        try:
            set_mode(page_mode.get("mode") or "edit")
        except NameError:
            page.update()

    def _materialize_example_expression_lines(expression_lines_src: list[list[dict]]) -> list[list[dict]]:
        materialized: list[list[dict]] = []
        for line in expression_lines_src:
            new_line: list[dict] = []
            for pill in line:
                inst = {
                    "id": str(pill.get("id") or ""),
                    "label": str(pill.get("label") or ""),
                    "category": str(pill.get("category") or ""),
                    "instance_id": f"{pill.get('id')}-{_page_session_token()}-{sum(len(l) for l in expression_lines)}-{len(materialized)}-{len(new_line)}",
                }
                new_line.append(inst)
            materialized.append(new_line)
        return materialized

    def _import_example_entry(entry: ExampleEntry, *, refresh_layout: bool = True) -> None:
        nonlocal expression_lines

        if entry is None:
            raise ValueError("No example selected")

        materialized = _materialize_example_expression_lines(
            entry.expression_lines)

        # Import policy: examples always import under normal mode semantics.
        _apply_beginner_mode_state(False, sync_switch=True)

        validation = _validate_program(materialized)
        if not validation.ok:
            raise ValueError(validation.message)

        expression_lines = materialized if materialized else [[]]
        examples_loader_state["open"] = False

        if refresh_layout:
            set_mode("edit")
        # Ensure Builder + Code View redraw immediately after import.
        _refresh_builder_ui()
        _set_eval_display(
            f"Example imported: {entry.group_name} / {entry.name}", level="success")

    def _import_selected_example(e: ft.ControlEvent | None = None) -> None:
        entry = _selected_example_entry()
        if entry is None:
            _set_eval_display("Select an example first.", level="warning")
            return
        try:
            _import_example_entry(entry, refresh_layout=True)
        except Exception as ex:
            _set_eval_display(f"Example import failed: {ex}", level="error")

    def _import_example_by_ref(*, key: str | None = None, group_name: str | None = None, example_name: str | None = None, refresh_layout: bool = False) -> ExampleEntry:
        _ensure_examples_catalog_loaded(force_reload=False)
        groups = examples_catalog_state.get("groups") or []
        entry = find_example_entry(
            groups,
            key=(str(key) if key else None),
            group_name=(str(group_name) if group_name else None),
            example_name=(str(example_name) if example_name else None),
        )
        if entry is None:
            raise ValueError("Example not found")
        _import_example_entry(entry, refresh_layout=refresh_layout)
        return entry

    # Drag/click guard for Flet >=0.84 where click can fire at drag start/end.
    # Without this, drag attempts may be interpreted as clicks (append/remove).
    _drag_click_guard = {
        "last_source": "",
        "last_token": "",
        "last_ts_ms": 0,
    }
    _DRAG_CLICK_GUARD_MS = 420

    def _mark_drag_start(source: str, token: str) -> None:
        try:
            import time as _time
            _drag_click_guard["last_source"] = str(source or "")
            _drag_click_guard["last_token"] = str(token or "")
            _drag_click_guard["last_ts_ms"] = int(_time.time() * 1000)
        except Exception as ex:
            _log_ui(f"_mark_drag_start failed: {ex}")

    def _was_recent_drag_click(source: str, token: str, *, now_ms: int | None = None) -> bool:
        try:
            src = str(source or "")
            tok = str(token or "")
            prev_src = str(_drag_click_guard.get("last_source") or "")
            prev_tok = str(_drag_click_guard.get("last_token") or "")
            prev_ts = int(_drag_click_guard.get("last_ts_ms") or 0)
            if not prev_ts:
                return False
            if src != prev_src or tok != prev_tok:
                return False
            if now_ms is None or now_ms <= 0:
                import time as _time
                now_ms = int(_time.time() * 1000)
            return (int(now_ms) - prev_ts) <= _DRAG_CLICK_GUARD_MS
        except Exception as ex:
            _log_ui(f"_was_recent_drag_click failed: {ex}")
            return False

    # === 2) Runtime Configuration and Branding Bootstrap ===
    # Load local env overrides, then apply optional desktop branding assets.

    # --- Minimal .env loader (universal config) ---
    def _load_env_from_file_if_present():
        """Load KEY=VALUE pairs from a .env file at repo root (one level above src).
        Lines starting with # are comments. Values can be quoted. Missing file is OK.
        """
        try:
            from pathlib import Path as _Path
            import os as _os
            env_path = _Path(__file__).resolve().parents[1] / ".env"
            if not env_path.exists():
                return
            for raw in env_path.read_text(encoding="utf-8").splitlines():
                line = raw.strip()
                if not line or line.startswith('#'):
                    continue
                if '=' not in line:
                    continue
                key, val = line.split('=', 1)
                key = key.strip()
                val = val.strip().strip('"').strip("'")
                if key and key not in _os.environ:
                    _os.environ[key] = val
        except Exception as ex:
            _log_ui(f".env load failed: {ex}")

    _load_env_from_file_if_present()

    def _asset_path(filename: str) -> Path:
        return Path(__file__).resolve().parent / "assets" / filename

    _IMAGE_FIT_CONTAIN = getattr(
        getattr(ft, "ImageFit", None), "CONTAIN", "contain")
    _IMAGE_FIT_COVER = getattr(getattr(ft, "ImageFit", None), "COVER", "cover")

    _PROJECT_RELEASE_VERSION = str(RACKETLIST_VERSION)

    def _ensure_windows_ico_from_png(icon_png: Path, icon_ico: Path) -> None:
        """Create a Windows .ico file embedding PNG bytes if missing/stale."""
        try:
            if not icon_png.exists():
                return
            if icon_ico.exists() and icon_ico.stat().st_mtime >= icon_png.stat().st_mtime:
                return

            png_bytes = icon_png.read_bytes()
            # ICO header + one directory entry that stores PNG data directly.
            header = struct.pack("<HHH", 0, 1, 1)
            entry = struct.pack(
                "<BBBBHHII",
                0,
                0,
                0,
                0,
                1,
                32,
                len(png_bytes),
                6 + 16,
            )
            icon_ico.write_bytes(header + entry + png_bytes)
        except Exception as ex:
            _log_ui(f"_ensure_windows_ico_from_png failed: {ex}")

    def _apply_runtime_branding() -> None:
        """Apply icon branding for local desktop runs."""
        try:
            icon_png = _asset_path("icon.png")
            if os.name == "nt" and icon_png.exists() and hasattr(page, "window") and page.window is not None:
                icon_ico = _asset_path("icon_windows.ico")
                _ensure_windows_ico_from_png(icon_png, icon_ico)
                if icon_ico.exists():
                    page.window.icon = str(icon_ico)
        except Exception as ex:
            _log_ui(f"_apply_runtime_branding failed: {ex}")

    def _show_runtime_startup_splash() -> None:
        """Show splash image during `uv run flet run` startup for a consistent dev experience."""
        # Disabled by default to avoid a late post-load overlay flash.
        # Opt in explicitly with RUNTIME_STARTUP_SPLASH=1.
        if not _env_flag("RUNTIME_STARTUP_SPLASH", default=False):
            return
        if bool(getattr(page, "web", False)):
            return

        splash_file = _asset_path("splash_android.png")
        if not splash_file.exists():
            return

        splash_overlay = ft.Container(
            content=ft.Container(
                content=ft.Image(src="assets/splash_android.png",
                                 fit=_IMAGE_FIT_CONTAIN),
                width=420,
                height=420,
                padding=20,
                border_radius=20,
                bgcolor=ft.Colors.with_opacity(0.15, ft.Colors.WHITE),
            ),
            expand=True,
            alignment=ft.Alignment(0, 0),
            bgcolor=ft.Colors.with_opacity(0.9, "#0b1220"),
        )

        try:
            page.overlay.append(splash_overlay)
            page.update()
        except Exception as ex:
            _log_ui(f"_show_runtime_startup_splash: append failed: {ex}")
            return

        async def _dismiss_splash_later():
            await asyncio.sleep(1.2)
            try:
                if splash_overlay in page.overlay:
                    page.overlay.remove(splash_overlay)
                    page.update()
            except Exception as ex:
                _log_ui(f"_show_runtime_startup_splash: dismiss failed: {ex}")

        try:
            page.run_task(_dismiss_splash_later)
        except Exception as ex:
            _log_ui(f"_show_runtime_startup_splash: run_task failed: {ex}")

    def _env_str_runtime(name: str, default: str) -> str:
        raw = os.environ.get(name)
        if raw is None:
            return str(default or "")
        val = str(raw).strip().strip('"').strip("'")
        return val if val != "" else str(default or "")

    def _env_int_runtime(name: str, default: int) -> int:
        raw = os.environ.get(name)
        if raw is None:
            return int(default)
        try:
            return int(str(raw).strip().strip('"').strip("'"))
        except Exception:
            return int(default)

    def _onecompiler_api_url() -> str:
        """Resolve OneCompiler API URL with runtime env override.

        Traceability: REQ-CORE-FUNC-001 and REQ-CORE-POL-002.
        """

        return _env_str_runtime("ONECOMPILER_API_URL", ONECOMPILER_API_URL)

    def _onecompiler_web_proxy_url() -> str:
        """Resolve optional web proxy URL for browser-safe OneCompiler calls.

        Traceability: REQ-CORE-FUNC-002 and REQ-CORE-POL-002.
        """

        return _env_str_runtime("ONECOMPILER_WEB_PROXY_URL", ONECOMPILER_WEB_PROXY_URL)

    def _onecompiler_static_id() -> str:
        """Resolve static request identifier for deterministic non-trace checks.

        Traceability: REQ-CORE-FUNC-001.
        """

        return _env_str_runtime("ONECOMPILER_STATIC_ID", ONECOMPILER_STATIC_ID)

    def _onecompiler_timeout_sec() -> int:
        """Resolve request timeout with a minimum bound of one second.

        Traceability: REQ-CORE-FUNC-002 and REQ-CORE-POL-002.
        """

        return max(1, _env_int_runtime("ONECOMPILER_TIMEOUT_SEC", ONECOMPILER_TIMEOUT_SEC))

    def _env_flag(name: str, default: bool = False) -> bool:
        val = os.environ.get(name)
        if val is None:
            return default
        return str(val).strip().lower() in {"1", "true", "yes", "y", "on"}

    # === 3) Feature Flags and Runtime Capability Detection ===
    # Keep runtime behavior deterministic across desktop/web/test contexts.

    E2E_TEST_MODE = _env_flag("E2E_TEST_MODE", default=False)
    E2E_STUB_ONECOMPILER = _env_flag("E2E_STUB_ONECOMPILER", default=False)

    def _is_pyodide_runtime() -> bool:
        """True only when Python is running in a Pyodide/wasm runtime."""
        try:
            if getattr(sys, "platform", "") == "emscripten":
                return True
        except Exception:
            pass

        try:
            return importlib.util.find_spec("pyodide.http") is not None
        except Exception:
            return False

    # === 4) E2E Control Plane (Test-Only) ===
    # Flutter canvas UI is not DOM-addressable; this hook provides deterministic
    # control/observability for automated scenarios.

    # E2E state and HTTP hook: Flutter canvas UI is not DOM-addressable.
    # This hook gives deterministic control/observability for automation.
    e2e_state = {
        "status": "",
    }

    def _e2e_sync_code_view_from_builder() -> None:
        try:
            update_code_view()
        except Exception as ex:
            _log_ui(f"_e2e_sync_code_view_from_builder failed: {ex}")

    def _e2e_set_status_text(text: str) -> None:
        e2e_state["status"] = str(text or "")
        if E2E_TEST_MODE:
            return
        try:
            _set_eval_display(e2e_state["status"], level="info")
        except Exception as ex:
            _log_ui(f"_e2e_set_status_text fallback: {ex}")
            if hasattr(page, 'eval_result_text') and page.eval_result_text is not None:
                page.eval_result_text.value = e2e_state["status"]
                page.eval_result_text.visible = bool(e2e_state["status"])
                if hasattr(page, 'eval_result_scroll_ctrl') and page.eval_result_scroll_ctrl:
                    page.eval_result_scroll_ctrl.visible = bool(
                        e2e_state["status"])
                    try:
                        page.eval_result_scroll_ctrl.update()
                    except Exception as inner_ex:
                        _log_ui(
                            f"_e2e_set_status_text: eval_result_scroll_ctrl.update failed: {inner_ex}")
                try:
                    page.eval_result_text.update()
                except Exception as inner_ex:
                    _log_ui(
                        f"_e2e_set_status_text: eval_result_text.update failed: {inner_ex}")

    def _clone_expression_lines() -> list[list[dict]]:
        return [[dict(p) for p in line] for line in expression_lines]

    def _restore_expression_lines(snapshot: list[list[dict]]) -> None:
        nonlocal expression_lines
        expression_lines = [[dict(p) for p in line] for line in snapshot]

    def _e2e_refresh_after_mutation(status_text: str | None = None) -> None:
        if E2E_TEST_MODE:
            try:
                _e2e_sync_code_view_from_builder()
            except Exception as ex:
                _log_ui(
                    f"_e2e_refresh_after_mutation (E2E fast path) failed: {ex}")
            if status_text:
                _e2e_set_status_text(status_text)
            return

        try:
            _refresh_builder_ui()
        except Exception as ex:
            _log_ui(
                f"_e2e_refresh_after_mutation: _refresh_builder_ui failed: {ex}")
            try:
                render_expression_lines_ui()
            except Exception as inner_ex:
                _log_ui(
                    f"_e2e_refresh_after_mutation: render_expression_lines_ui failed: {inner_ex}")
            _e2e_sync_code_view_from_builder()
            try:
                page.update()
            except Exception as update_ex:
                _log_ui(
                    f"_e2e_refresh_after_mutation: page.update failed: {update_ex}")
        if status_text:
            _e2e_set_status_text(status_text)

    def _e2e_read_state_payload() -> dict:
        # Prefer derived code from the builder so E2E state
        # does not depend on UI controls existing in current mode.
        def _fallback_code_from_lines(lines: list[list[dict]]) -> str:
            code_lines: list[str] = []
            for line in lines:
                labels = [str(p.get("label") or "").strip()
                          for p in line if str(p.get("label") or "").strip()]
                if not labels:
                    continue
                if len(labels) == 1:
                    code_lines.append(labels[0])
                else:
                    code_lines.append(f"({' '.join(labels)})")
            return "\n".join(code_lines)

        try:
            from racket_list.core import generate_racket_code as _generate_racket_code_now

            code_view_text_val = str(
                _generate_racket_code_now(expression_lines) or "")
            if not code_view_text_val.strip():
                code_view_text_val = _fallback_code_from_lines(
                    expression_lines)
        except Exception as ex:
            _log_ui(
                f"_e2e_read_state_payload fallback to code_view_text: {ex}")
            code_view_text_val = _fallback_code_from_lines(expression_lines)
            if not code_view_text_val.strip() and hasattr(page, 'code_view_text') and page.code_view_text is not None:
                code_view_text_val = str(page.code_view_text.value or "")
        return {
            "ok": True,
            "code_view": code_view_text_val,
            "status": str(e2e_state.get("status") or ""),
            "stub_onecompiler": bool(E2E_STUB_ONECOMPILER),
            "lines": [
                [
                    {
                        "id": str(p.get("id") or ""),
                        "label": str(p.get("label") or ""),
                        "category": str(p.get("category") or ""),
                    }
                    for p in line
                ]
                for line in expression_lines
            ],
        }

    def _e2e_clear_builder() -> None:
        nonlocal expression_lines
        expression_lines = [[]]
        try:
            highlighted_error_line_ref.current = None
        except Exception as ex:
            _log_ui(
                f"_e2e_clear_builder: reset highlighted_error_line_ref failed: {ex}")
        try:
            last_interacted_line_ref.current = None
        except Exception as ex:
            _log_ui(
                f"_e2e_clear_builder: reset last_interacted_line_ref failed: {ex}")
        _e2e_refresh_after_mutation()

    def _e2e_append_line() -> None:
        try:
            add_expression_line(None)
        except Exception as ex:
            _log_ui(
                f"_e2e_append_line: add_expression_line failed, fallback append: {ex}")
            # Fallback if handler not yet available
            expression_lines.append([])
        _e2e_refresh_after_mutation()

    def _e2e_append_pill(*, line_idx: int, pill_id: str, label: str | None = None) -> None:
        if not (0 <= int(line_idx) < len(expression_lines)):
            raise ValueError("line_idx out of bounds")

        pill_id = str(pill_id or "").strip()
        if not pill_id:
            raise ValueError("pill_id is required")

        # Legacy fold aliases: map old pill ids to the unified fold dropdown.
        if pill_id in {"func-foldr", "func-foldl"}:
            if label is None:
                label = "foldr" if pill_id == "func-foldr" else "foldl"
            pill_id = "func-fold"

        template = None
        for p in PILLS:
            if str(p.get("id")) == pill_id:
                template = p
                break
        if template is None:
            raise ValueError(f"Unknown pill_id: {pill_id}")

        new_pill = dict(template)
        # Ensure each builder pill has an instance_id.
        new_pill["instance_id"] = f"{new_pill.get('id')}-{_page_session_token()}-{sum(len(l) for l in expression_lines)}"

        if label is not None:
            new_pill["label"] = str(label)

        # Custom-string: accept inner text in 'label' and store quoted.
        if new_pill.get("id") == "str-custom" and new_pill.get("category") == "string":
            raw_inner = _normalize_custom_string_text(
                str(new_pill.get("label") or ""))
            if not _is_valid_custom_string_text(raw_inner):
                raise ValueError("Invalid custom string (max 5 chars)")
            new_pill["label"] = _quote_racket_string(raw_inner)

        # Custom-variable: accept raw name.
        if new_pill.get("id") == "var-custom" and new_pill.get("category") == "variable":
            raw_name = _normalize_custom_variable_name(
                str(new_pill.get("label") or ""))
            if not _is_valid_custom_variable_name(raw_name):
                raise ValueError("Invalid custom variable name")
            new_pill["label"] = raw_name

        # Custom-number: accept raw number.
        if new_pill.get("id") == "num-custom" and new_pill.get("category") == "number":
            raw_num = _normalize_custom_number_text(
                str(new_pill.get("label") or ""))
            # Bulk-number entry: strict single-space-separated values.
            if " " in raw_num:
                tokens = _parse_custom_number_list_text(raw_num, max_items=7)
                if not tokens:
                    raise ValueError(
                        "Invalid number list. Use numbers separated by exactly one space (max 7).")

                existing_line = list(expression_lines[int(line_idx)])
                list_labels = [p.get("label") for p in existing_line]
                if "list" in list_labels:
                    list_idx = max(i for i, lbl in enumerate(
                        list_labels) if lbl == "list")
                    # A list allows up to 7 element pills after the 'list' pill.
                    current_elements = max(
                        0, len(existing_line) - (list_idx + 1))
                    remaining_capacity = max(
                        0, 8 - (len(existing_line) - list_idx))
                    tokens = tokens[:remaining_capacity]

                if not tokens:
                    raise ValueError("This list is full (max 7 elements).")

                # Spawn pills as multiple num-custom pills.
                candidate_line = existing_line
                bulk_triplet_insert = bool(
                    len(tokens) >= 3
                    and any(str(p.get("label") or "") == "range" for p in existing_line)
                )
                if bulk_triplet_insert:
                    start_v = _parse_non_negative_int_number_label(tokens[0])
                    end_v = _parse_non_negative_int_number_label(tokens[1])
                    step_v = _parse_non_negative_int_number_label(tokens[2])
                    if (start_v is not None) and (end_v is not None) and (step_v is not None) and step_v > 0:
                        if len(list(range(start_v, end_v, step_v))) > 7:
                            tokens = list(tokens)
                            tokens[1] = str(start_v + (7 * step_v))
                for token in tokens:
                    spawned = dict(new_pill)
                    spawned["label"] = token
                    spawned["instance_id"] = f"{spawned.get('id')}-{_page_session_token()}-{sum(len(l) for l in expression_lines)}"
                    candidate_line = candidate_line + [spawned]

                candidate_line = _autocorrect_beginner_mode_range_end(
                    candidate_line,
                    bulk_triplet_insert=bulk_triplet_insert,
                )
                candidate_program = list(expression_lines)
                candidate_program[int(line_idx)] = candidate_line
                validation = _validate_program(candidate_program)
                if not validation.ok:
                    raise ValueError(validation.message)

                expression_lines[int(line_idx)] = candidate_line
                _e2e_refresh_after_mutation()
                return

            if not _is_valid_custom_number_text(raw_num):
                raise ValueError("Invalid custom number")
            new_pill["label"] = raw_num

        candidate_line = list(expression_lines[int(line_idx)]) + [new_pill]
        candidate_line = _autocorrect_beginner_mode_range_end(
            candidate_line, bulk_triplet_insert=False)
        candidate_program = list(expression_lines)
        candidate_program[int(line_idx)] = candidate_line
        validation = _validate_program(candidate_program)
        if not validation.ok:
            try:
                if E2E_TEST_MODE and str(os.environ.get("RACKET_LIST_DEBUG", "") or "").strip() in {"1", "true", "True"}:
                    from racket_list.rules import allowed_next_categories as _allowed_next
                    built = list(expression_lines[int(line_idx)])
                    print(
                        "[e2e][append_pill][reject]",
                        {
                            "pill_id": pill_id,
                            "label": new_pill.get("label"),
                            "line_idx": int(line_idx),
                            "built_labels": [p.get("label") for p in built],
                            "built_cats": [p.get("category") for p in built],
                            "candidate_label": new_pill.get("label"),
                            "candidate_cat": new_pill.get("category"),
                            "allowed_next": sorted(_allowed_next(built)),
                            "validation": validation.message,
                        },
                    )
            except Exception as ex:
                _log_ui(f"_e2e_append_pill: debug log failed: {ex}")
            raise ValueError(validation.message)

        expression_lines[int(line_idx)] = candidate_line
        _e2e_refresh_after_mutation()

    def _start_e2e_http_hook_if_enabled():
        """Start local E2E HTTP endpoints when test mode is enabled.

        Traceability: REQ-E2E-FUNC-001..003 and REQ-E2E-POL-001..002.
        """

        if not E2E_TEST_MODE:
            return
        port = int(os.environ.get("E2E_HTTP_PORT", "0") or "0")

        class _Handler(BaseHTTPRequestHandler):
            def _send(self, code: int, body: dict):
                payload = json.dumps(body).encode("utf-8")
                self.send_response(code)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)

            def do_GET(self):
                # REQ-E2E-FUNC-001: deterministic state snapshot endpoint.
                if self.path.rstrip("/") == "/e2e/state":
                    self._send(200, _e2e_read_state_payload())
                else:
                    self._send(404, {"ok": False, "error": "Not found"})

            def do_POST(self):
                # REQ-E2E-FUNC-002/003: deterministic action endpoint guarded by test mode.
                if self.path.rstrip("/") != "/e2e/apply":
                    self._send(404, {"ok": False, "error": "Not found"})
                    return
                try:
                    length = int(self.headers.get(
                        "Content-Length", "0") or "0")
                    raw = self.rfile.read(length) if length > 0 else b"{}"
                    data = json.loads(raw.decode("utf-8"))
                except (ValueError, json.JSONDecodeError) as ex:
                    _log_ui(f"_e2e_http: invalid JSON payload: {ex}")
                    self._send(400, {"ok": False, "error": "Invalid JSON"})
                    return

                action = str(data.get("action") or "")

                def _send_ok(body: dict | None = None):
                    payload = {"ok": True}
                    if body:
                        payload.update(body)
                    self._send(200, payload)

                def _send_error(ex: Exception, *, code: int = 400):
                    self._send(code, {"ok": False, "error": str(ex)})

                def _run_mutation(mutator, *, status_text: str):
                    snapshot = _clone_expression_lines()
                    try:
                        mutator()
                        validation = _validate_program(list(expression_lines))
                        if not validation.ok:
                            raise ValueError(validation.message)
                    except Exception:
                        _restore_expression_lines(snapshot)
                        raise
                    _e2e_refresh_after_mutation(status_text)

                def _handle_set_code():
                    if hasattr(page, 'code_view_text') and page.code_view_text is not None:
                        page.code_view_text.value = str(data.get("code") or "")
                        try:
                            page.code_view_text.update()
                        except Exception as ex:
                            _log_ui(
                                f"_handle_set_code: code_view_text.update failed: {ex}")
                    _e2e_set_status_text("E2E: applied code_view text")
                    return 200, {"ok": True, "legacy": True}

                def _handle_clear():
                    _e2e_clear_builder()
                    _e2e_set_status_text("E2E: cleared builder")
                    return 200, {"ok": True}

                def _handle_append_line():
                    _e2e_append_line()
                    _e2e_set_status_text("E2E: appended line")
                    return 200, {"ok": True}

                def _handle_append_pill():
                    _e2e_append_pill(
                        line_idx=int(data.get("line_idx", 0)),
                        pill_id=str(data.get("pill_id") or ""),
                        label=(data.get("label") if "label" in data else None),
                    )
                    _e2e_set_status_text("E2E: appended pill")
                    return 200, {"ok": True}

                def _handle_double_click_palette():
                    pill_id = str(data.get("pill_id") or "")
                    ok = bool(_try_append_palette_pill_to_last_line(pill_id))
                    _e2e_set_status_text(
                        "E2E: palette double-click appended" if ok else "E2E: palette double-click rejected"
                    )
                    return 200, {"ok": True, "appended": ok}

                def _handle_set_last_interacted_line():
                    line_idx = data.get("line_idx", None)
                    last_interacted_line_ref.current = None if line_idx is None else int(
                        line_idx)
                    _e2e_set_status_text("E2E: set last interacted line")
                    return 200, {"ok": True, "line_idx": last_interacted_line_ref.current}

                def _handle_click_line():
                    line_idx = int(data.get("line_idx", 0))
                    if not (0 <= line_idx < len(expression_lines)):
                        raise IndexError("line_idx out of bounds")
                    _mark_last_interacted_line(line_idx)
                    highlighted_error_line_ref.current = None
                    _e2e_refresh_after_mutation("E2E: clicked line")
                    return 200, {"ok": True, "line_idx": line_idx}

                def _handle_set_beginner_mode():
                    enabled = bool(data.get("enabled"))
                    _apply_beginner_mode_state(enabled, sync_switch=True)
                    _e2e_set_status_text(
                        f"E2E: beginner_mode={'on' if enabled else 'off'}")
                    return 200, {"ok": True, "enabled": enabled}

                def _handle_set_palette_state():
                    pill_id = str(data.get("pill_id") or "").strip()
                    label = str(data.get("label") or "")
                    if pill_id not in {"num-custom", "str-custom", "var-custom"}:
                        raise ValueError(
                            "Unsupported pill_id for palette_state")
                    if pill_id == "num-custom":
                        palette_state["num-custom"] = _normalize_custom_number_text(
                            label)
                    elif pill_id == "str-custom":
                        palette_state["str-custom"] = _normalize_custom_string_text(
                            label)
                    else:
                        palette_state["var-custom"] = _normalize_custom_variable_name(
                            label)
                    _e2e_set_status_text("E2E: set palette_state")
                    return 200, {"ok": True}

                def _require_line_and_pill_indexes():
                    line_idx = int(data.get("line_idx", 0))
                    pill_idx = int(data.get("pill_idx", 0))
                    if not (0 <= line_idx < len(expression_lines)):
                        raise IndexError("line_idx out of bounds")
                    if not (0 <= pill_idx < len(expression_lines[line_idx])):
                        raise IndexError("pill_idx out of bounds")
                    return line_idx, pill_idx

                def _handle_edit_pill():
                    line_idx, pill_idx = _require_line_and_pill_indexes()
                    new_label = (data.get("label")
                                 if "label" in data else None)
                    if new_label is None:
                        raise ValueError("label is required")

                    def _mutate():
                        expression_lines[line_idx][pill_idx]["label"] = new_label

                    _run_mutation(_mutate, status_text="E2E: edited pill")
                    return 200, {"ok": True}

                def _handle_set_pill_label_unvalidated():
                    line_idx, pill_idx = _require_line_and_pill_indexes()
                    new_label = (data.get("label")
                                 if "label" in data else None)
                    if new_label is None:
                        raise ValueError("label is required")
                    expression_lines[line_idx][pill_idx]["label"] = new_label
                    _e2e_refresh_after_mutation(
                        "E2E: set pill label (unvalidated)")
                    return 200, {"ok": True}

                def _handle_commit_custom_number_blur():
                    line_idx, pill_idx = _require_line_and_pill_indexes()
                    pill = expression_lines[line_idx][pill_idx]
                    if not (pill.get("id") == "num-custom" and pill.get("category") == "number"):
                        raise ValueError("Target pill is not a num-custom")
                    raw = _normalize_custom_number_text(
                        str(pill.get("label") or ""))
                    if raw.strip() in {"", "num"}:
                        pill["label"] = ""
                        _e2e_refresh_after_mutation(
                            "E2E: committed num-custom blur (empty)")
                        return 200, {"ok": True, "expanded": False}
                    if " " in raw:
                        raise ValueError(
                            "Bulk input is not allowed when editing a number pill in the builder")
                    if not _is_valid_custom_number_text(raw):
                        raise ValueError("Invalid custom number")
                    pill["label"] = raw
                    _e2e_refresh_after_mutation(
                        "E2E: committed num-custom blur (single)")
                    return 200, {"ok": True, "expanded": False}

                def _handle_move_pill():
                    from_line = int(data.get("from_line", 0))
                    from_index = int(data.get("from_index", 0))
                    to_line = int(data.get("to_line", 0))
                    to_index = int(data.get("to_index", 0))
                    if not (0 <= from_line < len(expression_lines)):
                        raise IndexError("from_line out of bounds")
                    if not (0 <= to_line < len(expression_lines)):
                        raise IndexError("to_line out of bounds")
                    if not (0 <= from_index < len(expression_lines[from_line])):
                        raise IndexError("from_index out of bounds")
                    if not (0 <= to_index <= len(expression_lines[to_line])):
                        raise IndexError("to_index out of bounds")

                    def _mutate():
                        pill = expression_lines[from_line].pop(from_index)
                        expression_lines[to_line].insert(to_index, pill)

                    _run_mutation(_mutate, status_text="E2E: moved pill")
                    return 200, {"ok": True}

                def _handle_check_syntax():
                    if E2E_STUB_ONECOMPILER:
                        _e2e_set_status_text("E2E: stubbed OneCompiler OK")
                        return 200, {"ok": True, "stubbed": True}
                    asyncio.run(handle_check_syntax(None))
                    return 200, {"ok": True, "stubbed": False}

                def _handle_import_example():
                    key = str(data.get("key") or "").strip() or None
                    group_name = str(data.get("group_name")
                                     or "").strip() or None
                    example_name = str(
                        data.get("example_name") or "").strip() or None
                    entry = _import_example_by_ref(
                        key=key,
                        group_name=group_name,
                        example_name=example_name,
                        refresh_layout=False,
                    )
                    _e2e_refresh_after_mutation("E2E: imported example")
                    return 200, {
                        "ok": True,
                        "key": entry.key,
                        "group_name": entry.group_name,
                        "example_name": entry.name,
                        "line_count": len(entry.expression_lines),
                    }

                handlers = {
                    "set_code": _handle_set_code,
                    "clear": _handle_clear,
                    "append_line": _handle_append_line,
                    "append_pill": _handle_append_pill,
                    "double_click_palette": _handle_double_click_palette,
                    "set_last_interacted_line": _handle_set_last_interacted_line,
                    "click_line": _handle_click_line,
                    "set_beginner_mode": _handle_set_beginner_mode,
                    # Backward-compatible action alias.
                    "set_teaching_mode": _handle_set_beginner_mode,
                    "set_palette_state": _handle_set_palette_state,
                    "edit_pill": _handle_edit_pill,
                    "set_pill_label_unvalidated": _handle_set_pill_label_unvalidated,
                    "commit_custom_number_blur": _handle_commit_custom_number_blur,
                    "move_pill": _handle_move_pill,
                    "check_syntax": _handle_check_syntax,
                    "import_example": _handle_import_example,
                }

                handler = handlers.get(action)
                if handler is None:
                    self._send(400, {"ok": False, "error": "Unknown action"})
                    return
                try:
                    code, payload = handler()
                    self._send(code, payload)
                except Exception as ex:
                    _send_error(ex, code=(500 if action ==
                                "check_syntax" else 400))

            def log_message(self, format, *args):
                # Silence server logging during tests.
                return

        # Prefer binding to the requested port for deterministic tests.
        # If the port is in use, fall back to an ephemeral port.
        try:
            httpd = ThreadingHTTPServer(("127.0.0.1", port), _Handler)
        except OSError:
            httpd = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
        actual_port = httpd.server_address[1]
        os.environ["E2E_HTTP_PORT_ACTUAL"] = str(actual_port)
        # Print so test harness can discover the actual port even when running
        # in a separate process.
        try:
            print(f"E2E_HTTP_PORT_ACTUAL={actual_port}", flush=True)
        except Exception as ex:
            _log_ui(f"_e2e_http: print actual port failed: {ex}")

        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()

    _start_e2e_http_hook_if_enabled()

    # === 5) Custom Input Adapter Wrappers ===
    # Keep UI code simple by routing validation/normalization to pure helpers.

    def _is_valid_custom_number_text(s: str) -> bool:
        return _is_valid_custom_number_text_pure(s)

    def _normalize_custom_number_text(s: str) -> str:
        return _normalize_custom_number_text_pure(s)

    def _parse_custom_number_list_text(s: str, *, max_items: int = 7) -> list[str] | None:
        return _parse_custom_number_list_text_pure(s, max_items=max_items)

    def _normalize_custom_string_text(s: str) -> str:
        return _normalize_custom_string_text_pure(s)

    def _normalize_custom_variable_name(s: str) -> str:
        return _normalize_custom_variable_name_pure(s)

    def _is_valid_custom_variable_name(name: str) -> bool:
        return _is_valid_custom_variable_name_pure(name)

    def _is_valid_custom_string_text(s: str) -> bool:
        return _is_valid_custom_string_text_pure(s)

    def _quote_racket_string(s: str) -> str:
        return _quote_racket_string_pure(s)

    def _unquote_racket_string(label: str) -> str:
        return _unquote_racket_string_pure(label)

    def get_next_expected_category(current_sequence: list[dict]) -> str | None:
        """
        Determines the category of the next expected pill based on the current sequence.
        Returns a category string (e.g., "variable", "number") or None.
        """
        if not current_sequence:
            # If the line is empty, typically a keyword (like define) or a function might start.
            # For simplicity, can return None (any) or a common starting category like 'keyword'.
            return None

        # Iterate backwards to find the first pill that defines expectations (function, keyword, operator)
        for i in range(len(current_sequence) - 1, -1, -1):
            pill = current_sequence[i]
            expects_list = pill.get("expects")

            if expects_list is not None:  # Pill has defined expectations
                # How many arguments have been provided for *this* pill?
                args_provided_count = len(current_sequence) - 1 - i

                if args_provided_count < len(expects_list):
                    # Still expecting more arguments for this pill
                    return expects_list[args_provided_count]
                else:
                    # All expected arguments for this pill are provided.
                    # This means the current sequence (starting from this pill) is complete.
                    # The expectation is now determined by the *next* pill in the sequence,
                    # or if this was the last "function-like" pill, it might be terminal or allow anything.
                    # For now, we break and check the very last pill in the whole sequence.
                    break

        # If loop finishes without returning, it means all "expecting" pills are satisfied,
        # or there were no such pills. Check the very last pill of the sequence.
        last_pill_in_sequence = current_sequence[-1]
        if last_pill_in_sequence.get("isTerminal", False):
            return None  # Last pill is terminal, so nothing more is expected.

        # If the last pill is not terminal, and all prior expectations are met,
        # it might allow any next pill (e.g. arguments to 'list' or subsequent operations).
        # Or, if its own 'expects' list was None (variable args), it could still be expecting.
        if last_pill_in_sequence.get("expects") is None and \
           last_pill_in_sequence.get("category") in ["keyword", "function"]:  # e.g. 'list' takes variable args
            return None  # It can take more of anything

        # Default: if no specific expectation, allow anything (None) or a sensible default.
        return None

    # === 6) Grammar Enforcement and Hinting ===
    # Source-of-truth rule integration for append/insert/program validation.

    # --- Grammar enforcement & hint helpers (single source of truth) ---
    from racket_list.rules import allowed_next_categories as _allowed_next_categories
    from racket_list.rules import validate_append as _validate_append
    from racket_list.rules import set_beginner_mode as _set_beginner_mode
    from racket_list.rules import validate_line as _validate_line
    from racket_list.rules import validate_program as _validate_program

    def _show_rule_feedback(message: str):
        if not message:
            return
        page.snack_bar = ft.SnackBar(ft.Text(message), open=True)
        page.update()

    def _list_remaining_capacity_for_line(line: list[dict], *, replacing_count: int = 0) -> int | None:
        """Return remaining list capacity for a line, or None if not in a list.

        `replacing_count` should be 1 when replacing an existing list element (edit-in-place),
        so the replaced slot is counted as available.
        """
        try:
            labels = [p.get("label") for p in line]
            if "list" not in labels:
                return None
            list_idx = max(i for i, lbl in enumerate(labels) if lbl == "list")
            current_elements = max(0, len(line) - (list_idx + 1))
            return max(0, 7 - current_elements + int(replacing_count or 0))
        except Exception as ex:
            _log_ui(f"_list_remaining_capacity_for_line failed: {ex}")
            return None

    def _expand_num_custom_tokens_for_line(
        *,
        line: list[dict],
        base_pill: dict,
        raw: str,
        replacing_count: int = 0,
    ) -> list[dict] | None:
        """Expand a raw num-custom text into pill dicts, applying list-capacity trimming.

        Returns a list of pill dicts (length >= 1) when expansion should happen,
        or None if `raw` is not a valid bulk list.
        """
        tokens = _parse_custom_number_list_text(raw, max_items=7)
        if not tokens:
            return None

        remaining = _list_remaining_capacity_for_line(
            line, replacing_count=replacing_count)
        if remaining is not None:
            tokens = tokens[:remaining]
        if not tokens:
            return []

        spawned: list[dict] = []
        for token in tokens:
            pill = dict(base_pill)
            pill["label"] = token
            pill["instance_id"] = f"{pill.get('id')}-{_page_session_token()}-{sum(len(l) for l in expression_lines)}"
            spawned.append(pill)
        return spawned

    def _parse_non_negative_int_number_label(text: str) -> int | None:
        """Return non-negative integer value for a number-pill label, else None."""

        raw = _normalize_custom_number_text(str(text or ""))
        if not raw or not _is_valid_custom_number_text(raw):
            return None
        if "." in raw:
            return None
        try:
            value = int(raw)
        except ValueError:
            return None
        if value < 0:
            return None
        return value

    def _autocorrect_beginner_mode_range_end(
        line: list[dict],
        *,
        bulk_triplet_insert: bool = False,
    ) -> list[dict]:
        """Auto-correct literal range end values in beginner mode when output length exceeds 7.

        Rule intent:
        - Evaluate using Python-equivalent range length checks.
        - Incremental build (start/end, default step=1): clamp end to start + 7.
        - Bulk triplet insert (start/end/step inserted together): clamp end to start + (7 * step).
        """

        rules_beginner_enabled = False
        try:
            import racket_list.rules as _rules_mod

            rules_beginner_enabled = bool(
                getattr(_rules_mod, "_BEGINNER_MODE_HOMOGENEOUS_LISTS", False))
        except Exception:
            rules_beginner_enabled = False

        if not (beginner_mode_state.get("enabled") or rules_beginner_enabled):
            return list(line)

        corrected = [dict(p) for p in line]

        for idx, pill in enumerate(corrected):
            if str(pill.get("label") or "") != "range":
                continue

            arg_indices: list[int] = []
            arg_values: list[int] = []
            pos = idx + 1
            while pos < len(corrected) and len(arg_values) < 3:
                p = corrected[pos]
                if str(p.get("category") or "") != "number":
                    break
                parsed = _parse_non_negative_int_number_label(p.get("label"))
                if parsed is None:
                    break
                arg_indices.append(pos)
                arg_values.append(parsed)
                pos += 1

            if len(arg_values) < 2:
                continue

            if bulk_triplet_insert and len(arg_values) < 3:
                # When a 3-value range is inserted as one bulk token set, wait
                # until step is present before deciding the corrected end.
                continue

            start = arg_values[0]
            end = arg_values[1]
            step = arg_values[2] if len(arg_values) >= 3 else 1
            if step <= 0:
                continue

            try:
                too_many = len(list(range(start, end, step))) > 7
            except Exception:
                continue

            if not too_many:
                continue

            if len(arg_values) >= 3:
                new_end = start + (7 * step)
            else:
                new_end = start + 7
            corrected[arg_indices[1]]["label"] = str(new_end)

        return corrected

    def get_allowed_next_categories(current_sequence: list[dict]) -> set[str]:
        """Return a set of allowed next categories for stacked hint dots."""
        try:
            return set(_allowed_next_categories(current_sequence))
        except Exception as ex:
            _log_ui(f"get_allowed_next_categories failed: {ex}")
            # Never crash the UI over hint calculation.
            return set()

    def pill_widget(pill_spec: dict, draggable: bool = True, on_click_handler=None,
                    is_in_builder: bool = False, line_idx_for_drag: int = -1,
                    is_drop_target_pill: bool = False):  # New parameter for highlighting
        # This factory keeps palette and builder pill behavior consistent while
        # supporting inline editors, dropdowns, drag payloads, and drop targets.
        category = pill_spec.get("category", "default")
        label = pill_spec.get("label", "?")
        dropdown_opts = pill_spec.get("dropdown_options")

        is_custom_number = pill_spec.get(
            "id") == "num-custom" and category == "number"
        is_custom_string = pill_spec.get(
            "id") == "str-custom" and category == "string"
        is_custom_variable = pill_spec.get(
            "id") == "var-custom" and category == "variable"

        # Palette-num needs its own mutable state for typing without mutating the shared PILLS template.
        # Store it at main() scope so it persists across re-renders.
        if not is_in_builder and is_custom_number:
            palette_state.setdefault(
                "num-custom", str(pill_spec.get("label") or "num"))

        if not is_in_builder and is_custom_string:
            # Store unquoted inner value for the palette editor.
            raw_label = str(pill_spec.get("label") or "text")
            palette_state.setdefault(
                "str-custom", _unquote_racket_string(raw_label))

        if not is_in_builder and is_custom_variable:
            palette_state.setdefault(
                "var-custom", str(pill_spec.get("label") or "var"))

        color = PILL_COLORS.get(category, ft.Colors.GREY_400)
        content_text = ft.Text(
            label, color=ft.Colors.BLACK, weight="bold", size=12)

        pill_height = 30
        pill_width = 70
        drop_padding = 20  # extra to account for dropdown arrow

        pill_content_control = content_text

        draggable_control: ft.Draggable | None = None

        if is_custom_number:
            # Compact input inside a pill. Keep the value in pill_spec['label'].
            pill_width = 82

            _prev_builder_label = str(pill_spec.get(
                "label") or "") if is_in_builder else ""

            def _on_custom_number_focus(e: ft.ControlEvent):
                # Treat the initial 'num' as a placeholder.
                nonlocal _prev_builder_label
                if is_in_builder:
                    _prev_builder_label = str(pill_spec.get("label") or "")
                if str(e.control.value or "") == "num":
                    e.control.value = ""
                    if is_in_builder:
                        pill_spec["label"] = ""
                    else:
                        palette_state["num-custom"] = ""
                    e.control.border_color = color
                    if is_in_builder:
                        update_code_view()
                    page.update()

            def _on_custom_number_change(e: ft.ControlEvent):
                raw_typed = str(e.control.value or "")
                raw = _normalize_custom_number_text(raw_typed)

                def _is_palette_partial_number_list(text: str) -> bool:
                    """Return True for in-progress (but plausibly valid) palette bulk typing.

                    This allows learners to type negatives/decimals without the field reverting
                    while still disallowing obvious garbage.
                    """

                    if text is None:
                        return False

                    t = str(text)
                    if t.strip() == "":
                        return True

                    # Palette sanitizer guarantees no double spaces; tolerate single separator spaces.
                    if "\n" in t or "\r" in t or "\t" in t:
                        return False

                    if "  " in t:
                        return False

                    if t.startswith(" "):
                        return False

                    # Allow a trailing space if the user is about to start the next token.
                    has_trailing_space = t.endswith(" ")
                    if has_trailing_space:
                        t = t[:-1]

                    parts = t.split(" ") if t != "" else [""]
                    if any(p == "" for p in parts):
                        return False
                    if len(parts) > 7:
                        return False

                    for i, token in enumerate(parts):
                        token = str(token)
                        is_last = i == (len(parts) - 1)

                        # Completed tokens must be fully valid.
                        if not is_last:
                            if not _is_valid_custom_number_text(token):
                                return False
                            continue

                        # Last token may be partial.
                        if _is_valid_custom_number_text(token):
                            continue
                        if token in {"-"}:
                            continue
                        if token.endswith("."):
                            body = token[1:] if token.startswith(
                                "-") else token
                            # Require at least one digit before the '.'
                            if body != "." and body[:-1].isdigit():
                                continue
                        return False

                    return True

                # In-builder: num-custom is strictly single-value. Prevent bulk/list typing.
                if is_in_builder:
                    sanitized_single = _sanitize_custom_number_builder_input_pure(
                        raw_typed)
                    if sanitized_single != raw_typed:
                        e.control.value = sanitized_single
                        raw = _normalize_custom_number_text(sanitized_single)

                # Active-prevention applies only to palette typing.
                if not is_in_builder:
                    sanitized = _sanitize_custom_number_list_palette_input_pure(
                        raw_typed, max_items=7)
                    if sanitized != raw_typed:
                        e.control.value = sanitized
                        raw = _normalize_custom_number_text(sanitized)
                if raw.strip() == "":
                    if is_in_builder:
                        pill_spec["label"] = ""
                    else:
                        palette_state["num-custom"] = ""
                    e.control.border_color = color
                elif (" " in raw) and (_parse_custom_number_list_text(raw, max_items=7) is not None):
                    # Bulk input (palette): keep raw string (including spaces) so drag/drop can spawn pills.
                    if is_in_builder:
                        pill_spec["label"] = raw
                    else:
                        palette_state["num-custom"] = raw
                    e.control.border_color = color
                elif _is_valid_custom_number_text(raw):
                    if is_in_builder:
                        pill_spec["label"] = raw
                    else:
                        palette_state["num-custom"] = raw
                    e.control.border_color = color
                else:
                    if not is_in_builder:
                        # Palette: active prevention philosophy.
                        # Keep partial-but-promising numeric typing states (e.g. '-', '1.') so the
                        # UI doesn't fight the learner, but still revert obvious garbage.
                        if _is_palette_partial_number_list(raw):
                            palette_state["num-custom"] = raw
                            e.control.border_color = color
                        else:
                            # Keep the field at the last known-good value and do not show red frames.
                            last_good = str(
                                palette_state.get("num-custom") or "")
                            e.control.value = last_good
                            e.control.border_color = color
                    else:
                        # Builder: allow temporary invalid typing but show warning.
                        e.control.border_color = ft.Colors.RED_ACCENT_700
                # Palette-only: keep Draggable payload in sync with typed value.
                if (not is_in_builder) and is_custom_number and draggable_control is not None:
                    draggable_control.data["label"] = str(
                        palette_state.get("num-custom") or "num")
                if is_in_builder:
                    update_code_view()
                page.update()

            def _on_custom_number_blur(e: ft.ControlEvent):
                """Commit editing for in-builder num-custom.

                In-builder num-custom is single-value only; bulk/list input is not allowed.
                Invalid edits revert silently.
                """
                nonlocal _prev_builder_label

                if not is_in_builder:
                    return

                raw_typed = str(e.control.value or "")
                raw = _normalize_custom_number_text(raw_typed)

                # Treat placeholder/empty as empty.
                if raw.strip() in {"", "num"}:
                    pill_spec["label"] = ""
                    e.control.value = ""
                    e.control.border_color = color
                    update_code_view(clear_eval=False)
                    page.update()
                    return

                # Bulk/list input is not allowed in-builder: revert silently.
                if " " in raw:
                    pill_spec["label"] = _prev_builder_label
                    e.control.value = str(_prev_builder_label or "")
                    e.control.border_color = color
                    update_code_view(clear_eval=False)
                    page.update()
                    return

                # Single number: validate.
                if not _is_valid_custom_number_text(raw):
                    pill_spec["label"] = _prev_builder_label
                    e.control.value = str(_prev_builder_label or "")
                    e.control.border_color = color
                    update_code_view(clear_eval=False)
                    page.update()
                    return

                pill_spec["label"] = raw
                e.control.value = raw
                e.control.border_color = color
                update_code_view(clear_eval=False)
                page.update()

            pill_content_control = ft.TextField(
                value=str((palette_state.get("num-custom") or "num")
                          if (not is_in_builder and is_custom_number) else label),
                width=pill_width,
                dense=True,
                border_color=color,
                bgcolor=color,
                text_style=ft.TextStyle(
                    weight="bold", color=ft.Colors.BLACK, size=11),
                text_align=ft.TextAlign.CENTER,
                content_padding=ft.Padding.symmetric(horizontal=8, vertical=4),
                on_focus=_on_custom_number_focus,
                on_change=_on_custom_number_change,
                on_blur=_on_custom_number_blur,
            )

        if is_custom_string:
            pill_width = 82

            def _on_custom_string_focus(e: ft.ControlEvent):
                if str(e.control.value or "") == "text":
                    e.control.value = ""
                    if is_in_builder:
                        pill_spec["label"] = _quote_racket_string("")
                    else:
                        palette_state["str-custom"] = ""
                    e.control.border_color = color
                    if is_in_builder:
                        update_code_view()
                    page.update()

            def _on_custom_string_change(e: ft.ControlEvent):
                raw = _normalize_custom_string_text(e.control.value)
                if raw.strip() == "":
                    if is_in_builder:
                        pill_spec["label"] = _quote_racket_string("")
                    else:
                        palette_state["str-custom"] = ""
                    e.control.border_color = color
                elif _is_valid_custom_string_text(raw):
                    if is_in_builder:
                        pill_spec["label"] = _quote_racket_string(raw)
                    else:
                        palette_state["str-custom"] = raw
                    e.control.border_color = color
                else:
                    e.control.border_color = ft.Colors.RED_ACCENT_700

                if (not is_in_builder) and is_custom_string and draggable_control is not None:
                    draggable_control.data["label"] = _quote_racket_string(
                        palette_state.get("str-custom") or "")

                if is_in_builder:
                    update_code_view()
                page.update()

            display_value = (
                (palette_state.get("str-custom") or "text")
                if (not is_in_builder and is_custom_string)
                else _unquote_racket_string(label)
            )
            pill_content_control = ft.TextField(
                value=str(display_value),
                width=pill_width,
                dense=True,
                border_color=color,
                bgcolor=color,
                text_style=ft.TextStyle(
                    weight="bold", color=ft.Colors.BLACK, size=11),
                text_align=ft.TextAlign.CENTER,
                content_padding=ft.Padding.symmetric(horizontal=8, vertical=4),
                on_focus=_on_custom_string_focus,
                on_change=_on_custom_string_change,
            )

        if is_custom_variable:
            pill_width = 82

            def _on_custom_variable_focus(e: ft.ControlEvent):
                if str(e.control.value or "") == "var":
                    e.control.value = ""
                    if is_in_builder:
                        pill_spec["label"] = ""
                    else:
                        palette_state["var-custom"] = ""
                    e.control.border_color = color
                    if is_in_builder:
                        update_code_view()
                    page.update()

            def _on_custom_variable_change(e: ft.ControlEvent):
                raw = _normalize_custom_variable_name(e.control.value)
                if raw.strip() == "":
                    if is_in_builder:
                        pill_spec["label"] = ""
                    else:
                        palette_state["var-custom"] = ""
                    e.control.border_color = color
                elif _is_valid_custom_variable_name(raw):
                    if is_in_builder:
                        pill_spec["label"] = raw
                    else:
                        palette_state["var-custom"] = raw
                    e.control.border_color = color
                else:
                    e.control.border_color = ft.Colors.RED_ACCENT_700

                if (not is_in_builder) and is_custom_variable and draggable_control is not None:
                    draggable_control.data["label"] = str(
                        palette_state.get("var-custom") or "var")

                if is_in_builder:
                    update_code_view()
                page.update()

            pill_content_control = ft.TextField(
                value=str((palette_state.get("var-custom") or "var")
                          if (not is_in_builder and is_custom_variable) else label),
                width=pill_width,
                dense=True,
                border_color=color,
                bgcolor=color,
                text_style=ft.TextStyle(
                    weight="bold", color=ft.Colors.BLACK, size=11),
                text_align=ft.TextAlign.CENTER,
                content_padding=ft.Padding.symmetric(horizontal=8, vertical=4),
                on_focus=_on_custom_variable_focus,
                on_change=_on_custom_variable_change,
            )
        if dropdown_opts:
            # Make dropdown same width as other pills
            pill_width = pill_width + drop_padding

            dropdown_values = [str(opt) for opt in dropdown_opts]

            dropdown_state_key = f"dropdown::{pill_spec.get('id') or pill_spec.get('label') or ''}"
            if (not is_in_builder) and dropdown_values:
                palette_state.setdefault(
                    dropdown_state_key, dropdown_values[0])

            # Builder must never have a non-option value (it would generate invalid code like (Op)).
            # Default to the first option when label isn't a real option.
            if is_in_builder and dropdown_values and (label not in dropdown_values):
                pill_spec["label"] = dropdown_values[0]
                label = pill_spec["label"]

            if not is_in_builder:
                # Palette: show the pill's template label (e.g. "Op") until the user makes a selection,
                # but keep a valid selected value in palette_state for drag payload.
                if dropdown_state_key in palette_state:
                    selected_val = str(palette_state.get(
                        dropdown_state_key) or "")
                    if selected_val != dropdown_values[0]:
                        label = selected_val

            # A mutable text control so the popup trigger label can update immediately
            # when the user selects an option (without requiring a full UI rebuild).
            popup_label_text = ft.Text(
                str(label), color=ft.Colors.BLACK, weight="bold", size=12)

            def _set_dropdown_value(new_val: str) -> None:
                pill_spec["label"] = new_val
                popup_label_text.value = str(new_val)
                if is_in_builder:
                    inst_id = pill_spec.get("instance_id")
                    if inst_id is not None and 0 <= line_idx_for_drag < len(expression_lines):
                        for p in expression_lines[line_idx_for_drag]:
                            if p.get("instance_id") == inst_id:
                                p["label"] = new_val
                                break
                    update_code_view()
                    render_expression_lines_ui()
                    page.update()
                else:
                    palette_state[dropdown_state_key] = str(new_val)
                    if draggable_control is not None:
                        draggable_control.data["label"] = str(new_val)
                    # Palette dropdown selection should insert the pill like a double-click.
                    _try_append_palette_pill_to_last_line(
                        str(pill_spec.get("id") or ""))
                    page.update()

            def _popup_pill_button(display_text: str, *, interactive: bool) -> ft.Control:
                pill_button = ft.PopupMenuButton(
                    content=ft.Container(
                        width=pill_width,
                        padding=ft.Padding.symmetric(horizontal=6, vertical=0),
                        alignment=ft.Alignment(0, 0),
                        content=ft.Row(
                            controls=[
                                popup_label_text,
                                ft.Icon(ft.Icons.ARROW_DROP_DOWN,
                                        size=14, color=ft.Colors.BLACK),
                            ],
                            spacing=4,
                            alignment=ft.MainAxisAlignment.CENTER,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                    ),
                    items=[
                        ft.PopupMenuItem(content=str(opt),
                                         on_click=(lambda e, v=str(
                                             opt): _set_dropdown_value(v)),
                                         )
                        for opt in dropdown_opts
                    ],
                )
                if not interactive:
                    pill_button.disabled = True
                return pill_button

            if not is_in_builder:
                # Palette: interactive pill-style popup button.
                pill_content_control = _popup_pill_button(
                    label, interactive=True)
            else:
                # Builder: interactive pill-style popup button.
                pill_content_control = _popup_pill_button(
                    str(label), interactive=True)

        container_padding = ft.Padding.symmetric(horizontal=10, vertical=5)

        current_border = ft.Border.all(
            1, ft.Colors.with_opacity(0.5, ft.Colors.BLACK))
        if is_drop_target_pill:
            current_border = ft.Border.all(2, ft.Colors.BLUE_ACCENT_700)

        pill_container = ft.Container(
            content=pill_content_control,
            bgcolor=color,
            border_radius=15,
            padding=container_padding,
            margin=2,
            border=current_border,  # Use dynamic border
            height=pill_height,
            width=pill_width,
            alignment=ft.Alignment(0, 0),
            on_click=on_click_handler,
            data=pill_spec  # Store the full spec, useful for pills in the builder
        )

        if draggable:
            # IMPORTANT:
            # - Palette pills (templates) must never be shared/mutated by builder instances.
            # - Builder pills should drag their current state.
            drag_data = dict(pill_spec)
            if is_in_builder:  # Pill is in the builder, set specific drag data for reordering
                drag_data["source"] = "builder"
                drag_data["original_line_idx"] = line_idx_for_drag
                # instance_id is already in pill_spec for builder pills

                # Make the pill container itself a drop target for insertion
                # This DragTarget is for dropping ONTO this specific pill.
                pill_drop_target_content = ft.DragTarget(
                    group="pill",
                    content=pill_container,  # The visual pill is the content of this inner target
                    data={  # Data for this specific pill as a target
                        "target_type": "pill_on_pill",
                        "line_idx": line_idx_for_drag,
                        "target_instance_id": pill_spec.get("instance_id")
                    },
                    on_accept=lambda e, tl_idx=line_idx_for_drag, t_inst_id=pill_spec.get("instance_id"):
                    on_accept_pill_onto_pill(e, tl_idx, t_inst_id),
                    on_will_accept=lambda e, tl_idx=line_idx_for_drag, t_inst_id=pill_spec.get("instance_id"):
                    on_will_accept_over_specific_pill(e, tl_idx, t_inst_id),
                    on_leave=lambda e: on_leave_specific_pill_target(e)
                )
                # The Draggable wraps this new DragTarget content
                return ft.Draggable(
                    group="pill",
                    content=pill_drop_target_content,
                    data=drag_data,
                    on_drag_start=lambda e, inst=str(pill_spec.get(
                        "instance_id") or ""): _mark_drag_start("builder", inst),
                )

            else:  # Pill is from palette
                drag_data["source"] = "palette"
                # instance_id will be added when dropped onto a line.
                # Ensure we don't accidentally carry builder-only keys.
                drag_data.pop("instance_id", None)
                drag_data.pop("original_line_idx", None)
                # For the editable number pill in the palette, carry the typed value into the drag payload
                # without mutating the template spec.
                if is_custom_number:
                    drag_data["label"] = str(
                        palette_state.get("num-custom") or "num")
                if is_custom_string:
                    drag_data["label"] = _quote_racket_string(
                        palette_state.get("str-custom") or "")
                if is_custom_variable:
                    drag_data["label"] = str(
                        palette_state.get("var-custom") or "var")
                # For dropdown pills dragged from the palette, ensure payload uses a real option value
                # (so the newly created builder instance starts valid).
                if dropdown_opts:
                    opts = [str(opt) for opt in (
                        pill_spec.get("dropdown_options") or [])]
                    if opts and (drag_data.get("label") not in opts):
                        drag_data["label"] = opts[0]
                draggable_control = ft.Draggable(
                    group="pill",
                    content=pill_container,
                    data=drag_data,
                    on_drag_start=lambda e, pid=str(pill_spec.get(
                        "id") or ""): _mark_drag_start("palette", pid),
                )
                return draggable_control
        else:
            # This case should ideally not be used if builder pills are always draggable.
            # If it were used, and it's a builder pill, it should still be a DragTarget for others to drop on.
            if is_in_builder:
                return ft.DragTarget(
                    group="pill",
                    content=pill_container,
                    data={
                        "target_type": "pill_on_pill",
                        "line_idx": line_idx_for_drag,
                        "target_instance_id": pill_spec.get("instance_id")
                    },
                    on_accept=lambda e, tl_idx=line_idx_for_drag, t_inst_id=pill_spec.get("instance_id"):
                    on_accept_pill_onto_pill(e, tl_idx, t_inst_id),
                    on_will_accept=lambda e, tl_idx=line_idx_for_drag, t_inst_id=pill_spec.get("instance_id"):
                    on_will_accept_over_specific_pill(e, tl_idx, t_inst_id),
                    on_leave=lambda e: on_leave_specific_pill_target(e)
                )
            return pill_container

    # === 7) Palette Construction and Click-to-Append Flow ===
    # Palette pills are templates; builder pills are instances with instance_id.

    def build_palette():
        category_order = ["keyword", "function", "operator", "condition",
                          "logic", "variable", "number", "string", "bool_null"]

        grouped_pills_by_cat = {cat: [] for cat in category_order}
        for pill_s in PILLS:
            cat = pill_s["category"]
            if cat in grouped_pills_by_cat:
                grouped_pills_by_cat[cat].append(pill_s)

        palette_column = ft.Column(scroll=ft.ScrollMode.AUTO, spacing=10)

        display_category_names = {
            "keyword": "Keywords", "function": "Functions", "operator": "Operators",
            "condition": "Conditions & Predicates", "logic": "Boolean Logic",
            "variable": "Variables",
            "number": "Numbers", "string": "Strings", "bool_null": "Boolean & Null"
        }

        for category_key in category_order:
            pills_in_cat = grouped_pills_by_cat.get(category_key, [])
            if not pills_in_cat:
                continue

            palette_column.controls.append(
                ft.Text(
                    display_category_names.get(
                        category_key, category_key.capitalize()),
                    weight="bold",
                    size=14,
                    color="#1e3662"  # Setting category name color to #1e3662
                )
            )

            row_of_pills = ft.Row(wrap=True, spacing=4, run_spacing=4)
            for pill_s in pills_in_cat:
                row_of_pills.controls.append(pill_widget(pill_s, draggable=True, on_click_handler=lambda e, pid=str(
                    pill_s.get("id") or ""): _on_palette_pill_click(e, pid)))
            palette_column.controls.append(row_of_pills)

        return palette_column

    def _make_builder_pill_from_palette_template(template: dict) -> dict:
        """Create a safe builder pill instance from a palette template.

        This mirrors drag-payload behavior: custom-input pills use current palette_state
        as a placeholder value (not a prompt).
        """
        inst = dict(template)
        inst["instance_id"] = f"{inst.get('id')}-{_page_session_token()}-{sum(len(l) for l in expression_lines)}"

        pill_id = str(inst.get("id") or "")
        dropdown_opts = inst.get("dropdown_options")

        if pill_id == "num-custom":
            inst["label"] = str(palette_state.get("num-custom") or "num")
        elif pill_id == "str-custom":
            inst["label"] = _quote_racket_string(
                palette_state.get("str-custom") or "")
        elif pill_id == "var-custom":
            inst["label"] = str(palette_state.get("var-custom") or "var")

        # For dropdown pills, ensure an allowed label.
        if dropdown_opts:
            opts = [str(opt) for opt in (inst.get("dropdown_options") or [])]
            if opts and (str(inst.get("label") or "") not in opts):
                inst["label"] = opts[0]

        return inst

    def _try_append_palette_pill_to_last_line(pill_id: str) -> bool:
        """Append a palette pill to the end of the last line.

        Returns True if appended, False if rejected (no-op).

        Traceability: REQ-UI-FUNC-001..006 and REQ-CORE-FUNC-004/005.
        """
        nonlocal expression_lines

        def _dbg(msg: str) -> None:
            """Debug-only logging for silent rejections.

            Enabled when `RACKET_LIST_DEBUG=1` or `debug=1` in the environment.
            """
            try:
                if str(os.environ.get("RACKET_LIST_DEBUG", "") or os.environ.get("debug", "")).strip() not in {"1", "true", "True"}:
                    return
                print(f"[racket-list][double-click] {msg}")
            except Exception as ex:
                _log_ui(f"_dbg failed: {ex}")

        # Only allow in edit mode.
        if page_mode.get("mode") != "edit":
            return False

        pill_id = str(pill_id or "").strip()
        if not pill_id:
            return False

        template = None
        for p in PILLS:
            if str(p.get("id") or "") == pill_id:
                template = p
                break
        if template is None:
            _dbg(f"Unknown pill_id: {pill_id}")
            return False

        if not expression_lines:
            expression_lines = [[]]

        new_pill = _make_builder_pill_from_palette_template(template)

        # Prefer the most recently interacted line, fallback to last line.
        try:
            li = int(
                last_interacted_line_ref.current) if last_interacted_line_ref.current is not None else None
        except Exception as ex:
            _log_ui(
                f"_try_append_palette_pill_to_last_line: last_interacted_line_ref parse failed: {ex}")
            li = None
        target_line_idx = li if (li is not None and 0 <= li < len(
            expression_lines)) else (len(expression_lines) - 1)

        # Special-case: bulk custom-number entry via palette double-click.
        # Matches drag/drop & E2E semantics:
        # - strict single-space tokenization (via `_parse_custom_number_list_text`)
        # - trim to remaining list capacity when appending inside a list (max 7)
        # - validate incrementally
        # - silent no-op on reject
        if new_pill.get("id") == "num-custom" and new_pill.get("category") == "number":
            raw_typed = str(palette_state.get("num-custom") or "num")
            raw = _normalize_custom_number_text(raw_typed)
            if (not expression_lines[target_line_idx]) and raw in {"", "num"}:
                _dbg("num-custom rejected: placeholder cannot start a line")
                return False
            if " " in raw:
                tokens = _parse_custom_number_list_text(raw, max_items=7)
                if not tokens:
                    _dbg("Bulk num-custom rejected: invalid token list")
                    return False

                existing_line = list(expression_lines[target_line_idx])
                list_labels = [p.get("label") for p in existing_line]
                if "list" in list_labels:
                    list_idx = max(i for i, lbl in enumerate(
                        list_labels) if lbl == "list")
                    current_elements = max(
                        0, len(existing_line) - (list_idx + 1))
                    remaining_capacity = max(0, 7 - current_elements)
                    tokens = tokens[:remaining_capacity]

                if not tokens:
                    _dbg("Bulk num-custom rejected: list full")
                    return False

                candidate_line = existing_line
                bulk_triplet_insert = bool(
                    len(tokens) >= 3
                    and any(str(p.get("label") or "") == "range" for p in existing_line)
                )
                if bulk_triplet_insert:
                    start_v = _parse_non_negative_int_number_label(tokens[0])
                    end_v = _parse_non_negative_int_number_label(tokens[1])
                    step_v = _parse_non_negative_int_number_label(tokens[2])
                    if (start_v is not None) and (end_v is not None) and (step_v is not None) and step_v > 0:
                        if len(list(range(start_v, end_v, step_v))) > 7:
                            tokens = list(tokens)
                            tokens[1] = str(start_v + (7 * step_v))
                for token in tokens:
                    spawned = dict(new_pill)
                    spawned["label"] = token
                    spawned["instance_id"] = f"{spawned.get('id')}-{_page_session_token()}-{sum(len(l) for l in expression_lines)}"
                    candidate_line = candidate_line + [spawned]

                candidate_line = _autocorrect_beginner_mode_range_end(
                    candidate_line,
                    bulk_triplet_insert=bulk_triplet_insert,
                )
                candidate_program = list(expression_lines)
                candidate_program[target_line_idx] = candidate_line
                validation = _validate_program(candidate_program)
                if not validation.ok:
                    _dbg(
                        f"Bulk num-custom rejected by validation: {validation.message}")
                    return False

                # Accept spawned batch.
                expression_lines[target_line_idx] = candidate_line
                try:
                    _refresh_builder_ui()
                except Exception as ex:
                    _log_ui(
                        f"_try_append_palette_pill_to_last_line: _refresh_builder_ui failed: {ex}")
                    try:
                        render_expression_lines_ui()
                    except Exception as inner_ex:
                        _log_ui(
                            f"_try_append_palette_pill_to_last_line: render_expression_lines_ui fallback failed: {inner_ex}")
                    try:
                        update_code_view(clear_eval=False)
                    except Exception as inner_ex:
                        _log_ui(
                            f"_try_append_palette_pill_to_last_line: update_code_view fallback failed: {inner_ex}")
                    try:
                        page.update()
                    except Exception as inner_ex:
                        _log_ui(
                            f"_try_append_palette_pill_to_last_line: page.update fallback failed: {inner_ex}")
                return True

            # Single number case.
            # Allow the default placeholder label ("num") to be appended; this
            # matches the teaching/builder expectation that a placeholder pill
            # can exist before user commits a numeric value.
            if raw == "":
                raw = "num"
            if raw != "num" and not _is_valid_custom_number_text(raw):
                _dbg("num-custom rejected: invalid single number")
                return False
            new_pill["label"] = raw

        if new_pill.get("id") == "var-custom" and new_pill.get("category") == "variable":
            raw_name = str(palette_state.get("var-custom") or "var").strip()
            # Allow the default placeholder ("var") to be appended; user can edit later.
            if raw_name != "var" and raw_name and not _is_valid_custom_variable_name(raw_name):
                _dbg("var-custom rejected: invalid variable name")
                return False
            new_pill["label"] = raw_name or "var"

        candidate_line = list(expression_lines[target_line_idx]) + [new_pill]
        candidate_line = _autocorrect_beginner_mode_range_end(
            candidate_line, bulk_triplet_insert=False)
        candidate_program = list(expression_lines)
        candidate_program[target_line_idx] = candidate_line

        validation = _validate_program(candidate_program)
        if not validation.ok:
            _dbg(f"Append rejected by validation: {validation.message}")
            return False

        # Accept.
        expression_lines[target_line_idx] = candidate_line
        try:
            _refresh_builder_ui()
        except Exception as ex:
            _log_ui(
                f"_try_append_palette_pill_to_last_line: _refresh_builder_ui failed after accept: {ex}")
            # Fallback: keep it safe even if called early.
            try:
                render_expression_lines_ui()
            except Exception as inner_ex:
                _log_ui(
                    f"_try_append_palette_pill_to_last_line: render_expression_lines_ui fallback failed after accept: {inner_ex}")
            try:
                update_code_view(clear_eval=False)
            except Exception as inner_ex:
                _log_ui(
                    f"_try_append_palette_pill_to_last_line: update_code_view fallback failed after accept: {inner_ex}")
            try:
                page.update()
            except Exception as inner_ex:
                _log_ui(
                    f"_try_append_palette_pill_to_last_line: page.update fallback failed after accept: {inner_ex}")
        return True

    def _on_palette_pill_click(e: ft.ControlEvent, pill_id: str) -> None:
        """Append on single click, skipping near-instant duplicate misclicks.

        Traceability: REQ-UI-FUNC-001/002 and REQ-UI-POL-002.
        """
        try:
            now_ms = int(getattr(e, "time_stamp", None) or 0)
            if not now_ms:
                import time as _time
                now_ms = int(_time.time() * 1000)
        except Exception as ex:
            _log_ui(f"_on_palette_pill_click timestamp parse failed: {ex}")
            now_ms = 0

        prev_id = str(_palette_click_state.get("last_pill_id") or "")
        prev_ts = int(_palette_click_state.get("last_ts_ms") or 0)

        is_misclick_duplicate = (
            (pill_id == prev_id)
            and (now_ms > 0)
            and (prev_ts > 0)
            and ((now_ms - prev_ts) <= _PALETTE_MISSCLICK_GUARD_MS)
        )

        _palette_click_state["last_pill_id"] = str(pill_id or "")
        _palette_click_state["last_ts_ms"] = int(now_ms or 0)

        # Ignore click events that are a by-product of drag gestures.
        if _was_recent_drag_click("palette", str(pill_id or ""), now_ms=now_ms):
            return

        if is_misclick_duplicate:
            return

        # Single-click append path; rejection remains a silent no-op by requirement.
        try:
            _try_append_palette_pill_to_last_line(pill_id)
        except Exception as ex:
            _log_ui(f"_on_palette_pill_click append failed: {ex}")

    # === 8) Builder Line State, Selection, and Rendering ===
    # Owns line-level refs (selection/highlight) and safe UI refresh semantics.

    # --- Multi-Line Builder Logic & State ---
    from types import SimpleNamespace

    active_drag_target_line_ref = SimpleNamespace(current=None)
    active_drag_target_pill_ref = SimpleNamespace(current=None)
    highlighted_error_line_ref = SimpleNamespace(current=None)
    last_interacted_line_ref = SimpleNamespace(current=None)

    def _mark_last_interacted_line(line_idx: int | None) -> None:
        try:
            last_interacted_line_ref.current = int(
                line_idx) if line_idx is not None else None
        except Exception as ex:
            _log_ui(f"_mark_last_interacted_line failed: {ex}")
            last_interacted_line_ref.current = None

    def _on_builder_pill_click(e: ft.ControlEvent, line_idx: int, pill_idx: int, instance_token: str) -> None:
        try:
            now_ms = int(getattr(e, "time_stamp", None) or 0)
            if _was_recent_drag_click("builder", str(instance_token or ""), now_ms=now_ms):
                return
        except Exception:
            pass
        _mark_last_interacted_line(line_idx)
        remove_pill_from_line(line_idx, pill_idx)

    def _select_expression_line(line_idx: int) -> None:
        if not (0 <= int(line_idx) < len(expression_lines)):
            return
        _mark_last_interacted_line(line_idx)
        highlighted_error_line_ref.current = None
        render_expression_lines_ui()

    def _refresh_builder_ui() -> None:
        render_expression_lines_ui()
        # `update_code_view()` is defined later in `main()`; it will exist by the
        # time this function is invoked via normal UI events.  During E2E startup
        # the HTTP-server thread may call this before that `def` executes — just
        # skip silently; the `page.update()` below will still fire.
        try:
            update_code_view()
        except NameError:
            pass  # Not yet defined; page.update() below covers the render.
        page.update()

    def render_expression_lines_ui():
        nonlocal lines_container_ctrl  # Ensure we are updating the correct Column
        lines_container_ctrl.controls.clear()

        for line_idx, current_line_pills in enumerate(expression_lines):
            pill_widgets_for_line = []
            for pill_idx, pill_spec in enumerate(current_line_pills):
                # Closure to capture line_idx and pill_idx for removal
                # Make sure pill_spec has 'instance_id' for unique removal if needed, though index-based is fine for now
                on_click_pill_in_builder = (
                    lambda e, li=line_idx, pi=pill_idx, inst=str(pill_spec.get("instance_id") or ""):
                    _on_builder_pill_click(e, li, pi, inst)
                )
                is_currently_drop_target = active_drag_target_pill_ref.current == pill_spec.get(
                    "instance_id")
                pill_w = pill_widget(
                    pill_spec,
                    draggable=True,
                    is_in_builder=True,
                    line_idx_for_drag=line_idx,
                    on_click_handler=on_click_pill_in_builder,
                    is_drop_target_pill=is_currently_drop_target  # Pass the highlight flag
                )
                pill_widgets_for_line.append(pill_w)

            # Add placeholder for next pill or empty line hint
            allowed_categories = get_allowed_next_categories(
                current_line_pills)
            if not current_line_pills:  # Empty line hint
                pill_widgets_for_line.append(ft.Text(
                    "Drop pills here...", size=10, color=ft.Colors.GREY_500, italic=True, weight="w200"))
            elif allowed_categories:  # Hint for next pill if line is not empty and expects something
                # Stacked dots: overlap horizontally (>= 20%) to stay compact.
                dot_size = 10
                overlap = 0.2
                step = int(dot_size * (1.0 - overlap))

                cats = sorted(allowed_categories)
                dot_children = []
                for i, cat in enumerate(cats):
                    dot_color = PILL_COLORS.get(cat, ft.Colors.BLACK_26)
                    dot_children.append(
                        ft.Container(
                            width=dot_size,
                            height=dot_size,
                            bgcolor=dot_color,
                            border_radius=dot_size // 2,
                            left=i * step,
                        )
                    )

                pill_widgets_for_line.append(
                    ft.Container(
                        width=(dot_size + (len(cats) - 1) *
                               step) if cats else dot_size,
                        height=dot_size,
                        content=ft.Stack(dot_children),
                    )
                )
            # Else, if line is not empty and not expecting (e.g. terminal), no dot is shown.

            line_content_row = ft.Row(
                pill_widgets_for_line,
                wrap=True,  # Allow pills to wrap within a line if many
                spacing=4,
                run_spacing=4,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                # min_height=38 # Ensure row has some min height even if empty for drop target visibility
            )

            # Determine border and background for highlighting drag over and errors
            line_border_color = ft.Colors.GREY_400
            line_bgcolor = ft.Colors.with_opacity(0.02, ft.Colors.BLACK_12)
            current_border_style = "dashed" if not current_line_pills else "solid"
            border_width = 1

            if highlighted_error_line_ref.current == line_idx:
                line_border_color = ft.Colors.RED_ACCENT_700
                line_bgcolor = ft.Colors.with_opacity(
                    0.1, ft.Colors.RED_ACCENT_100)
                current_border_style = "solid"
                border_width = 2
            elif active_drag_target_line_ref.current == line_idx:  # Drag highlight only if not an error line
                line_border_color = ft.Colors.GREEN_ACCENT_700
                line_bgcolor = ft.Colors.with_opacity(
                    0.1, ft.Colors.GREEN_ACCENT_100)
                border_width = 2
            elif last_interacted_line_ref.current == line_idx:
                line_border_color = ft.Colors.BLUE_400
                line_bgcolor = ft.Colors.with_opacity(0.08, ft.Colors.BLUE_100)
                border_width = 2

            line_drop_target_content = ft.Container(
                content=line_content_row,
                padding=ft.Padding.symmetric(horizontal=8, vertical=5),
                border_radius=6,
                border=ft.Border.all(border_width, line_border_color),
                bgcolor=line_bgcolor,
                height=42,
                on_click=lambda e, current_line_idx=line_idx: _select_expression_line(
                    current_line_idx),
            )

            line_drop_target = ft.DragTarget(
                group="pill",
                content=line_drop_target_content,
                on_accept=lambda e, current_line_idx=line_idx: on_accept_pill_to_line(
                    e, current_line_idx),
                on_will_accept=lambda e, current_line_idx=line_idx: on_will_accept_pill_on_line(
                    e, current_line_idx),
                on_leave=lambda e: on_leave_line_drag_target(
                    e),  # Use the existing on_leave handler
                data=line_idx  # Store line index in DragTarget data, useful for on_accept
            )

            remove_line_button = ft.IconButton(
                ft.Icons.DELETE_OUTLINE_ROUNDED,  # Changed icon
                tooltip=f"Remove line {line_idx + 1}",
                on_click=lambda e, current_line_idx=line_idx: remove_expression_line(
                    current_line_idx),
                icon_size=18,  # Slightly larger
                icon_color=ft.Colors.GREY_600,
                # Only show if more than one line
                visible=len(expression_lines) > 1,
                # Make it circular
                style=ft.ButtonStyle(shape=ft.CircleBorder(), padding=5)
            )

            # Each line in the lines_container_ctrl is a Row containing the drop target and the remove button
            full_line_ui = ft.Row(
                [ft.Container(line_drop_target, expand=True),
                 remove_line_button],  # Drop target expands
                alignment=ft.MainAxisAlignment.START,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=5
            )
            lines_container_ctrl.controls.append(full_line_ui)

        # Avoid accessing `.page` directly before mount; it raises in newer Flet.
        try:
            lines_container_ctrl.update()
        except Exception:
            # Benign during early mount; a later page.update() applies state.
            pass

    def add_expression_line(e=None):
        expression_lines.append([])
        _mark_last_interacted_line(len(expression_lines) - 1)
        highlighted_error_line_ref.current = None
        _refresh_builder_ui()

    def remove_expression_line(line_idx: int):
        if len(expression_lines) > 1 and 0 <= line_idx < len(expression_lines):
            del expression_lines[line_idx]
            _refresh_builder_ui()

    def remove_pill_from_line(line_idx: int, pill_idx_in_line: int):
        if 0 <= line_idx < len(expression_lines) and \
           0 <= pill_idx_in_line < len(expression_lines[line_idx]):
            del expression_lines[line_idx][pill_idx_in_line]
            _refresh_builder_ui()

    # === 9) Drag/Drop and Mid-Line Insert Semantics ===
    # Handles move/copy behaviors from palette/builder with validation rollback.

    # --- Drag and Drop Handlers for Lines ---
    def on_will_accept_pill_on_line(e: ft.DragWillAcceptEvent, line_idx: int):
        # Flet 0.84 uses mutable event acceptance for drag targets.
        # Returning True is not sufficient; we must set e.accept.
        try:
            e.accept = True
        except Exception:
            pass
        active_drag_target_line_ref.current = line_idx
        last_interacted_line_ref.current = line_idx
        # Clear previous error highlight once the user tries again.
        highlighted_error_line_ref.current = None
        # Do not rebuild UI during drag hover; rerenders can invalidate drop targets.
        return True

    def on_leave_line_drag_target(e: ft.DragTargetEvent):
        active_drag_target_line_ref.current = None
        # Leaving a line should also clear the red highlight.
        highlighted_error_line_ref.current = None
        # Keep this side-effect free to avoid disturbing active drag sessions.

    def _resolve_drag_source_control(e) -> ft.Draggable | None:
        """Resolve draggable source across Flet versions/events.

        In newer Flet builds, event payloads may provide either `src` or `src_id`.
        If resolution fails, drops become silent no-ops, so we defensively try both.
        """

        src_ctrl = getattr(e, "src", None)
        if src_ctrl is not None and hasattr(src_ctrl, "data"):
            return src_ctrl

        src_id = getattr(e, "src_id", None)
        if src_id is None:
            return None

        # Primary lookup: raw id as provided by event.
        try:
            src_ctrl = page.get_control(src_id)
            if src_ctrl is not None:
                return src_ctrl
        except Exception:
            pass

        # Fallback: try integer coercion for ids encoded as strings.
        try:
            src_ctrl = page.get_control(int(src_id))
            if src_ctrl is not None:
                return src_ctrl
        except Exception:
            pass

        return None

    def on_accept_pill_to_line(e: ft.DragTargetEvent, target_line_idx: int):
        """Handle drop-to-line append/move with validation and custom-pill rules.

        Traceability: REQ-UI-FUNC-003..006 and REQ-CORE-FUNC-004.
        """

        nonlocal expression_lines  # Ensure we're modifying the outer scope variable
        src_draggable = _resolve_drag_source_control(e)

        _mark_last_interacted_line(target_line_idx)

        active_drag_target_line_ref.current = None  # Reset highlight
        highlighted_error_line_ref.current = None

        if not src_draggable or not isinstance(src_draggable.data, dict):
            render_expression_lines_ui()  # Clear any visual artifacts from drag
            return

        drag_data = src_draggable.data  # This is the dict from Draggable's data
        # Make a copy to modify/add instance_id if needed
        pill_spec_to_add = drag_data.copy()

        source_type = drag_data.get("source")

        if source_type == "builder":
            original_line_idx = drag_data.get("original_line_idx")
            instance_id_to_move = drag_data.get("instance_id")

            if original_line_idx is not None and instance_id_to_move is not None:
                # Remove from original line
                line_to_remove_from = expression_lines[original_line_idx]
                pill_found_at_idx = -1
                for idx, p_spec in enumerate(line_to_remove_from):
                    if p_spec.get("instance_id") == instance_id_to_move:
                        pill_found_at_idx = idx
                        # IMPORTANT: use the latest pill state from the builder line
                        # (e.g., updated custom-number label), not the stale drag_data copy.
                        pill_spec_to_add = p_spec
                        break
                if pill_found_at_idx != -1:
                    # Remove the actual pill_spec that was stored (which is pill_spec_to_add here)
                    del expression_lines[original_line_idx][pill_found_at_idx]
                else:
                    print(
                        f"Error: Could not find pill with instance_id {instance_id_to_move} in line {original_line_idx}")

        elif source_type == "palette":
            # Pill from palette: always create a fresh instance for the builder.
            # This prevents palette/template state (like a TextField value) from leaking into the builder
            # and avoids surprising resets.
            pill_spec_to_add = dict(pill_spec_to_add)
            pill_spec_to_add['instance_id'] = f"{pill_spec_to_add['id']}-{_page_session_token()}-{sum(len(l) for l in expression_lines)}"
        else:
            print(f"Error: Unknown drag source type: {source_type}")
            render_expression_lines_ui()
            return  # Do not proceed if source is unknown

        # Validate and add to the target line (append)
        if 0 <= target_line_idx < len(expression_lines):
            if pill_spec_to_add.get("id") == "num-custom" and pill_spec_to_add.get("category") == "number":
                raw_label = str(pill_spec_to_add.get("label") or "").strip()

                # Bulk-number entry: strict single-space-separated values.
                if " " in raw_label:
                    tokens = _parse_custom_number_list_text(
                        raw_label, max_items=7)
                    if not tokens:
                        _show_rule_feedback(
                            "Invalid number list. Use numbers separated by exactly one space (max 7).")
                        highlighted_error_line_ref.current = target_line_idx
                        _refresh_builder_ui()
                        return

                    existing_line = list(expression_lines[target_line_idx])

                    list_labels = [p.get("label") for p in existing_line]
                    if "list" in list_labels:
                        list_idx = max(i for i, lbl in enumerate(
                            list_labels) if lbl == "list")
                        current_elements = max(
                            0, len(existing_line) - (list_idx + 1))
                        remaining_capacity = max(0, 7 - current_elements)
                        tokens = tokens[:remaining_capacity]

                    if not tokens:
                        _show_rule_feedback(
                            "This list is full (max 7 elements).")
                        highlighted_error_line_ref.current = target_line_idx
                        _refresh_builder_ui()
                        return

                    candidate_line = existing_line
                    bulk_triplet_insert = bool(
                        len(tokens) >= 3
                        and any(str(p.get("label") or "") == "range" for p in existing_line)
                    )
                    if bulk_triplet_insert:
                        start_v = _parse_non_negative_int_number_label(
                            tokens[0])
                        end_v = _parse_non_negative_int_number_label(tokens[1])
                        step_v = _parse_non_negative_int_number_label(
                            tokens[2])
                        if (start_v is not None) and (end_v is not None) and (step_v is not None) and step_v > 0:
                            if len(list(range(start_v, end_v, step_v))) > 7:
                                tokens = list(tokens)
                                tokens[1] = str(start_v + (7 * step_v))
                    for token in tokens:
                        new_pill = dict(pill_spec_to_add)
                        new_pill["label"] = token
                        new_pill["instance_id"] = f"{new_pill.get('id')}-{_page_session_token()}-{sum(len(l) for l in expression_lines)}"
                        candidate_line = candidate_line + [new_pill]

                    candidate_line = _autocorrect_beginner_mode_range_end(
                        candidate_line,
                        bulk_triplet_insert=bulk_triplet_insert,
                    )
                    candidate_program = list(expression_lines)
                    candidate_program[target_line_idx] = candidate_line
                    validation = _validate_program(candidate_program)
                    if not validation.ok:
                        _show_rule_feedback(validation.message)
                        highlighted_error_line_ref.current = target_line_idx
                        _refresh_builder_ui()
                        return

                    expression_lines[target_line_idx] = candidate_line
                    _refresh_builder_ui()
                    return

                # Single-number entry.
                # Allow placing an "empty" custom number as a placeholder; user must type a valid value later.
                if raw_label not in {"", "num"} and not _is_valid_custom_number_text(raw_label):
                    _show_rule_feedback(
                        "Invalid number. Use 1–3 digits, or a decimal like 12.3 (no trailing '.').")
                    highlighted_error_line_ref.current = target_line_idx
                    _refresh_builder_ui()
                    return
            if pill_spec_to_add.get("id") == "str-custom" and pill_spec_to_add.get("category") == "string":
                raw_label = str(pill_spec_to_add.get("label") or "")
                # Accept placeholder/empty; user can type later.
                if raw_label.strip() in {"", "text"}:
                    pill_spec_to_add["label"] = _quote_racket_string("")
                else:
                    raw_inner = _unquote_racket_string(raw_label)
                    if not _is_valid_custom_string_text(raw_inner):
                        _show_rule_feedback(
                            "String too long. Max 5 characters per pill.")
                        highlighted_error_line_ref.current = target_line_idx
                        _refresh_builder_ui()
                        return
                    pill_spec_to_add["label"] = _quote_racket_string(raw_inner)
            if pill_spec_to_add.get("id") == "var-custom" and pill_spec_to_add.get("category") == "variable":
                raw_label = str(pill_spec_to_add.get("label") or "").strip()
                # Allow placeholder/empty; user can type later.
                if raw_label in {"", "var"}:
                    # Keep a placeholder label so the pill remains visible/editable
                    # after insertion (matches num-custom behavior).
                    pill_spec_to_add["label"] = "var"
                elif not _is_valid_custom_variable_name(raw_label):
                    _show_rule_feedback(
                        "Invalid variable name. Use 1–5 chars: start with a letter; then letters/digits/hyphen.")
                    highlighted_error_line_ref.current = target_line_idx
                    _refresh_builder_ui()
                    return
            candidate_line = list(
                expression_lines[target_line_idx]) + [pill_spec_to_add]
            candidate_line = _autocorrect_beginner_mode_range_end(
                candidate_line, bulk_triplet_insert=False)
            candidate_program = list(expression_lines)
            candidate_program[target_line_idx] = candidate_line
            validation = _validate_program(candidate_program)
            if not validation.ok:
                _show_rule_feedback(validation.message)
                highlighted_error_line_ref.current = target_line_idx
                _refresh_builder_ui()
                return
            expression_lines[target_line_idx] = candidate_line
        else:
            print(
                f"Error: Target line index {target_line_idx} out of bounds during add.")
            # Fallback: add to first line if target is invalid
            if expression_lines:
                expression_lines[0].append(pill_spec_to_add)
            else:  # Should not happen, means expression_lines is empty
                expression_lines.append([pill_spec_to_add])

        _refresh_builder_ui()

    def on_will_accept_over_specific_pill(e: ft.DragWillAcceptEvent, target_line_idx: int, target_instance_id: str):
        try:
            e.accept = True
        except Exception:
            pass
        active_drag_target_pill_ref.current = target_instance_id
        active_drag_target_line_ref.current = target_line_idx
        _mark_last_interacted_line(target_line_idx)
        # Avoid full rerender while pointer hovers over drop targets.
        return True

    def on_leave_specific_pill_target(e: ft.DragTargetEvent):
        # Make sure we are leaving the one we thought we were over
        if active_drag_target_pill_ref.current == e.control.data.get("target_instance_id"):
            active_drag_target_pill_ref.current = None
            active_drag_target_line_ref.current = None
            # Keep hover-leave lightweight during drag.

    def on_accept_pill_onto_pill(e: ft.DragTargetEvent, target_line_idx: int, target_instance_id: str):
        """Handle drop-onto-pill insertion/reorder with insert validation.

        Traceability: REQ-UI-FUNC-003..006 and REQ-CORE-FUNC-004.
        """

        nonlocal expression_lines
        src_draggable = _resolve_drag_source_control(e)

        _mark_last_interacted_line(target_line_idx)

        active_drag_target_pill_ref.current = None  # Reset pill highlight
        # Also reset line highlight as drop is handled
        active_drag_target_line_ref.current = None
        highlighted_error_line_ref.current = None

        if not src_draggable or not isinstance(src_draggable.data, dict):
            _refresh_builder_ui()
            return

        drag_data = src_draggable.data
        pill_spec_to_insert = drag_data.copy()
        source_type = drag_data.get("source")

        removed_from: tuple[int, int] | None = None

        # Remove from original position if it's a builder pill
        if source_type == "builder":
            original_line_idx = drag_data.get("original_line_idx")
            instance_id_to_move = drag_data.get("instance_id")
            if original_line_idx is not None and instance_id_to_move is not None:
                line_to_remove_from = expression_lines[original_line_idx]
                pill_found_at_idx = -1
                for idx, p_spec in enumerate(line_to_remove_from):
                    if p_spec.get("instance_id") == instance_id_to_move:
                        pill_found_at_idx = idx
                        # Use the latest pill state from the builder (e.g., edited number text).
                        pill_spec_to_insert = p_spec
                        break
                if pill_found_at_idx != -1:
                    del expression_lines[original_line_idx][pill_found_at_idx]
                    removed_from = (original_line_idx, pill_found_at_idx)
                else:
                    print(
                        f"Error: Pill to move (id: {instance_id_to_move}) not found in original line {original_line_idx}.")
                    _refresh_builder_ui()
                    return
        elif source_type == "palette":
            pill_spec_to_insert = dict(pill_spec_to_insert)
            pill_spec_to_insert['instance_id'] = f"{pill_spec_to_insert['id']}-{_page_session_token()}-{sum(len(l) for l in expression_lines)}"
        else:
            print(f"Error: Unknown drag source: {source_type}")
            _refresh_builder_ui()
            return

        # Find insertion point in target line
        if 0 <= target_line_idx < len(expression_lines):
            target_line = expression_lines[target_line_idx]
            insertion_idx = -1
            for idx, p_spec in enumerate(target_line):
                if p_spec.get("instance_id") == target_instance_id:
                    insertion_idx = idx
                    break

            if insertion_idx != -1:
                # Validate the candidate line (enables safe mid-line insertion / reorder)
                from racket_list.rules import validate_insert_at

                if pill_spec_to_insert.get("id") == "num-custom" and pill_spec_to_insert.get("category") == "number":
                    raw_label = str(pill_spec_to_insert.get(
                        "label") or "").strip()

                    # Bulk-number entry: strict single-space-separated values.
                    if " " in raw_label:
                        tokens = _parse_custom_number_list_text(
                            raw_label, max_items=7)
                        if not tokens:
                            _show_rule_feedback(
                                "Invalid number list. Use numbers separated by exactly one space (max 7).")
                            if removed_from is not None:
                                src_line_idx, src_idx = removed_from
                                if 0 <= src_line_idx < len(expression_lines):
                                    expression_lines[src_line_idx].insert(
                                        src_idx, pill_spec_to_insert)
                            _refresh_builder_ui()
                            return

                        existing_line = list(expression_lines[target_line_idx])
                        list_labels = [p.get("label") for p in existing_line]
                        if "list" in list_labels:
                            list_idx = max(i for i, lbl in enumerate(
                                list_labels) if lbl == "list")
                            current_elements = max(
                                0, len(existing_line) - (list_idx + 1))
                            remaining_capacity = max(0, 7 - current_elements)
                            tokens = tokens[:remaining_capacity]

                        if not tokens:
                            _show_rule_feedback(
                                "This list is full (max 7 elements).")
                            if removed_from is not None:
                                src_line_idx, src_idx = removed_from
                                if 0 <= src_line_idx < len(expression_lines):
                                    expression_lines[src_line_idx].insert(
                                        src_idx, pill_spec_to_insert)
                            _refresh_builder_ui()
                            return

                        candidate_line = list(existing_line)
                        for token in tokens:
                            new_pill = dict(pill_spec_to_insert)
                            new_pill["label"] = token
                            new_pill["instance_id"] = f"{new_pill.get('id')}-{_page_session_token()}-{sum(len(l) for l in expression_lines)}"

                            validation = validate_insert_at(
                                candidate_line, new_pill, insertion_idx)
                            if not validation.ok:
                                _show_rule_feedback(validation.message)
                                if removed_from is not None:
                                    src_line_idx, src_idx = removed_from
                                    if 0 <= src_line_idx < len(expression_lines):
                                        expression_lines[src_line_idx].insert(
                                            src_idx, pill_spec_to_insert)
                                _refresh_builder_ui()
                                return

                            candidate_target_line = list(candidate_line)
                            candidate_target_line.insert(
                                insertion_idx, new_pill)
                            candidate_target_line = _autocorrect_beginner_mode_range_end(
                                candidate_target_line,
                                bulk_triplet_insert=False,
                            )

                            candidate_program = list(expression_lines)
                            candidate_program[target_line_idx] = candidate_target_line
                            prog_validation = _validate_program(
                                candidate_program)
                            if not prog_validation.ok:
                                _show_rule_feedback(prog_validation.message)
                                if removed_from is not None:
                                    src_line_idx, src_idx = removed_from
                                    if 0 <= src_line_idx < len(expression_lines):
                                        expression_lines[src_line_idx].insert(
                                            src_idx, pill_spec_to_insert)
                                _refresh_builder_ui()
                                return

                            candidate_line = candidate_target_line
                            insertion_idx += 1

                        expression_lines[target_line_idx] = candidate_line
                        _refresh_builder_ui()
                        return

                    # Single-number entry.
                    # Allow placing an "empty" custom number as a placeholder; user must type a valid value later.
                    if raw_label not in {"", "num"} and not _is_valid_custom_number_text(raw_label):
                        _show_rule_feedback(
                            "Invalid number. Use 1–3 digits, or a decimal like 12.3 (no trailing '.').")
                        if removed_from is not None:
                            src_line_idx, src_idx = removed_from
                            if 0 <= src_line_idx < len(expression_lines):
                                expression_lines[src_line_idx].insert(
                                    src_idx, pill_spec_to_insert)
                            _refresh_builder_ui()
                        return

                if pill_spec_to_insert.get("id") == "str-custom" and pill_spec_to_insert.get("category") == "string":
                    raw_label = str(pill_spec_to_insert.get("label") or "")
                    if raw_label.strip() in {"", "text"}:
                        pill_spec_to_insert["label"] = _quote_racket_string("")
                    else:
                        raw_inner = _unquote_racket_string(raw_label)
                        if not _is_valid_custom_string_text(raw_inner):
                            _show_rule_feedback(
                                "String too long. Max 5 characters per pill.")
                            if removed_from is not None:
                                src_line_idx, src_idx = removed_from
                                if 0 <= src_line_idx < len(expression_lines):
                                    expression_lines[src_line_idx].insert(
                                        src_idx, pill_spec_to_insert)
                                _refresh_builder_ui()
                            return
                        pill_spec_to_insert["label"] = _quote_racket_string(
                            raw_inner)

                if pill_spec_to_insert.get("id") == "var-custom" and pill_spec_to_insert.get("category") == "variable":
                    raw_label = str(pill_spec_to_insert.get(
                        "label") or "").strip()
                    # Allow placeholder/empty; keep a visible/editable placeholder label.
                    if raw_label in {"", "var"}:
                        pill_spec_to_insert["label"] = "var"
                    elif not _is_valid_custom_variable_name(raw_label):
                        _show_rule_feedback(
                            "Invalid variable name. Use 1–5 chars: start with a letter; then letters/digits/hyphen.")
                        if removed_from is not None:
                            src_line_idx, src_idx = removed_from
                            if 0 <= src_line_idx < len(expression_lines):
                                expression_lines[src_line_idx].insert(
                                    src_idx, pill_spec_to_insert)
                        _refresh_builder_ui()
                        return

                validation = validate_insert_at(
                    target_line, pill_spec_to_insert, insertion_idx)
                if not validation.ok:
                    _show_rule_feedback(validation.message)
                    highlighted_error_line_ref.current = target_line_idx
                    # Undo delete when dragging from builder
                    if removed_from is not None:
                        src_line_idx, src_idx = removed_from
                        if 0 <= src_line_idx < len(expression_lines):
                            expression_lines[src_line_idx].insert(
                                src_idx, pill_spec_to_insert)
                    _refresh_builder_ui()
                    return

                # Program-level validation (cross-line variable scoping)
                candidate_program = list(expression_lines)
                candidate_target_line = list(target_line)
                candidate_target_line.insert(
                    insertion_idx, pill_spec_to_insert)
                candidate_target_line = _autocorrect_beginner_mode_range_end(
                    candidate_target_line,
                    bulk_triplet_insert=False,
                )
                candidate_program[target_line_idx] = candidate_target_line
                prog_validation = _validate_program(candidate_program)
                if not prog_validation.ok:
                    _show_rule_feedback(prog_validation.message)
                    highlighted_error_line_ref.current = target_line_idx
                    if removed_from is not None:
                        src_line_idx, src_idx = removed_from
                        if 0 <= src_line_idx < len(expression_lines):
                            expression_lines[src_line_idx].insert(
                                src_idx, pill_spec_to_insert)
                    _refresh_builder_ui()
                    return

                # Correction for same-line drag:
                # the insertion index was computed after removal (if any), so it's valid.
                expression_lines[target_line_idx] = candidate_target_line
            else:
                # Fallback: if target pill somehow not found, append to line
                print(
                    f"Warning: Target pill (id: {target_instance_id}) for insertion not found in line {target_line_idx}. Appending instead.")
                target_line.append(pill_spec_to_insert)
        else:
            print(
                f"Error: Target line index {target_line_idx} for insertion out of bounds.")
            # Fallback: try adding to the first line if expression_lines exists
            if expression_lines:
                expression_lines[0].append(pill_spec_to_insert)
            else:  # Should not happen
                expression_lines.append([pill_spec_to_insert])

        _refresh_builder_ui()

    _refresh_builder_ui()

    # === 10) Syntax and Evaluation Pipeline ===
    # Local syntax checks, OneCompiler calls, and status formatting.

    # --- UI Layout ---
    # Old builder_highlight and highlight_builder are removed. Line highlighting is handled by active_drag_target_line_ref.

    # --- Check Syntax Functionality ---

    def check_syntax_action_local(code: str) -> dict:
        """
        Performs local syntax checks (e.g., parenthesis balancing).
        Returns a dict: {"isValid": bool, "message": str, "errorLineIndex": int | None, "simulatedEvaluation": None}
        """
        lines = code.split('\n')
        paren_balance = 0
        error_line = -1

        for i, line_text in enumerate(lines):
            for char_idx, char in enumerate(line_text):
                if char == '(':
                    paren_balance += 1
                elif char == ')':
                    paren_balance -= 1
                if paren_balance < 0:
                    error_line = i
                    return {
                        "isValid": False,
                        "message": f"Syntax Error: Unmatched closing parenthesis on line {i + 1}.",
                        "errorLineIndex": i,
                        "simulatedEvaluation": None
                    }
            if error_line != -1:  # Error found within a line, no need to check further lines for this type of error
                break

        if paren_balance > 0:
            # Try to find the last line with an opening parenthesis for a better error message
            last_open_paren_line = -1
            for i in range(len(lines) - 1, -1, -1):
                if '(' in lines[i]:
                    last_open_paren_line = i
                    break
            return {
                "isValid": False,
                "message": f"Syntax Error: Unmatched opening parenthesis, possibly around line {last_open_paren_line + 1 if last_open_paren_line != -1 else len(lines)}.",
                "errorLineIndex": last_open_paren_line if last_open_paren_line != -1 else len(lines) - 1,
                "simulatedEvaluation": None
            }

        # Add more local checks here if desired (e.g., simple token validation, define structure)
        # For now, only parenthesis balancing.

        return {"isValid": True, "message": "Local checks passed.", "errorLineIndex": None, "simulatedEvaluation": None}

    # Pure helper imports used by code generation, OneCompiler transport, and trace mapping.
    # Keeping imports local to main() makes ownership and wiring explicit in one place.

    # Import Phase 0 pure helpers
    from racket_list.core import (
        generate_racket_code_for_line,
        generate_racket_code,
        select_onecompiler_web_target as _select_onecompiler_web_target,
        extract_error_line_index as _extract_error_line_index,
        beautify_stdout as _beautify_stdout,
        simplify_error_output as _simplify_error_output,
        format_onecompiler_for_display as _format_onecompiler_for_display_pure,
        generate_traced_racket_source,
        parse_trace_stdout,
        env_truthy as _env_truthy,
        build_onecompiler_payload as _build_onecompiler_payload_pure,
        build_onecompiler_standard_source as _build_onecompiler_standard_source,
        parse_onecompiler_response_data as _parse_onecompiler_response_data,
        onecompiler_http_status_result as _onecompiler_http_status_result,
        onecompiler_processing_error_result as _onecompiler_processing_error_result,
        onecompiler_http_exception_result as _onecompiler_http_exception_result,
        onecompiler_url_error_result as _onecompiler_url_error_result,
        onecompiler_timeout_result as _onecompiler_timeout_result,
        onecompiler_web_fetch_error_result as _onecompiler_web_fetch_error_result,
        build_onecompiler_http_request as _build_onecompiler_http_request,
    )
    from racket_list.run_trace_adapter import bundles_to_legacy_steps

    from racket_list.messages import (
        ONECOMPILER_NO_OUTPUT_SENTINEL,
        RUN_MODE_NEEDS_RESULT_AND_LIST,
    )

    from racket_list.run_mode import (
        build_animation_steps,
        bundle_animation_steps,
        can_enter_run_mode,
        create_sequence_state,
        evaluation_has_result_text,
        reset_sequence_playback_flags,
        resolve_play_start_index,
        result_looks_list_like,
    )

    # === 11) OneCompiler Transport Diagnostics ===
    # Optional response logging and display-format adapters for debugging support.
    # Contract note: payload generation/parsing lives in `racket_list.core`; this
    # module only composes runtime config + transport wiring around that contract.

    # --- OneCompiler logging & output formatting helpers ---
    import os as _os

    # Logging disabled by default; enable by setting LOG_ONECOMPILER=1 in .env
    OC_LOGGING_ENABLED = _env_truthy("LOG_ONECOMPILER", "0")

    def _log_onecompiler_response(payload_dict: dict, response_obj: dict | str | None, note: str | None = None):
        """Append payload and response as separate JSON lines to storage/temp/onecompiler_responses.log.

        Format (two lines per call):
        {"ts": ..., "note": ..., "kind": "payload", "payload_language": ..., "files": [...], "payload": {...}}
        {"ts": ..., "note": ..., "kind": "response", "payload_language": ..., "files": [...], "response": {...}}

        Best-effort; any exceptions are swallowed. Includes the full payload for diagnostics.

        Traceability: REQ-CORE-FUNC-001..003 and REQ-CORE-POL-002.
        """
        if not OC_LOGGING_ENABLED:
            return
        try:
            # Lazy imports to avoid top-level changes
            import json as _json
            import datetime as _dt
            from pathlib import Path as _Path

            cid = "".join(random.choice(string.digits) for _ in range(3))

            log_dir = _Path(__file__).resolve().parents[1] / "storage" / "temp"
            log_dir.mkdir(parents=True, exist_ok=True)
            ts = _dt.datetime.now().isoformat(timespec="seconds")
            base = {
                "ts": ts,
                "note": note,
                "cid": cid,
                "payload_language": (payload_dict or {}).get("properties", {}).get("language"),
                "files": [f.get("name") for f in (payload_dict or {}).get("properties", {}).get("files", [])],
            }
            payload_line = dict(base)
            payload_line["kind"] = "payload"
            payload_line["payload"] = payload_dict

            response_line = dict(base)
            response_line["kind"] = "response"
            response_line["response"] = response_obj

            with (log_dir / "onecompiler_responses.log").open("a", encoding="utf-8") as f:
                f.write(_json.dumps(payload_line, ensure_ascii=False) + "\n")
                f.write(_json.dumps(response_line, ensure_ascii=False) + "\n")
        except Exception as ex:
            _log_ui(f"_log_onecompiler_response failed: {ex}")

    def _format_onecompiler_for_display(result_dict: dict) -> tuple[str, str, str]:
        """Map pure display formatting output to Flet color values.

        Traceability: REQ-UI-FUNC-016..019.
        """

        status, details, color_key = _format_onecompiler_for_display_pure(
            result_dict)
        ui_color = ft.Colors.GREEN_700 if color_key == "green" else ft.Colors.RED_ACCENT_700
        return status, details, ui_color

    _TRACE_BUILTINS = {
        "even?",
        "odd?",
        "empty?",
        "range",
        "filter",
        "map",
        "sort",
        "take",
        "foldl",
        "foldr",
        "cons",
        "first",
        "rest",
        "list",
        "display",
    }

    def _random_onecompiler_id(length: int = 9) -> str:
        """Generate a short random request id for trace-run OneCompiler sessions.

        Traceability: REQ-CORE-FUNC-010.
        """

        alphabet = string.ascii_letters + string.digits
        return "".join(random.choice(alphabet) for _ in range(max(1, length)))

    def _build_onecompiler_payload(content: str, *, custom_id: str | None = None) -> dict:
        """Build app-level OneCompiler payload using core contract helpers.

        Uses static id for standard checks and random id for trace mode when
        `custom_id` is provided by the caller.

        Traceability: REQ-CORE-FUNC-001 and REQ-CORE-FUNC-003.
        """

        identifier = custom_id or _onecompiler_static_id()
        return _build_onecompiler_payload_pure(content, identifier)

    def _parse_onecompiler_data(data: dict, *, parse_trace: bool = False) -> dict:
        """Normalize raw OneCompiler JSON into the app result envelope.

        Traceability: REQ-CORE-FUNC-003 and REQ-CORE-FUNC-010.
        """

        return _parse_onecompiler_response_data(
            data,
            parse_trace=parse_trace,
            no_output_sentinel=ONECOMPILER_NO_OUTPUT_SENTINEL,
        )

    def _post_onecompiler_payload(payload: dict, *, parse_trace: bool = False) -> dict:
        """Send OneCompiler HTTP request in desktop/runtime thread-safe path.

        Traceability: REQ-CORE-FUNC-001..003 and REQ-CORE-POL-002.
        """

        api_url = _onecompiler_api_url()
        timeout_sec = _onecompiler_timeout_sec()
        req, _ = _build_onecompiler_http_request(api_url, payload)
        try:
            with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
                status = resp.getcode()
                body = resp.read()
                if status < 200 or status >= 300:
                    try:
                        text = body.decode("utf-8", errors="replace")
                    except Exception as ex:
                        _log_ui(f"OneCompiler decode failed: {ex}")
                        text = ""
                    return _onecompiler_http_status_result(status, text)
                try:
                    data = json.loads(body.decode("utf-8", errors="replace"))
                except Exception as e:
                    return _onecompiler_processing_error_result(e)

                _log_onecompiler_response(
                    payload, data, note="HTTP 2xx (trace)" if parse_trace else "HTTP 2xx")
                return _parse_onecompiler_data(data, parse_trace=parse_trace)
        except urllib.error.HTTPError as e:
            body = None
            try:
                body = e.read().decode("utf-8", errors="replace")
            except Exception as ex:
                _log_ui(f"OneCompiler HTTPError body decode failed: {ex}")
                body = None
            _log_onecompiler_response(payload, {"http_error": getattr(
                e, "code", None), "reason": getattr(e, "reason", None), "body": body}, note="HTTPError")
            return _onecompiler_http_exception_result(getattr(e, "code", None), str(getattr(e, "reason", "")), body)
        except urllib.error.URLError as e:
            _log_onecompiler_response(payload, {"url_error": str(
                getattr(e, "reason", e))}, note="URLError")
            return _onecompiler_url_error_result(str(getattr(e, "reason", e)))
        except Exception as e:
            _log_onecompiler_response(
                payload, {"unexpected": str(e)}, note="Exception")
            return _onecompiler_url_error_result(f"Unexpected Error: {e}")

    async def _post_onecompiler_payload_web(payload: dict, *, parse_trace: bool = False) -> dict:
        """Execute OneCompiler POST via browser fetch with web-safe fallbacks.

        Behavior:
        - Uses pyodide `pyfetch` when available.
        - Falls back to stdlib transport when pyfetch import is unavailable.
        - Applies proxy/direct target selection and standardized error mapping.

        Traceability: REQ-CORE-FUNC-001..003 and REQ-CORE-POL-002.
        """

        try:
            pyodide_http = importlib.import_module("pyodide.http")
            pyfetch = getattr(pyodide_http, "pyfetch", None)
            if pyfetch is None:
                raise RuntimeError("pyodide.http.pyfetch is unavailable")
        except Exception as e:
            _log_onecompiler_response(payload, {"pyfetch_import_error": str(
                e)}, note="Web import error; falling back to stdlib")
            return await asyncio.to_thread(_post_onecompiler_payload, payload, parse_trace=parse_trace)

        # Browser fetch forbids setting User-Agent manually; the browser provides it.
        headers = {
            "Content-Type": "application/json",
            "Accept": "*/*",
        }

        def _browser_hostname() -> str:
            try:
                from js import window  # type: ignore

                host = str(getattr(getattr(window, "location", None),
                           "hostname", "") or "").strip().lower()
                if ":" in host:
                    host = host.split(":", 1)[0]
                return host
            except Exception:
                return ""

        timeout_sec = _onecompiler_timeout_sec()
        api_url = _onecompiler_api_url()
        proxy_url = _onecompiler_web_proxy_url()
        origin_host = _browser_hostname()
        web_target_url = _select_onecompiler_web_target(
            api_url, proxy_url, origin_host)
        using_proxy = bool(
            proxy_url) and web_target_url.strip() == proxy_url.strip()

        try:
            response = await asyncio.wait_for(
                pyfetch(
                    web_target_url,
                    method="POST",
                    headers=headers,
                    body=json.dumps(payload),
                ),
                timeout=timeout_sec,
            )
            status = int(getattr(response, "status", 0) or 0)
            body_text = await response.string()
        except asyncio.TimeoutError:
            _log_onecompiler_response(
                payload, {"timeout": timeout_sec, "url": web_target_url}, note="Web timeout")
            return _onecompiler_timeout_result(timeout_sec)
        except Exception as e:
            err_text = str(e)
            _log_onecompiler_response(payload, {
                                      "web_fetch_error": err_text, "url": web_target_url}, note="Web fetch error")
            return _onecompiler_web_fetch_error_result(err_text, using_proxy=using_proxy)

        if status < 200 or status >= 300:
            _log_onecompiler_response(payload, {
                                      "http_error": status, "body": body_text, "url": web_target_url}, note="Web HTTP error")
            if status == 403 and "1010" in str(body_text or ""):
                return {
                    "isValid": False,
                    "message": "OneCompiler blocked the request (Cloudflare 1010). Try another network or VPN.",
                    "simulatedEvaluation": body_text,
                    "errorLineIndex": None,
                }
            if status == 403:
                return {
                    "isValid": False,
                    "message": (
                        "OneCompiler request blocked in web mode (HTTP 403). "
                        "If this is a static web build, configure ONECOMPILER_WEB_PROXY_URL "
                        "to a CORS-enabled proxy endpoint."
                    ),
                    "simulatedEvaluation": body_text,
                    "errorLineIndex": None,
                }
            return {
                **_onecompiler_http_status_result(status, body_text),
            }

        try:
            data = json.loads(body_text or "{}")
        except Exception as e:
            return _onecompiler_processing_error_result(e)

        _log_onecompiler_response(
            payload, data, note="Web HTTP 2xx (trace)" if parse_trace else "Web HTTP 2xx")
        return _parse_onecompiler_data(data, parse_trace=parse_trace)

    def _call_onecompiler_sync(code: str) -> dict:
        """Blocking HTTP call to OneCompiler API using stdlib. Returns the unified dict.
        Returns: {"isValid": bool, "message": str, "simulatedEvaluation": str | None, "errorLineIndex": int | None}

        Traceability: REQ-CORE-FUNC-001..003 and REQ-CORE-POL-002.
        """

        content = _build_onecompiler_standard_source(code)
        payload = _build_onecompiler_payload(content)
        return _post_onecompiler_payload(payload, parse_trace=False)

    def _call_onecompiler_trace_sync(program_lines: list[list[dict]]) -> dict:
        """Blocking trace-enabled call that returns normalized trace metadata.

        Traceability: REQ-CORE-FUNC-010 and REQ-CORE-POL-002.
        """

        traced = generate_traced_racket_source(
            program_lines,
            wrapper_prefix="rl-",
            traced_builtins=_TRACE_BUILTINS,
        )
        payload = _build_onecompiler_payload(
            traced["source"], custom_id=_random_onecompiler_id())
        result = _post_onecompiler_payload(payload, parse_trace=True)
        result["trace_meta"] = {
            "wrappers": sorted(traced.get("wrappers") or []),
            "user_functions": sorted(traced.get("user_functions") or []),
        }
        return result

    async def check_syntax_action_onecompiler(code: str) -> dict:
        """
        Calls OneCompiler API to check/evaluate Racket code using a background thread.
        Returns: {"isValid": bool, "message": str, "simulatedEvaluation": str | None, "errorLineIndex": int | None}

        Traceability: REQ-CORE-FUNC-001..003.
        """
        if bool(getattr(page, "web", False)) and _is_pyodide_runtime():
            content = _build_onecompiler_standard_source(code)
            payload = _build_onecompiler_payload(content)
            return await _post_onecompiler_payload_web(payload, parse_trace=False)
        return await asyncio.to_thread(_call_onecompiler_sync, code)

    async def check_syntax_action_onecompiler_trace(program_lines: list[list[dict]]) -> dict:
        """Trace-enabled OneCompiler call (backend-only).

        Traceability: REQ-UI-FUNC-029/030 and REQ-CORE-FUNC-010.
        """

        if bool(getattr(page, "web", False)) and _is_pyodide_runtime():
            traced = generate_traced_racket_source(
                program_lines,
                wrapper_prefix="rl-",
                traced_builtins=_TRACE_BUILTINS,
            )
            payload = _build_onecompiler_payload(
                traced["source"], custom_id=_random_onecompiler_id())
            result = await _post_onecompiler_payload_web(payload, parse_trace=True)
            result["trace_meta"] = {
                "wrappers": sorted(traced.get("wrappers") or []),
                "user_functions": sorted(traced.get("user_functions") or []),
            }
            return result

        return await asyncio.to_thread(_call_onecompiler_trace_sync, program_lines)

    # === 12) Evaluation/Status Presentation State ===
    # Shared message state survives Edit/Run rebuilds and keeps user feedback stable.

    # --- Evaluation/Status display helpers (REQ-UI-EVAL-01) ---
    _EVAL_TEXT_SIZE = 14
    _EVAL_COLOR_INFO = ft.Colors.AMBER_800
    _EVAL_COLOR_SUCCESS = ft.Colors.GREEN_ACCENT_700
    _EVAL_COLOR_ERROR = "#a61c2c"
    _EVAL_COLOR_WARNING = ft.Colors.AMBER_800

    # Persist Evaluation/Status content across Edit/Run mode rebuilds.
    eval_display_state = {
        "text": "",
        "level": "info",
    }

    def _eval_style(level: str) -> tuple[str, str]:
        icon_name = ft.Icons.INFO_OUTLINE
        color = _EVAL_COLOR_INFO
        if level == "success":
            icon_name = ft.Icons.CHECK_CIRCLE_OUTLINED
            color = _EVAL_COLOR_SUCCESS
        elif level == "error":
            icon_name = ft.Icons.ERROR_OUTLINE
            color = _EVAL_COLOR_ERROR
        elif level == "warning":
            icon_name = ft.Icons.WARNING_AMBER_OUTLINED
            color = _EVAL_COLOR_WARNING
        return icon_name, color

    def _set_eval_display(text: str, *, level: str = "info") -> None:
        """Centralizes Evaluation/Status styling (icon, contrast, size, visibility)."""
        msg = str(text or "")

        eval_display_state["text"] = msg
        eval_display_state["level"] = str(level or "info")

        icon_name, color = _eval_style(level)

        if hasattr(page, "eval_result_text") and page.eval_result_text is not None:
            page.eval_result_text.value = msg
            page.eval_result_text.color = color
            page.eval_result_text.size = _EVAL_TEXT_SIZE
            page.eval_result_text.visible = bool(msg)

        if hasattr(page, "eval_result_icon") and page.eval_result_icon is not None:
            page.eval_result_icon.name = icon_name
            page.eval_result_icon.color = color
            page.eval_result_icon.visible = bool(msg)

        if hasattr(page, "eval_result_scroll_ctrl") and page.eval_result_scroll_ctrl is not None:
            page.eval_result_scroll_ctrl.visible = bool(msg)
            try:
                page.eval_result_scroll_ctrl.update()
            except Exception as ex:
                _log_ui(
                    f"_set_eval_display: eval_result_scroll_ctrl.update failed: {ex}")

        if hasattr(page, "eval_result_text") and page.eval_result_text is not None:
            try:
                page.eval_result_text.update()
            except Exception as ex:
                _log_ui(
                    f"_set_eval_display: eval_result_text.update failed: {ex}")

        if hasattr(page, "eval_result_icon") and page.eval_result_icon is not None:
            try:
                page.eval_result_icon.update()
            except Exception as ex:
                _log_ui(
                    f"_set_eval_display: eval_result_icon.update failed: {ex}")

    # === 13) Run-Mode Sequence Engine State and Controls ===
    # Stores render lifecycle, pause/play semantics, and sequence navigation state.

    # --- Run mode animation state ---
    _RUN_WRAPPER_PREFIX = "rl-"

    # Peer-style animation controls container
    animation_controls: dict = create_sequence_state()

    def _invalidate_sequence_render() -> int:
        nxt = int(animation_controls.get("render_epoch", 0) or 0) + 1
        animation_controls["render_epoch"] = nxt
        reset_sequence_playback_flags(animation_controls)
        return nxt

    async def _signal_event_end_auto_pause(completed_event: bool) -> None:
        if not completed_event or page_mode.get("mode") != "run":
            return
        # Event completed: force idle playback state so the play button resets.
        animation_controls["playing"] = False
        animation_controls["paused"] = False
        animation_controls["paused_at_event_end"] = True
        _sync_sequence_overlay_ui()
        try:
            await _pulse_play_auto_pause()
        except Exception as ex:
            _log_ui(f"_pulse_play_auto_pause failed: {ex}")

    async def _pulse_play_auto_pause() -> None:
        glow = getattr(page, "run_seq_play_glow", None)
        if glow is None:
            return
        token = int(animation_controls.get("auto_pause_pulse", 0) or 0) + 1
        animation_controls["auto_pause_pulse"] = token
        for pulse_idx in range(3):
            glow.opacity = 1.0
            if getattr(glow, "page", None) is not None:
                try:
                    glow.update()
                except Exception:
                    pass
            await asyncio.sleep(0.26)
            if int(animation_controls.get("auto_pause_pulse", 0) or 0) != token:
                return

            glow.opacity = 0.0
            if getattr(glow, "page", None) is not None:
                try:
                    glow.update()
                except Exception:
                    pass

            # Keep feedback noticeable but not intrusive: three short pulses total.
            if pulse_idx < 2:
                await asyncio.sleep(0.24)
                if int(animation_controls.get("auto_pause_pulse", 0) or 0) != token:
                    return

    def _sync_sequence_overlay_ui() -> None:
        def _safe_control_update(ctrl, label: str) -> None:
            # Sequence overlay controls are created before they are mounted.
            # Updating pre-mount controls raises in Flet, so only update mounted ones.
            if ctrl is None:
                return
            try:
                mounted_page = ctrl.page
            except Exception:
                # Some Flet controls raise before being attached to a page.
                return
            if mounted_page is None:
                return
            try:
                ctrl.update()
            except Exception as ex:
                _log_ui(
                    f"_sync_sequence_overlay_ui: {label}.update failed: {ex}")

        total = len(animation_controls.get("steps") or [])
        idx = int(animation_controls.get("current_idx") or 0)
        if total > 0:
            idx = max(0, min(idx, total - 1))

        progress_panel = getattr(page, "run_seq_progress_panel", None)
        progress_bar = getattr(page, "run_seq_progress_bar", None)
        progress_text = getattr(page, "run_seq_progress_text", None)
        play_btn = getattr(page, "run_seq_play_button", None)
        back_btn = getattr(page, "run_seq_back_button", None)
        next_btn = getattr(page, "run_seq_next_button", None)

        multi_sequence = total > 1
        if progress_panel is not None:
            progress_panel.visible = multi_sequence
            _safe_control_update(progress_panel, "progress_panel")

        if progress_bar is not None:
            progress_bar.value = ((idx + 1) / total) if total else 0.0
            _safe_control_update(progress_bar, "progress_bar")

        if progress_text is not None:
            progress_text.value = f"{idx + 1}/{total}" if multi_sequence else ""
            _safe_control_update(progress_text, "progress_text")

        playing = bool(animation_controls.get("playing"))
        rendering = bool(animation_controls.get("rendering"))
        paused = bool(animation_controls.get("paused"))
        active_run = rendering and (not paused)
        if play_btn is not None:
            play_btn.icon = ft.Icons.PAUSE_CIRCLE_FILLED if (
                playing or active_run) else ft.Icons.PLAY_CIRCLE_FILL
            play_btn.tooltip = "Pause" if (playing or active_run) else "Play"
            play_btn.disabled = False if total else True
            _safe_control_update(play_btn, "play_btn")

        nav_enabled = bool(total) and total > 1 and (
            not playing) and ((not rendering) or paused)
        if back_btn is not None:
            back_btn.disabled = (not nav_enabled) or idx <= 0
            back_btn.icon_color = ft.Colors.WHITE if (
                nav_enabled and idx > 0) else ft.Colors.BLUE_GREY_400
            _safe_control_update(back_btn, "back_btn")

        if next_btn is not None:
            next_btn.disabled = (not nav_enabled) or idx >= (total - 1)
            next_btn.icon_color = ft.Colors.WHITE if (
                nav_enabled and idx < (total - 1)) else ft.Colors.BLUE_GREY_400
            _safe_control_update(next_btn, "next_btn")

    async def _run_blocking_with_runtime_fallback(func, *args):
        """Run blocking work in a thread when supported, otherwise inline.

        Static web builds run in Pyodide where thread pools may be unavailable.
        In that runtime we execute inline to keep play/render controls functional.
        """

        try:
            return await asyncio.to_thread(func, *args)
        except RuntimeError as ex:
            if "thread" not in str(ex).lower():
                raise
            if bool(getattr(page, "web", False)):
                # Never run long blocking loops inline on web runtimes.
                raise
            return func(*args)
        except NotImplementedError:
            if bool(getattr(page, "web", False)):
                # Never run long blocking loops inline on web runtimes.
                raise
            return func(*args)

    async def _run_visual_simulation_web_cooperative(*, preview_only: bool = False) -> bool:
        """Web-safe sequence rendering that keeps the event loop responsive.

        Pyodide runs on a single thread, so blocking sleeps can prevent pause
        button clicks from being processed. This renderer uses cooperative
        asyncio sleeps and polls `animation_controls["paused"]` continuously.
        """

        start_epoch = int(animation_controls.get("render_epoch", 0) or 0)

        def _should_cancel() -> bool:
            if page_mode.get("mode") != "run":
                return True
            now_epoch = int(animation_controls.get("render_epoch", 0) or 0)
            return now_epoch != start_epoch

        async def _sleep_cooperative(seconds: float) -> None:
            remaining = max(0.0, float(seconds))
            while remaining > 0.0:
                if _should_cancel():
                    raise RuntimeError("__render_cancelled__")
                while bool(animation_controls.get("paused")):
                    if _should_cancel():
                        raise RuntimeError("__render_cancelled__")
                    await asyncio.sleep(0.03)
                chunk = 0.03 if remaining > 0.03 else remaining
                await asyncio.sleep(chunk)
                remaining -= chunk
            if _should_cancel():
                raise RuntimeError("__render_cancelled__")

        def _as_text(value) -> str:
            if value is None:
                return ""
            return str(value)

        def _render_text_frame(title: str, detail: str = "") -> None:
            container = animation_controls.get("container")
            if container is None:
                return
            controls = [
                ft.Text(title, size=28, weight="bold", color=ft.Colors.WHITE),
            ]
            if detail:
                controls.append(ft.Container(height=10))
                controls.append(
                    ft.Text(detail, size=18, color=ft.Colors.WHITE70, selectable=True))
            container.content = ft.Container(
                content=ft.Column(
                    controls,
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                alignment=ft.Alignment(0, 0),
                expand=True,
            )
            try:
                page.update()
            except Exception as ex:
                _log_ui(
                    f"_run_visual_simulation_web_cooperative update failed: {ex}")

        steps = animation_controls.get("steps") or []
        if not steps:
            result_text = _as_text(
                animation_controls.get("result_text")).strip()
            _render_text_frame(
                "Evaluation Result",
                result_text or "No animation steps available for this expression.",
            )
            return True

        try:
            idx = int(animation_controls.get("current_idx") or 0)
        except Exception:
            idx = 0
        idx = max(0, min(idx, len(steps) - 1))
        step = steps[idx]

        step_type = _as_text(step.get("type") or "unknown")
        title_text = f"Executing: ({step_type} ...)"
        if step_type == "map":
            title_text = f"Executing: (map {_as_text(step.get('func_name') or 'func')} ...)"
        elif step_type in {"foldl", "foldr"}:
            title_text = f"Executing: ({step_type} {_as_text(step.get('op') or 'op')} {_as_text(step.get('base') or '0')} ...)"
        elif step_type == "filter":
            title_text = f"Executing: (filter {_as_text(step.get('predicate') or 'pred')} ...)"

        values = step.get("values") or []
        out_values = step.get("out_values")
        out_value = step.get("out_value")

        def _list_text(raw) -> str:
            if isinstance(raw, list):
                return "(" + " ".join(str(v) for v in raw) + ")"
            return _as_text(raw)

        _render_text_frame(title_text)
        if preview_only:
            return True
        await _sleep_cooperative(0.26)

        if step_type == "range":
            start = step.get("start")
            end = step.get("end")
            generated = []
            seq = values if isinstance(values, list) else []
            if not seq:
                _render_text_frame(title_text, f"range {start} {end} -> ()")
                await _sleep_cooperative(0.20)
                return True
            for idx_item, item in enumerate(seq, start=1):
                generated.append(item)
                _render_text_frame(
                    title_text,
                    f"range {start} {end}\nstep {idx_item}/{len(seq)}\noutput: {_list_text(generated)}",
                )
                await _sleep_cooperative(0.16)
            return True

        if step_type == "map":
            seq = values if isinstance(values, list) else []
            mapped = out_values if isinstance(out_values, list) else []
            built = []
            if not seq:
                _render_text_frame(title_text, f"input: {_list_text(values)}")
                await _sleep_cooperative(0.18)
                return True
            for i, src in enumerate(seq):
                dst = mapped[i] if i < len(mapped) else "?"
                built.append(dst)
                _render_text_frame(
                    title_text,
                    f"map {_as_text(step.get('func_name') or 'func')}\n{src} -> {dst}\noutput: {_list_text(built)}",
                )
                await _sleep_cooperative(0.16)
            return True

        if step_type == "filter":
            seq = values if isinstance(values, list) else []
            kept = []
            target = out_values if isinstance(out_values, list) else []
            pred = _as_text(step.get("predicate") or "pred")
            for item in seq:
                keep = item in target if target else False
                if keep:
                    kept.append(item)
                marker = "keep" if keep else "drop"
                _render_text_frame(
                    title_text,
                    f"filter {pred}\n{item}: {marker}\noutput: {_list_text(kept)}",
                )
                await _sleep_cooperative(0.16)
            if not seq:
                _render_text_frame(title_text, f"output: {_list_text(target)}")
                await _sleep_cooperative(0.18)
            return True

        if step_type == "take":
            seq = values if isinstance(values, list) else []
            n = int(step.get("n") or 0)
            built = []
            for i, item in enumerate(seq):
                if i >= n:
                    break
                built.append(item)
                _render_text_frame(
                    title_text,
                    f"take {n}\ninput: {_list_text(seq)}\noutput: {_list_text(built)}",
                )
                await _sleep_cooperative(0.15)
            if not built:
                _render_text_frame(
                    title_text, f"output: {_list_text(out_values or [])}")
                await _sleep_cooperative(0.18)
            return True

        if step_type == "sort":
            seq = values if isinstance(values, list) else []
            final_out = out_values if isinstance(out_values, list) else []
            _render_text_frame(title_text, f"input: {_list_text(seq)}")
            await _sleep_cooperative(0.16)
            if final_out:
                for i in range(1, len(final_out) + 1):
                    partial = final_out[:i]
                    _render_text_frame(
                        title_text,
                        f"sorted prefix: {_list_text(partial)}",
                    )
                    await _sleep_cooperative(0.12)
            _render_text_frame(title_text, f"output: {_list_text(final_out)}")
            await _sleep_cooperative(0.16)
            return True

        if step_type == "cons":
            elem = step.get("element")
            seq = values if isinstance(values, list) else []
            _render_text_frame(
                title_text, f"cons {_as_text(elem)} onto {_list_text(seq)}")
            await _sleep_cooperative(0.16)
            _render_text_frame(
                title_text,
                f"output: {_list_text(out_values if out_values is not None else [elem] + list(seq))}",
            )
            await _sleep_cooperative(0.18)
            return True

        if step_type in {"foldl", "foldr"}:
            seq = values if isinstance(values, list) else []
            op = _as_text(step.get("op") or "op")
            acc = step.get("base")
            if not seq:
                _render_text_frame(title_text, f"base: {_as_text(acc)}")
                await _sleep_cooperative(0.18)
                return True
            for i, item in enumerate(seq, start=1):
                _render_text_frame(
                    title_text,
                    f"{step_type} {op}\nstep {i}/{len(seq)}\nacc with {item}",
                )
                await _sleep_cooperative(0.15)
            _render_text_frame(
                title_text, f"final accumulator: {_as_text(out_value or acc)}")
            await _sleep_cooperative(0.16)
            return True

        if step_type in {"first", "rest", "empty?", "display"}:
            detail_lines = []
            if values:
                detail_lines.append(f"input: {_list_text(values)}")
            if out_values is not None:
                detail_lines.append(f"output: {_list_text(out_values)}")
            elif out_value is not None:
                detail_lines.append(f"output: {_as_text(out_value)}")
            elif step.get("value") is not None:
                detail_lines.append(f"value: {_as_text(step.get('value'))}")
            _render_text_frame(title_text, "\n".join(detail_lines))
            await _sleep_cooperative(0.20)
            return True

        # Generic fallback: progressively reveal available step fields.
        details = []
        if values:
            details.append(f"input: {_list_text(values)}")
        if out_values is not None:
            details.append(f"output: {_list_text(out_values)}")
        elif out_value is not None:
            details.append(f"output: {_as_text(out_value)}")
        for i in range(1, len(details) + 1):
            _render_text_frame(title_text, "\n".join(details[:i]))
            await _sleep_cooperative(0.14)

        if not details:
            _render_text_frame(title_text, str(step))
            await _sleep_cooperative(0.18)

        return True

    async def _render_sequence_step(*, preview_only: bool = False) -> bool:
        steps = animation_controls.get("steps") or []
        if not steps:
            return False
        if animation_controls.get("rendering"):
            return False

        running_on_pyodide_web = bool(
            getattr(page, "web", False)) and _is_pyodide_runtime()
        effective_preview_only = bool(preview_only)

        idx = int(animation_controls.get("current_idx") or 0)
        idx = max(0, min(idx, len(steps) - 1))
        animation_controls["current_idx"] = idx
        animation_controls["rendering"] = True
        animation_controls["paused"] = False
        previous_preview_only = bool(animation_controls.get("preview_only"))
        previous_web_fast_mode = bool(animation_controls.get("web_fast_mode"))
        previous_cooperative_web_sleep = bool(
            animation_controls.get("cooperative_web_sleep"))
        animation_controls["preview_only"] = effective_preview_only
        animation_controls["web_fast_mode"] = False
        animation_controls["cooperative_web_sleep"] = False
        _sync_sequence_overlay_ui()
        try:
            if running_on_pyodide_web:
                # Hosted web should keep the full visual-engine animation language
                # (boxes, transitions, map/filter/fold visuals).
                animation_controls["cooperative_web_sleep"] = True
                visual_engine.run_visual_simulation(
                    page, page_mode, animation_controls)
            else:
                await _run_blocking_with_runtime_fallback(
                    visual_engine.run_visual_simulation,
                    page,
                    page_mode,
                    animation_controls,
                )
            return True
        except RuntimeError as ex:
            if "__render_cancelled__" in str(ex):
                return False
            if bool(getattr(page, "web", False)) and "thread" in str(ex).lower():
                # Fallback only when thread-backed visual engine cannot run.
                await _run_visual_simulation_web_cooperative(preview_only=effective_preview_only)
                return True
            raise
        except NotImplementedError:
            if bool(getattr(page, "web", False)):
                # Fallback only when thread-backed visual engine cannot run.
                await _run_visual_simulation_web_cooperative(preview_only=effective_preview_only)
                return True
            raise
        finally:
            animation_controls["rendering"] = False
            animation_controls["preview_only"] = previous_preview_only
            animation_controls["web_fast_mode"] = previous_web_fast_mode
            animation_controls["cooperative_web_sleep"] = previous_cooperative_web_sleep
            _sync_sequence_overlay_ui()

    async def _render_sequence_event() -> bool:
        completed_event = await _render_sequence_step()
        await _signal_event_end_auto_pause(completed_event)
        return completed_event

    async def _render_sequence_preview() -> bool:
        """Render only the selected event start frame/heading and remain paused."""
        completed_preview = await _render_sequence_step(preview_only=True)
        if page_mode.get("mode") != "run":
            return completed_preview
        animation_controls["playing"] = False
        animation_controls["paused"] = True
        animation_controls["paused_at_event_end"] = False
        _sync_sequence_overlay_ui()
        return completed_preview

    async def _wait_for_sequence_render_idle(max_wait_seconds: float = 3.0) -> bool:
        waited = 0.0
        while animation_controls.get("rendering") and waited < max_wait_seconds:
            await asyncio.sleep(0.03)
            waited += 0.03
        return not bool(animation_controls.get("rendering"))

    async def _run_sequence_autoplay() -> None:
        try:
            if page_mode.get("mode") != "run" or not animation_controls.get("playing"):
                return
            steps = animation_controls.get("steps") or []
            if not steps:
                return
            await _render_sequence_event()
        finally:
            if page_mode.get("mode") == "run":
                animation_controls["playing"] = False
            animation_controls["play_task"] = None
            _sync_sequence_overlay_ui()

    async def _on_sequence_play_pause(e=None):
        steps = animation_controls.get("steps") or []
        if not steps:
            return

        if animation_controls.get("rendering"):
            if animation_controls.get("paused"):
                animation_controls["paused"] = False
                animation_controls["playing"] = True
                animation_controls["paused_at_event_end"] = False
            else:
                animation_controls["paused"] = True
                animation_controls["playing"] = False
                animation_controls["paused_at_event_end"] = False
            _sync_sequence_overlay_ui()
            return

        if animation_controls.get("playing"):
            animation_controls["playing"] = False
            animation_controls["paused"] = False
            animation_controls["paused_at_event_end"] = False
            _sync_sequence_overlay_ui()
            return

        idx = int(animation_controls.get("current_idx") or 0)
        animation_controls["current_idx"] = resolve_play_start_index(
            idx,
            len(steps),
            bool(animation_controls.get("paused_at_event_end")),
        )

        animation_controls["paused"] = False
        animation_controls["paused_at_event_end"] = False
        animation_controls["playing"] = True
        _sync_sequence_overlay_ui()
        task = animation_controls.get("play_task")
        if task is None or task.done():
            animation_controls["play_task"] = asyncio.create_task(
                _run_sequence_autoplay())

    async def _on_sequence_back(e=None):
        steps = animation_controls.get("steps") or []
        if not steps or len(steps) <= 1:
            return

        rendering = bool(animation_controls.get("rendering"))
        paused = bool(animation_controls.get("paused"))
        if rendering and (not paused):
            return
        if rendering and paused:
            _invalidate_sequence_render()
            animation_controls["playing"] = False
            animation_controls["paused"] = False
            animation_controls["paused_at_event_end"] = False
            _sync_sequence_overlay_ui()
            if not await _wait_for_sequence_render_idle(max_wait_seconds=3.0):
                return

        animation_controls["playing"] = False
        animation_controls["paused"] = False
        animation_controls["paused_at_event_end"] = False
        idx = int(animation_controls.get("current_idx") or 0)
        animation_controls["current_idx"] = max(0, idx - 1)
        _sync_sequence_overlay_ui()
        await _render_sequence_preview()

    async def _on_sequence_next(e=None):
        steps = animation_controls.get("steps") or []
        if not steps or len(steps) <= 1:
            return

        rendering = bool(animation_controls.get("rendering"))
        paused = bool(animation_controls.get("paused"))
        if rendering and (not paused):
            return
        if rendering and paused:
            _invalidate_sequence_render()
            animation_controls["playing"] = False
            animation_controls["paused"] = False
            animation_controls["paused_at_event_end"] = False
            _sync_sequence_overlay_ui()
            if not await _wait_for_sequence_render_idle(max_wait_seconds=3.0):
                return

        animation_controls["playing"] = False
        animation_controls["paused"] = False
        animation_controls["paused_at_event_end"] = False
        idx = int(animation_controls.get("current_idx") or 0)
        animation_controls["current_idx"] = min(len(steps) - 1, idx + 1)
        _sync_sequence_overlay_ui()
        await _render_sequence_preview()

    async def _on_sequence_repeat(e=None):
        steps = animation_controls.get("steps") or []
        if not steps:
            return

        if animation_controls.get("rendering"):
            _invalidate_sequence_render()
            animation_controls["playing"] = False
            animation_controls["paused"] = False
            animation_controls["paused_at_event_end"] = False
            _sync_sequence_overlay_ui()
            if not await _wait_for_sequence_render_idle(max_wait_seconds=3.0):
                return

        animation_controls["playing"] = False
        animation_controls["paused"] = False
        animation_controls["paused_at_event_end"] = False
        _sync_sequence_overlay_ui()
        await _render_sequence_event()

    # === 14) Main Content Composition and View Sync ===
    # Build edit/run panes and keep generated code/evaluation views synchronized.

    def _build_examples_popup() -> ft.Container:
        groups = examples_catalog_state.get("groups") or []
        load_error = str(examples_catalog_state.get("error") or "")
        selected_entry = _selected_example_entry()

        left_controls: list[ft.Control] = []
        if load_error:
            left_controls.append(
                ft.Text(load_error, color=ft.Colors.RED_300, size=12, no_wrap=False))
        elif not groups:
            left_controls.append(ft.Text(
                "No examples found in src/examples.", color=ft.Colors.WHITE_70, size=12))
        else:
            for group in groups:
                left_controls.append(
                    ft.Container(
                        content=ft.Text(
                            group.name,
                            color=ft.Colors.WHITE,
                            size=13,
                            weight=ft.FontWeight.W_700,
                        ),
                        margin=ft.Margin.only(top=8, bottom=4),
                    )
                )
                for entry in group.examples:
                    is_selected = bool(
                        selected_entry and selected_entry.key == entry.key)
                    left_controls.append(
                        ft.TextButton(
                            content=ft.Text(
                                entry.name,
                                size=12,
                                color=ft.Colors.WHITE if is_selected else ft.Colors.WHITE_70,
                                weight=ft.FontWeight.W_600 if is_selected else ft.FontWeight.W_400,
                            ),
                            on_click=lambda e, key=entry.key: _select_example_key(
                                key),
                            style=ft.ButtonStyle(
                                padding=ft.Padding.symmetric(
                                    horizontal=20, vertical=4),
                                bgcolor=ft.Colors.with_opacity(
                                    0.22, ft.Colors.LIGHT_BLUE_200) if is_selected else None,
                            ),
                        )
                    )

        preview_title = selected_entry.name if selected_entry else "Example Preview"
        preview_version = selected_entry.resolved_version if selected_entry else None
        preview_text = "\n".join(
            selected_entry.code_lines) if selected_entry else "Select an example from the left panel."

        right_panel = ft.Container(
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Row(
                                [
                                    ft.Icon(
                                        ft.Icons.DESCRIPTION, color=ft.Colors.LIGHT_BLUE_200, size=18),
                                    ft.Text(preview_title, color=ft.Colors.WHITE,
                                            size=16, weight=ft.FontWeight.BOLD),
                                ],
                                spacing=8,
                            ),
                            ft.Container(
                                content=ft.Text(
                                    f"v{preview_version}",
                                    color=ft.Colors.WHITE,
                                    size=11,
                                    weight=ft.FontWeight.W_600,
                                ),
                                padding=ft.Padding.symmetric(
                                    horizontal=8, vertical=4),
                                bgcolor=ft.Colors.with_opacity(
                                    0.22, ft.Colors.LIGHT_BLUE_300),
                                border_radius=999,
                                visible=bool(preview_version),
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    ft.Container(
                        content=ft.TextField(
                            value=preview_text,
                            read_only=True,
                            multiline=True,
                            min_lines=14,
                            max_lines=20,
                            expand=True,
                            text_size=13,
                            text_style=ft.TextStyle(
                                font_family="monospace", color=ft.Colors.WHITE),
                            border=ft.InputBorder.NONE,
                            bgcolor=ft.Colors.TRANSPARENT,
                        ),
                        expand=True,
                        bgcolor=ft.Colors.with_opacity(0.24, ft.Colors.BLACK),
                        border=ft.Border.all(
                            1, ft.Colors.with_opacity(0.24, ft.Colors.WHITE)),
                        border_radius=12,
                        padding=10,
                    ),
                    ft.Row(
                        [
                            ft.Button(
                                "Import Example",
                                icon=ft.Icons.UPLOAD_FILE,
                                on_click=_import_selected_example,
                                disabled=selected_entry is None,
                                color=ft.Colors.WHITE,
                                bgcolor=ft.Colors.BLUE_700,
                            )
                        ],
                        alignment=ft.MainAxisAlignment.END,
                    ),
                ],
                spacing=12,
                expand=True,
            ),
            expand=True,
            bgcolor=ft.Colors.with_opacity(0.09, ft.Colors.BLACK),
            border=ft.Border.all(
                1, ft.Colors.with_opacity(0.18, ft.Colors.WHITE)),
            border_radius=12,
            padding=12,
        )

        popup_card = ft.Container(
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Container(
                                content=ft.Text(
                                    "Example Loader", color=ft.Colors.WHITE, size=16, weight=ft.FontWeight.BOLD),
                                margin=ft.Margin.only(left=10),
                            ),
                            ft.IconButton(
                                icon=ft.Icons.CLOSE,
                                icon_color=ft.Colors.WHITE,
                                tooltip="Close",
                                on_click=_close_examples_loader,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    ft.Row(
                        [
                            ft.Container(
                                content=ft.Column(
                                    left_controls, scroll=ft.ScrollMode.HIDDEN, expand=True),
                                width=280,
                                bgcolor=ft.Colors.with_opacity(
                                    0.13, ft.Colors.BLACK),
                                border=ft.Border.all(
                                    1, ft.Colors.with_opacity(0.18, ft.Colors.WHITE)),
                                border_radius=12,
                                padding=10,
                                expand=False,
                            ),
                            right_panel,
                        ],
                        vertical_alignment=ft.CrossAxisAlignment.STRETCH,
                        spacing=12,
                        expand=True,
                    ),
                ],
                spacing=8,
                expand=True,
            ),
            width=950,
            height=530,
            bgcolor=ft.Colors.with_opacity(0.9, "#1f2a44"),
            border=ft.Border.all(
                1, ft.Colors.with_opacity(0.25, ft.Colors.WHITE)),
            border_radius=16,
            padding=16,
            shadow=ft.BoxShadow(blur_radius=28, spread_radius=2,
                                color=ft.Colors.with_opacity(0.35, ft.Colors.BLACK)),
        )

        return ft.Container(
            expand=True,
            bgcolor=ft.Colors.with_opacity(0.12, ft.Colors.BLACK),
            content=ft.Container(content=popup_card,
                                 alignment=ft.Alignment(0, 0), expand=True),
        )

    def update_code_view(*, clear_eval: bool = True):
        nonlocal expression_lines
        if hasattr(page, 'code_view_text') and page.code_view_text is not None:
            prog_validation = _validate_program(expression_lines)
            if not prog_validation.ok:
                page.code_view_text.value = f"// Syntax error: {prog_validation.message}"
            else:
                generated_code = generate_racket_code(expression_lines)
                page.code_view_text.value = generated_code if generated_code else "// Code view: (empty)"
            # Guard against calling .update() before the control is mounted in
            # the Flet session (happens during set_mode's initial page.add() call).
            # The calling function's page.update() will push the value in that case.
            try:
                page.code_view_text.update()
            except Exception:
                pass  # Not yet mounted; outer page.update() covers this.
        if not clear_eval:
            return
        # Also clear evaluation result if any
        _set_eval_display("", level="info")

    def build_main_content():
        mode = page_mode['mode']

        # Overall builder area properties
        builder_bg_color = ft.Colors.GREY_100

        add_line_button = ft.Button(
            "Add Line",
            icon=ft.Icons.ADD,
            on_click=add_expression_line,  # Connects to the new handler
            height=35,
            style=ft.ButtonStyle(padding=ft.Padding.symmetric(horizontal=10))
        )
        add_line_button.key = "btn-add-line"

        clear_all_button = ft.Button(
            "Clear All",
            icon=ft.Icons.DELETE_SWEEP_OUTLINED,
            on_click=clear_all_expressions,
            height=35,
            style=ft.ButtonStyle(padding=ft.Padding.symmetric(horizontal=10)),
            color=ft.Colors.WHITE,
            bgcolor=ft.Colors.RED_ACCENT_700
        )
        clear_all_button.key = "btn-clear-all"

        check_syntax_button = ft.Button(
            "Check Syntax",
            icon=ft.Icons.SPELLCHECK_ROUNDED,
            on_click=handle_check_syntax,  # Connect to the new handler
            height=35,
            style=ft.ButtonStyle(padding=ft.Padding.symmetric(horizontal=10)),
            color=ft.Colors.WHITE,
            bgcolor=ft.Colors.BLUE_700
        )
        check_syntax_button.key = "btn-check-syntax"
        page.check_syntax_button = check_syntax_button

        builder_actions_row = ft.Row(
            [add_line_button, clear_all_button, check_syntax_button],
            spacing=10,
            alignment=ft.MainAxisAlignment.START  # Align buttons to the start
        )

        builder_area_content = ft.Column(
            [
                ft.Text("Expression Builder", size=16,
                        weight="bold", color=ft.Colors.BLACK),
                lines_container_ctrl,
                builder_actions_row,
            ],
            spacing=10,
            expand=True,
            scroll=ft.ScrollMode.ADAPTIVE
        )

        builder_area_container = ft.Container(
            builder_area_content,
            bgcolor=builder_bg_color,
            border_radius=8,
            padding=15,
            expand=True,
            alignment=ft.Alignment(-1, -1),
            shadow=ft.BoxShadow(
                blur_radius=3, color=ft.Colors.with_opacity(0.1, ft.Colors.BLACK))
        )

        page.code_view_text = ft.Text(
            "Code view: (empty)", size=14, color=ft.Colors.WHITE, font_family="monospace", selectable=True)
        page.code_view_text.key = "code-view"
        code_view_scroll = ft.Container(
            content=ft.Column([
                page.code_view_text
            ], scroll=ft.ScrollMode.ALWAYS),
            expand=True,
            border=None,
            border_radius=0,
            padding=ft.Padding.all(6)
        )

        # Store the Evaluation/Status controls on the page object so they can be updated
        page.eval_result_icon = ft.Icon(
            ft.Icons.INFO_OUTLINE,
            size=18,
            color=ft.Colors.WHITE,
            visible=False,
        )
        page.eval_result_icon.key = "eval-icon"

        page.eval_result_text = ft.Text(
            "",
            size=_EVAL_TEXT_SIZE,
            color=ft.Colors.WHITE,
            font_family="monospace",
            selectable=True,
            visible=False,
            expand=True,
            no_wrap=False,
        )
        page.eval_result_text.key = "eval-result"
        page.eval_result_scroll_ctrl = ft.Container(
            content=ft.Column([
                ft.Row(
                    [
                        page.eval_result_icon,
                        ft.Container(
                            content=page.eval_result_text, expand=True),
                    ],
                    spacing=8,
                    alignment=ft.MainAxisAlignment.START,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                ),
            ],
                scroll=ft.ScrollMode.ALWAYS,
                expand=True,
                alignment=ft.MainAxisAlignment.START,
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            ),
            expand=True,
            border=None,
            border_radius=0,
            padding=ft.Padding.all(6),
            visible=False
        )

        # Loading row for external check
        page.eval_loading_row = ft.Row([
            ft.ProgressRing(width=16, height=16, stroke_width=2),
            ft.Text("Calling OneCompiler...", color=ft.Colors.WHITE),
        ], spacing=8, visible=False)
        page.eval_loading_row.key = "eval-loading"

        # Re-apply the last Evaluation/Status message after UI rebuilds.
        saved_text = str(eval_display_state.get("text") or "")
        saved_level = str(eval_display_state.get("level") or "info")
        saved_icon, saved_color = _eval_style(saved_level)
        page.eval_result_text.value = saved_text
        page.eval_result_text.color = saved_color
        page.eval_result_text.visible = bool(saved_text)
        page.eval_result_icon.name = saved_icon
        page.eval_result_icon.color = saved_color
        page.eval_result_icon.visible = bool(saved_text)
        page.eval_result_scroll_ctrl.visible = bool(saved_text)

        # --- Code & Evaluation: Horizontal split (40/60) with copy actions ---
        async def _copy_text_to_clipboard(value: str) -> None:
            text_value = str(value or "")
            try:
                # Backward compatibility for runtimes that still expose Page.set_clipboard.
                setter = getattr(page, "set_clipboard", None)
                if callable(setter):
                    setter(text_value)
                    return

                # Flet 0.84+ path: Clipboard service.
                clipboard_service = ft.Clipboard()
                await clipboard_service.set(text_value)
            except Exception as ex:
                _log_ui(f"_copy_text_to_clipboard failed: {ex}")

        async def _copy_code_to_clipboard(e=None):
            text = page.code_view_text.value or ""
            await _copy_text_to_clipboard(text)

        async def _copy_eval_to_clipboard(e=None):
            text = getattr(page, "eval_result_text", None)
            text_val = text.value if text and isinstance(
                text.value, str) else ""
            await _copy_text_to_clipboard(text_val)

        code_header_row = ft.Row(
            [
                ft.Row([
                    ft.Icon(ft.Icons.CODE_OUTLINED,
                            color=ft.Colors.WHITE, size=16),
                    ft.Text("Code View", weight=ft.FontWeight.BOLD,
                            color=ft.Colors.WHITE),
                ], spacing=6),
                ft.IconButton(
                    icon=ft.Icons.CONTENT_COPY,
                    tooltip="Copy code",
                    icon_color=ft.Colors.WHITE,
                    on_click=_copy_code_to_clipboard,
                    style=ft.ButtonStyle(shape=ft.CircleBorder(), padding=6),
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )

        eval_header_row = ft.Row(
            [
                ft.Row([
                    ft.Icon(ft.Icons.ANALYTICS_OUTLINED,
                            color=ft.Colors.WHITE, size=16),
                    ft.Text("Evaluation / Status",
                            weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                ], spacing=6),
                ft.IconButton(
                    icon=ft.Icons.CONTENT_COPY,
                    tooltip="Copy result",
                    icon_color=ft.Colors.WHITE,
                    on_click=_copy_eval_to_clipboard,
                    style=ft.ButtonStyle(shape=ft.CircleBorder(), padding=6),
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )

        left_panel = ft.Column([
            code_header_row,
            code_view_scroll,
        ], spacing=8, expand=True)

        eval_release_badge = ft.Container(
            content=ft.Text(
                f"Release v{_PROJECT_RELEASE_VERSION}",
                size=11,
                color=ft.Colors.WHITE_70,
                weight=ft.FontWeight.W_500,
            ),
            right=2,
            bottom=2,
            padding=ft.Padding.symmetric(horizontal=8, vertical=3),
            bgcolor=ft.Colors.with_opacity(0.18, ft.Colors.BLACK),
            border_radius=10,
        )

        right_panel = ft.Stack(
            controls=[
                ft.Column([
                    eval_header_row,
                    page.eval_loading_row,
                    page.eval_result_scroll_ctrl,
                ], spacing=8, expand=True),
                eval_release_badge,
            ],
            expand=True,
        )

        # Responsive: stack vertically on narrow screens
        is_narrow = False
        try:
            current_width = getattr(page, "window_width", None) or getattr(
                page, "width", None) or 0
            is_narrow = current_width < 900
        except Exception as ex:
            _log_ui(f"_build_main_content: window width read failed: {ex}")
            is_narrow = False

        if is_narrow:
            code_eval_split = ft.Column([
                ft.Container(left_panel, expand=True),
                ft.Divider(color=ft.Colors.with_opacity(
                    0.3, ft.Colors.WHITE), height=1),
                ft.Container(right_panel, expand=True),
            ], spacing=12, expand=True)
        else:
            code_eval_split = ft.Row([
                ft.Container(left_panel, expand=4),
                ft.VerticalDivider(color=ft.Colors.with_opacity(
                    0.4, ft.Colors.WHITE), width=2),
                ft.Container(right_panel, expand=6),
            ], spacing=12, vertical_alignment=ft.CrossAxisAlignment.STRETCH, expand=True)

        code_view_container = ft.Container(
            content=code_eval_split,
            bgcolor=ft.Colors.GREY_700,  # Keep the existing specific gray background unchanged
            padding=15,
            alignment=ft.Alignment(-1, -1),
            border_radius=5,
            margin=ft.Margin.only(top=5),
            height=220
        )

        palette_ui_container = ft.Container(
            build_palette(),
            bgcolor=ft.Colors.GREY_100,
            width=280,
            expand=False,
            padding=15,
            alignment=ft.Alignment(-1, -1),
            border_radius=5,
            shadow=ft.BoxShadow(
                blur_radius=5, color=ft.Colors.with_opacity(0.2, ft.Colors.BLACK)),
            margin=ft.Margin.only(left=6)
        )

        if mode == 'edit':
            examples_launcher = ft.Container(
                content=ft.Container(
                    content=ft.Image(
                        src="example_icon.png",
                        width=22,
                        height=22,
                        fit=_IMAGE_FIT_CONTAIN,
                    ),
                    width=42,
                    height=42,
                    border_radius=21,
                    bgcolor=ft.Colors.BLUE_700,
                    alignment=ft.Alignment(0, 0),
                    on_click=_open_examples_loader,
                    tooltip="Examples",
                ),
                right=16,
                bottom=16,
            )

            builder_with_examples_launcher = ft.Stack(
                [
                    builder_area_container,
                    examples_launcher,
                ],
                expand=True,
            )

            edit_left_column = ft.Column([
                builder_with_examples_launcher,
                code_view_container
            ], expand=True, spacing=0)

            stack_controls: list[ft.Control] = [
                edit_left_column,
            ]
            if bool(examples_loader_state.get("open")):
                stack_controls.append(_build_examples_popup())

            edit_with_examples = ft.Stack(stack_controls, expand=True)

            return ft.Row([
                edit_with_examples,
                palette_ui_container
            ], expand=True, spacing=0)

        run_view = visual_engine.build_animation_view(animation_controls)
        page.run_anim_host = run_view

        page.run_seq_progress_bar = ft.ProgressBar(
            value=0,
            color="#A9DCA4",
            bgcolor=ft.Colors.with_opacity(0.2, "#1c3d63"),
            bar_height=10,
            border_radius=8,
            expand=True,
        )
        page.run_seq_progress_text = ft.Text(
            "", color=ft.Colors.WHITE_70, size=11)
        page.run_seq_progress_panel = ft.Container(
            content=ft.Row(
                [page.run_seq_progress_bar, page.run_seq_progress_text],
                spacing=10,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                expand=True,
            ),
            width=280,
            height=34,
            left=20,
            bottom=18,
            border_radius=18,
            padding=ft.Padding.symmetric(horizontal=12, vertical=6),
            bgcolor=ft.Colors.with_opacity(0.62, "#123055"),
            visible=False,
        )

        page.run_seq_play_button = ft.IconButton(
            icon=ft.Icons.PLAY_CIRCLE_FILL,
            icon_color="#7BE345",
            icon_size=30,
            tooltip="Play",
            on_click=_on_sequence_play_pause,
            style=ft.ButtonStyle(padding=ft.Padding.all(0)),
        )
        page.run_seq_play_glow = ft.Container(
            width=38,
            height=38,
            border=ft.Border.all(2, ft.Colors.AMBER_300),
            border_radius=19,
            opacity=0.0,
            shadow=ft.BoxShadow(
                blur_radius=14,
                spread_radius=2,
                color=ft.Colors.with_opacity(0.78, ft.Colors.AMBER_300),
            ),
            animate_opacity=ft.Animation(220, ft.AnimationCurve.EASE_IN_OUT),
        )
        page.run_seq_back_button = ft.IconButton(
            icon=ft.Icons.SKIP_PREVIOUS,
            icon_color=ft.Colors.WHITE,
            icon_size=30,
            tooltip="Back",
            on_click=_on_sequence_back,
            style=ft.ButtonStyle(padding=ft.Padding.all(0)),
        )
        page.run_seq_next_button = ft.IconButton(
            icon=ft.Icons.SKIP_NEXT,
            icon_color=ft.Colors.WHITE,
            icon_size=30,
            tooltip="Next",
            on_click=_on_sequence_next,
            style=ft.ButtonStyle(padding=ft.Padding.all(0)),
        )
        page.run_seq_repeat_button = ft.IconButton(
            icon=ft.Icons.REPLAY,
            icon_color=ft.Colors.WHITE,
            icon_size=30,
            tooltip="Repeat current",
            on_click=_on_sequence_repeat,
            style=ft.ButtonStyle(padding=ft.Padding.all(0)),
        )

        controls_panel = ft.Container(
            content=ft.Row(
                [
                    ft.Stack(
                        controls=[
                            page.run_seq_play_glow,
                            ft.Container(
                                content=page.run_seq_play_button, alignment=ft.Alignment(0, 0)),
                        ],
                        width=38,
                        height=38,
                    ),
                    page.run_seq_back_button,
                    page.run_seq_next_button,
                    page.run_seq_repeat_button,
                ],
                spacing=2,
                alignment=ft.MainAxisAlignment.CENTER,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            right=20,
            bottom=14,
            height=52,
            border_radius=24,
            padding=ft.Padding.symmetric(horizontal=10, vertical=4),
            bgcolor=ft.Colors.with_opacity(0.62, "#123055"),
        )

        run_stack = ft.Stack(
            controls=[
                ft.Container(content=run_view, expand=True),
                page.run_seq_progress_panel,
                controls_panel,
            ],
            expand=True,
        )

        run_panel = ft.Container(
            content=run_stack,
            bgcolor="#111827",
            padding=15,
            alignment=ft.Alignment(0, 0),
            border_radius=5,
            margin=ft.Margin.only(top=0),
            expand=True,
        )
        _sync_sequence_overlay_ui()
        return run_panel

    # === 15) User Action Orchestration (Check, Run, Clear) ===
    # Async handlers that bridge UI actions to validation/evaluation/rendering.

    async def _run_trace_and_update_ui() -> tuple[str, dict | None]:
        """Run OneCompiler with tracing, update UI, and return (text, result)."""
        nonlocal expression_lines

        highlighted_error_line_ref.current = None

        code_to_check = generate_racket_code(expression_lines)

        if not code_to_check.strip():
            msg = "Builder is empty. Nothing to check."
            _set_eval_display(msg, level="warning")
            render_expression_lines_ui()
            return msg, None

        local_check_result = check_syntax_action_local(code_to_check)
        if not local_check_result["isValid"]:
            msg = local_check_result["message"]
            _set_eval_display(msg, level="error")

            if local_check_result.get("errorLineIndex") is not None:
                highlighted_error_line_ref.current = local_check_result["errorLineIndex"]
            render_expression_lines_ui()
            return msg, None

        if hasattr(page, 'eval_loading_row') and page.eval_loading_row:
            page.eval_loading_row.visible = True
            page.eval_loading_row.update()
        if hasattr(page, 'check_syntax_button') and page.check_syntax_button:
            page.check_syntax_button.disabled = True
            page.check_syntax_button.update()

        onecompiler_result = await check_syntax_action_onecompiler_trace(expression_lines)

        status_text, details_text, color = _format_onecompiler_for_display(
            onecompiler_result)
        final_text = status_text + \
            ("\n\n" + details_text if details_text else "")

        _set_eval_display(final_text, level=(
            "success" if onecompiler_result.get("isValid") else "error"))

        if not onecompiler_result.get("isValid") and onecompiler_result.get("errorLineIndex") is not None:
            highlighted_error_line_ref.current = onecompiler_result.get(
                "errorLineIndex")
        render_expression_lines_ui()

        if hasattr(page, 'eval_loading_row') and page.eval_loading_row:
            page.eval_loading_row.visible = False
            page.eval_loading_row.update()
        if hasattr(page, 'check_syntax_button') and page.check_syntax_button:
            page.check_syntax_button.disabled = False
            page.check_syntax_button.update()

        return final_text, onecompiler_result

    async def _run_evaluation_and_update_ui() -> str:
        """Run evaluation, update Evaluation/Status UI, and return final text.

        Used by the Check Syntax path to keep Evaluation/Status consistent.
        """
        nonlocal expression_lines

        highlighted_error_line_ref.current = None

        code_to_check = generate_racket_code(expression_lines)

        if not code_to_check.strip():
            msg = "Builder is empty. Nothing to check."
            _set_eval_display(msg, level="warning")
            render_expression_lines_ui()
            return msg

        local_check_result = check_syntax_action_local(code_to_check)
        if not local_check_result["isValid"]:
            msg = local_check_result["message"]
            _set_eval_display(msg, level="error")

            if local_check_result.get("errorLineIndex") is not None:
                highlighted_error_line_ref.current = local_check_result["errorLineIndex"]
            render_expression_lines_ui()
            return msg

        if hasattr(page, 'eval_loading_row') and page.eval_loading_row:
            page.eval_loading_row.visible = True
            page.eval_loading_row.update()
        if hasattr(page, 'check_syntax_button') and page.check_syntax_button:
            page.check_syntax_button.disabled = True
            page.check_syntax_button.update()

        onecompiler_result = await check_syntax_action_onecompiler(code_to_check)

        status_text, details_text, color = _format_onecompiler_for_display(
            onecompiler_result)
        final_text = status_text + \
            ("\n\n" + details_text if details_text else "")

        _set_eval_display(final_text, level=(
            "success" if onecompiler_result.get("isValid") else "error"))

        if not onecompiler_result.get("isValid") and onecompiler_result.get("errorLineIndex") is not None:
            highlighted_error_line_ref.current = onecompiler_result.get(
                "errorLineIndex")
        render_expression_lines_ui()

        if hasattr(page, 'eval_loading_row') and page.eval_loading_row:
            page.eval_loading_row.visible = False
            page.eval_loading_row.update()
        if hasattr(page, 'check_syntax_button') and page.check_syntax_button:
            page.check_syntax_button.disabled = False
            page.check_syntax_button.update()

        return final_text

    def clear_all_expressions(e=None):
        nonlocal expression_lines
        expression_lines = [[]]  # Reset to a single empty line
        highlighted_error_line_ref.current = None  # Clear error highlight
        last_interacted_line_ref.current = None
        if hasattr(page, 'eval_result_text') and page.eval_result_text:  # Also hide eval text on clear
            page.eval_result_text.visible = False
            if hasattr(page, 'eval_result_scroll_ctrl') and page.eval_result_scroll_ctrl:
                page.eval_result_scroll_ctrl.visible = False
        render_expression_lines_ui()
        update_code_view()  # update_code_view also clears eval_result_text (value, not visibility)
        page.update()  # Refresh the editor after clear

    # generate_racket_code_for_line and generate_racket_code are imported from core

    async def handle_check_syntax(e=None):
        await _run_evaluation_and_update_ui()

    async def _handle_run_clicked(e=None):
        if page_mode.get('mode') == 'run' and animation_controls.get("steps"):
            # Re-render current sequence step without re-fetching trace.
            await _render_sequence_event()
            return

        eval_text, trace_result = await _run_trace_and_update_ui()

        if not trace_result or not trace_result.get("isValid"):
            return

        animation = build_animation_steps(
            trace_result.get("trace") or {},
            wrapper_prefix=_RUN_WRAPPER_PREFIX,
            trace_meta=trace_result.get("trace_meta") or {},
        )
        steps = animation.get("steps") or []
        bundles = bundle_animation_steps(steps)
        legacy_steps = bundles_to_legacy_steps(
            bundles, wrapper_prefix=_RUN_WRAPPER_PREFIX)
        result_text = _beautify_stdout(
            trace_result.get("simulatedEvaluation") or "")

        # Edge case: valid run with no mapped legacy steps (e.g., evaluating a list expression)
        # should still animate through the display path when the final result is list-like.
        if not legacy_steps and result_text and result_text != "No output." and result_looks_list_like(result_text):
            legacy_steps = [{"type": "display", "value": result_text}]

        if not can_enter_run_mode(eval_text, legacy_steps=legacy_steps, result_text=result_text):
            _set_eval_display(RUN_MODE_NEEDS_RESULT_AND_LIST, level="warning")
            return

        animation_controls["steps"] = legacy_steps
        animation_controls["result_text"] = result_text or ""
        animation_controls["current_idx"] = 0
        animation_controls["playing"] = False
        animation_controls["rendering"] = False

        set_mode('run')
        _sync_sequence_overlay_ui()
        await _render_sequence_event()

    # Note: The old on_accept_palette_pill_to_builder and highlight_builder are removed.
    # New drag/drop logic is in on_accept_pill_to_line, on_will_accept_pill_on_line, on_leave_line_drag_target.

    # === 16) Toolbar, Mode Switching, and App Lifecycle Wiring ===
    # Final page assembly, resize behavior, and startup defaults.

    # --- Toolbar and page layout (as before) ---
    def _on_toggle_beginner_mode(e: ft.ControlEvent):
        try:
            # User interaction already changed the switch UI value.
            _apply_beginner_mode_state(
                bool(e.control.value), sync_switch=False)
        except Exception as ex:
            _log_ui(f"_on_toggle_beginner_mode failed: {ex}")
        # Refresh UI to update hints/validation feedback without rebuilding the page.
        render_expression_lines_ui()
        update_code_view()

    def set_mode(mode):
        """Switch between Edit/Run layouts while preserving synchronized state.

        Traceability: REQ-UI-FUNC-027 and REQ-UI-FUNC-029/030.
        """

        # Invalidate pending animation work before rebuilding the layout.
        _cancel_sequence_background_work(context="set_mode")
        page_mode['mode'] = mode
        nonlocal root_shell_container
        nonlocal root_shell_host_container
        shell = ft.Container(
            content=ft.Column([
                appbar,
                build_main_content()
            ], spacing=0, expand=True),
            border=ft.Border.only(
                left=ft.border.BorderSide(4, ft.Colors.BLACK_87),
                right=ft.border.BorderSide(4, ft.Colors.BLACK_87),
                bottom=ft.border.BorderSide(4, ft.Colors.BLACK_87),
            ),
            scale=1.0,
            expand=bool(getattr(page, "web", False)),
        )
        root_shell_container = shell
        root_shell_host_container = ft.Container(
            content=shell,
            expand=True,
            alignment=ft.Alignment(0, -1),
            padding=0,
            margin=0,
        )
        page.controls.clear()
        page.add(root_shell_host_container)
        _apply_zoom_to_root(update_page=False)
        # Keep Code View in sync with the builder across mode switches.
        # Do not clear Evaluation/Status on Edit/Run clicks.
        try:
            update_code_view(clear_eval=False)
        except Exception as ex:
            _log_ui(f"set_mode: update_code_view failed: {ex}")
        page.update()

    if _asset_path("icon_web.png").exists():
        _logo_src = "icon_web.png"
    elif _asset_path("icon.png").exists():
        _logo_src = "icon.png"
    else:
        _logo_src = "favicon.png"

    zoom_cycle_button = None
    if in_app_zoom_enabled:
        zoom_cycle_button = ft.Container(
            content=ft.Image(
                src="zoom_icon_white.png",
                width=18,
                height=18,
                color=ft.Colors.WHITE,
                fit=_IMAGE_FIT_CONTAIN,
            ),
            tooltip="Zoom: 100% (click to cycle 100/125/150)",
            on_click=_cycle_zoom_level,
            padding=ft.Padding.all(4),
            border_radius=12,
            alignment=ft.Alignment(0, 0),
        )

    appbar = ft.Container(
        ft.Row(
            [
                ft.Container(
                    content=ft.Image(
                        src=_logo_src,
                        width=84,
                        height=26,
                        # Use cover to trim transparent margins in the source image.
                        fit=_IMAGE_FIT_COVER,
                    ),
                    padding=ft.Padding.symmetric(horizontal=0, vertical=3),
                    border_radius=6,
                    alignment=ft.Alignment(-1, 0),
                ),
                ft.Row(
                    [
                        ft.Row(
                            [
                                *([zoom_cycle_button]
                                  if zoom_cycle_button is not None else []),
                                (beginner_mode_switch := ft.Switch(
                                    value=beginner_mode_state['enabled'],
                                    on_change=_on_toggle_beginner_mode,
                                    active_color=ft.Colors.PURPLE,
                                    scale=0.6,
                                )),
                                ft.Text(
                                    "Beginner",
                                    size=14,
                                    weight="bold",
                                    color=ft.Colors.PURPLE,
                                ),
                            ],
                            spacing=2,
                            vertical_alignment="center",
                        ),
                        ft.TextButton("Edit", style=ft.ButtonStyle(
                            color=ft.Colors.WHITE), on_click=lambda e: set_mode('edit')),
                        ft.Button(
                            content=ft.Row([
                                ft.Icon(ft.Icons.PLAY_ARROW,
                                        color=ft.Colors.WHITE),
                                ft.Text("Run", color=ft.Colors.WHITE),
                            ], spacing=2),
                            bgcolor=ft.Colors.GREEN,
                            style=ft.ButtonStyle(
                                padding=ft.Padding(10, 0, 10, 0)),
                            on_click=_handle_run_clicked
                        ),
                    ],
                    spacing=8,
                    vertical_alignment="center",
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment="center",
        ),
        bgcolor=ft.Colors.BLACK_87,
        height=40,
        padding=ft.Padding(4, 0, 20, 0),
        margin=0,
        border=None,
        expand=False,
    )

    # Initial layout
    page.bgcolor = ft.Colors.TRANSPARENT
    page.horizontal_alignment = "stretch"
    page.vertical_alignment = "start"
    page.padding = 0
    zoom_state['idx'] = _resolve_startup_zoom_idx()
    _apply_runtime_branding()

    # Rebuild layout on resize to apply responsive split
    def _cancel_sequence_background_work(*, context: str) -> None:
        animation_controls["resize_epoch"] = int(
            animation_controls.get("resize_epoch", 0) or 0) + 1
        _invalidate_sequence_render()
        animation_controls["playing"] = False
        animation_controls["paused"] = False
        animation_controls["paused_at_event_end"] = False
        play_task = animation_controls.get("play_task")
        if play_task is not None and not play_task.done():
            try:
                play_task.cancel()
            except Exception as ex:
                _log_ui(f"{context}: play_task cancel failed: {ex}")
        animation_controls["play_task"] = None

    def _on_resize(e=None):
        try:
            # Avoid rebuilding run-mode layout on resize; just rerender the current step.
            if page_mode.get('mode') == 'run':
                animation_controls["resize_epoch"] = int(
                    animation_controls.get("resize_epoch", 0) or 0) + 1
                _invalidate_sequence_render()
                epoch = int(animation_controls["resize_epoch"])

                async def _rerender_after_resize():
                    # Lightweight debounce for rapid resize/minimize/maximize bursts.
                    await asyncio.sleep(0.08)
                    if page_mode.get('mode') != 'run':
                        return
                    if int(animation_controls.get("resize_epoch", 0) or 0) != epoch:
                        return
                    if not await _wait_for_sequence_render_idle(max_wait_seconds=3.0):
                        return
                    _sync_sequence_overlay_ui()
                    await _render_sequence_event()

                try:
                    page.run_task(_rerender_after_resize)
                except Exception as ex:
                    _log_ui(f"_on_resize run_task failed: {ex}")
                return

            # In edit mode, keep existing responsive rebuild behavior.
            set_mode(page_mode['mode'])
        except Exception as ex:
            _log_ui(f"_on_resize failed: {ex}")

    def _on_page_disconnect(e=None):
        _cancel_sequence_background_work(context="on_disconnect")

    def _on_page_close(e=None):
        _cancel_sequence_background_work(context="on_close")

    def _on_window_event(e=None):
        try:
            raw_type = getattr(e, "type", None)
            event_type = str(
                getattr(raw_type, "value", raw_type) or "").strip().lower()
            if event_type == "close":
                _cancel_sequence_background_work(context="window_close")
        except Exception as ex:
            _log_ui(f"_on_window_event failed: {ex}")

    try:
        page.on_resized = _on_resize
    except Exception as ex:
        _log_ui(f"assign page.on_resized failed: {ex}")

    try:
        page.on_disconnect = _on_page_disconnect
    except Exception as ex:
        _log_ui(f"assign page.on_disconnect failed: {ex}")

    try:
        page.on_close = _on_page_close
    except Exception as ex:
        _log_ui(f"assign page.on_close failed: {ex}")

    try:
        if getattr(page, "window", None) is not None:
            page.window.on_event = _on_window_event
    except Exception as ex:
        _log_ui(f"assign page.window.on_event failed: {ex}")

    if zoom_cycle_button is not None:
        page.zoom_cycle_button = zoom_cycle_button

    # Initial state
    render_expression_lines_ui()
    set_mode('edit')  # Default mode is 'edit'
    _apply_zoom_to_root(update_page=False)
    page.update()
    _show_runtime_startup_splash()


if __name__ == "__main__":
    ft.run(main)
