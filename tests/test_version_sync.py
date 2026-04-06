from __future__ import annotations

import re
from pathlib import Path

from racket_list import __version__ as package_version


def _read_pyproject_version() -> str:
    root = Path(__file__).resolve().parents[1]
    raw = (root / "pyproject.toml").read_text(encoding="utf-8")
    match = re.search(r'^version\s*=\s*"([^"]+)"', raw, flags=re.MULTILINE)
    assert match is not None, "[project].version was not found in pyproject.toml"
    return str(match.group(1))


def test_package_version_matches_pyproject_version() -> None:
    assert package_version == _read_pyproject_version()
