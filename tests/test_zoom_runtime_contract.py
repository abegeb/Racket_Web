from __future__ import annotations

from pathlib import Path
import re


_MAIN_PATH = Path(__file__).resolve().parents[1] / "src" / "main.py"


def _main_source() -> str:
    return _MAIN_PATH.read_text(encoding="utf-8")


def test_in_app_zoom_is_disabled_on_web_runtime() -> None:
    src = _main_source()
    assert 'in_app_zoom_enabled = not bool(getattr(page, "web", False))' in src


def test_web_path_keeps_root_unscaled_and_native_path_uses_fit_scale() -> None:
    src = _main_source()

    # Web path should keep root shell unscaled.
    assert re.search(
        r"if\s+not\s+in_app_zoom_enabled:\s*[\s\S]*?root_shell_container\.scale\s*=\s*1\.0",
        src,
    ), "Expected web runtime path to keep shell unscaled"

    # Native path should apply ft.Scale and fit helper.
    assert re.search(
        r"else:\s*[\s\S]*?root_shell_container\.scale\s*=\s*ft\.Scale\([\s\S]*?_apply_native_shell_fit_for_zoom\(scale\)",
        src,
    ), "Expected native path to apply ft.Scale and fit helper"


def test_zoom_button_is_native_only() -> None:
    src = _main_source()
    assert re.search(
        r"zoom_cycle_button\s*=\s*None\s*[\s\S]*?if\s+in_app_zoom_enabled:\s*[\s\S]*?zoom_cycle_button\s*=\s*ft\.Container\(",
        src,
    )
