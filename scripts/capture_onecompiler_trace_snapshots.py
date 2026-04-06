from __future__ import annotations

"""Manual utility to refresh frozen OneCompiler smoke trace fixtures.

Usage (manual/live, optional):
    uv run --no-sync python scripts/capture_onecompiler_trace_snapshots.py

Optional flags:
    --in  tests/fixtures/onecompiler_trace_smoke_snapshots.json
    --out tests/fixtures/onecompiler_trace_smoke_snapshots.captured.json
    --timeout 30

Notes:
- This script is intentionally NOT used in PR-safe tests.
- It updates trace stdout snapshots from live OneCompiler responses.
- Keep fixture updates reviewable (diff expected types + trace changes).
"""

import argparse
import json
import random
import string
import sys
import urllib.error
import urllib.request
from pathlib import Path


def _build_payload(source: str, identifier: str) -> dict:
    return {
        "_id": identifier,
        "type": "code",
        "title": identifier,
        "visibility": "public",
        "properties": {
            "language": "racket",
            "files": [{"name": "main.rkt", "content": source}],
            "stdin": None,
        },
        "user": {"_id": None},
    }


def _random_id(prefix: str) -> str:
    suffix = "".join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"{prefix}-{suffix}"


def _execute_onecompiler(source: str, *, timeout: float) -> dict:
    payload = _build_payload(source, _random_id("trace"))
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        "https://onecompiler.com/api/code/exec",
        data=body,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Accept": "*/*",
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            ),
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads((resp.read() or b"{}").decode("utf-8"))
    return data


def _capture_fixture_case(case: dict, *, timeout: float) -> tuple[dict, str | None]:
    source = str(case.get("onecompiler_source") or "").strip()
    if not source:
        return case, "missing onecompiler_source"

    try:
        raw = _execute_onecompiler(source, timeout=timeout)
    except urllib.error.URLError as ex:
        return case, f"network error: {ex}"
    except Exception as ex:
        return case, f"unexpected error: {ex}"

    stderr = raw.get("stderr")
    exception = raw.get("exception")
    stdout = raw.get("stdout")
    if stderr or exception:
        reason = str(stderr or exception)
        return case, f"execution error: {reason}"

    updated = dict(case)
    updated["trace_stdout"] = str(stdout or "").strip() + "\n"
    return updated, None


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--in",
        dest="in_path",
        default="tests/fixtures/onecompiler_trace_smoke_snapshots.json",
        help="Input fixture JSON path.",
    )
    parser.add_argument(
        "--out",
        dest="out_path",
        default="tests/fixtures/onecompiler_trace_smoke_snapshots.captured.json",
        help="Output fixture JSON path.",
    )
    parser.add_argument(
        "--timeout",
        dest="timeout",
        type=float,
        default=30.0,
        help="Request timeout seconds.",
    )
    args = parser.parse_args(argv)

    in_path = Path(args.in_path)
    out_path = Path(args.out_path)

    cases = json.loads(in_path.read_text(encoding="utf-8"))
    if not isinstance(cases, list):
        raise ValueError("Fixture root must be a JSON array")

    updated_cases = []
    errors: list[str] = []
    for case in cases:
        if not isinstance(case, dict):
            errors.append("invalid case entry (not object)")
            continue
        case_id = str(case.get("id") or "<unknown>")
        updated, error = _capture_fixture_case(case, timeout=args.timeout)
        updated_cases.append(updated)
        if error:
            errors.append(f"{case_id}: {error}")
            continue
        print(f"captured: {case_id}")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(updated_cases, indent=2) + "\n", encoding="utf-8")

    if errors:
        print("capture completed with errors:", file=sys.stderr)
        for err in errors:
            print(f"- {err}", file=sys.stderr)
        return 2

    print(f"capture completed: wrote {len(updated_cases)} case(s) to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
