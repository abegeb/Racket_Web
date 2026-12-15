"""Centralized runtime configuration.

Purpose:
- Keep environment-driven settings in one location so callers avoid duplicated
    fallback logic and scattered defaults.

Dependencies:
- Standard library `os` only.

Linked usage:
- Imported by `src/main.py` for OneCompiler URL/ID/timeout settings.

Traceability:
- REQ-CORE-FUNC-002: optional OneCompiler feedback path depends on these values.
- REQ-BUILD-NFR-001: UV-centric configuration consistency across environments.
"""

from __future__ import annotations

import os


def _get_env_str(name: str, default: str) -> str:
    """Return a non-empty env string value or fallback default."""
    val = os.getenv(name)
    return default if val is None or str(val).strip() == "" else str(val)


def _get_env_int(name: str, default: int) -> int:
    """Return an integer env value or fallback default when parse fails."""
    val = os.getenv(name)
    if val is None:
        return default
    try:
        return int(str(val).strip())
    except Exception:
        return default


# --- OneCompiler configuration ---
# Can be overridden using environment variables:
# - ONECOMPILER_API_URL
# - ONECOMPILER_WEB_PROXY_URL
# - ONECOMPILER_STATIC_ID
# - ONECOMPILER_TIMEOUT_SEC
ONECOMPILER_API_URL: str = _get_env_str(
    "ONECOMPILER_API_URL",
    "https://onecompiler.com/api/code/exec",
)

# Optional web-only proxy endpoint for static web builds where browser CORS blocks
# direct requests to OneCompiler.
ONECOMPILER_WEB_PROXY_URL: str = _get_env_str(
    "ONECOMPILER_WEB_PROXY_URL",
    "https://racket-compiler.abegeb07.workers.dev",
)

ONECOMPILER_STATIC_ID: str = _get_env_str(
    "ONECOMPILER_STATIC_ID",
    "43kvxnj68",
)

ONECOMPILER_TIMEOUT_SEC: int = _get_env_int(
    "ONECOMPILER_TIMEOUT_SEC",
    10,
)
