"""Dev-only CLI scripts registered in [project.scripts].

Available via ``uv run <script>`` after ``uv sync``:

    build-web     -- Force-refresh Flet's web package cache, then build web output
  check-syntax  -- AST-check all src/ .py files without writing .pyc
  compile-pyc   -- Compile all src/ .py files to .pyc (in __pycache__ dirs)
    pr-pre-push   -- Local pre-push gate (syntax + examples + core + PR-safe e2e)
    run-tests     -- Canonical pytest entrypoint with named lanes
"""

from __future__ import annotations

import ast
import argparse
import compileall
import json
import pathlib
import shutil
import subprocess
import sys
import os
import tempfile

# Resolves to the src/ directory regardless of where the script is invoked.
_SRC = pathlib.Path(__file__).parent.parent  # src/
_REPO_ROOT = _SRC.parent
_ANIMATION_TRACE_COVERAGE_TARGET_MODULES = [
    "racket_list.visual_engine",
    "racket_list.run_mode",
    "racket_list.run_trace_adapter",
    "racket_list.core",
]
_ANIMATION_TRACE_COVERAGE_TARGET_SUFFIXES = [
    "src/racket_list/visual_engine.py",
    "src/racket_list/run_mode.py",
    "src/racket_list/run_trace_adapter.py",
    "src/racket_list/core.py",
]


def _sync_branding_assets() -> None:
    """Mirror brand source assets into platform-specific names used by Flet/Flutter web artifacts."""
    assets_dir = _SRC / "assets"
    icon_src = assets_dir / "icon.png"
    splash_src = assets_dir / "splash_android.png"

    flutter_images_dir = _REPO_ROOT / "build" / "flutter" / "images"
    flutter_web_dir = _REPO_ROOT / "build" / "flutter" / "web"

    icon_targets = [
        assets_dir / "favicon.png",
        assets_dir / "icons" / "apple-touch-icon-192.png",
        assets_dir / "icons" / "icon-192.png",
        assets_dir / "icons" / "icon-512.png",
        assets_dir / "icons" / "icon-maskable-192.png",
        assets_dir / "icons" / "icon-maskable-512.png",
        assets_dir / "icons" / "loading-animation.png",
        assets_dir / "icon_android.png",
        assets_dir / "icon_ios.png",
        assets_dir / "icon_web.png",
        assets_dir / "icon_windows.png",
        assets_dir / "icon_macos.png",
        flutter_images_dir / "icon.png",
        flutter_web_dir / "favicon.png",
        flutter_web_dir / "icons" / "Icon-192.png",
        flutter_web_dir / "icons" / "Icon-512.png",
        flutter_web_dir / "icons" / "Icon-maskable-192.png",
        flutter_web_dir / "icons" / "Icon-maskable-512.png",
    ]
    splash_targets = [
        assets_dir / "splash.png",
        assets_dir / "splash_ios.png",
        assets_dir / "splash_web.png",
        assets_dir / "splash_dark.png",
        assets_dir / "splash_dark_android.png",
        assets_dir / "splash_dark_ios.png",
        assets_dir / "splash_dark_web.png",
        flutter_images_dir / "splash_android.png",
        flutter_web_dir / "splash" / "img" / "light-1x.png",
        flutter_web_dir / "splash" / "img" / "light-2x.png",
        flutter_web_dir / "splash" / "img" / "light-3x.png",
        flutter_web_dir / "splash" / "img" / "light-4x.png",
        flutter_web_dir / "splash" / "img" / "dark-1x.png",
        flutter_web_dir / "splash" / "img" / "dark-2x.png",
        flutter_web_dir / "splash" / "img" / "dark-3x.png",
        flutter_web_dir / "splash" / "img" / "dark-4x.png",
    ]

    copied = 0
    if icon_src.exists():
        for target in icon_targets:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(icon_src, target)
            copied += 1
    if splash_src.exists():
        for target in splash_targets:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(splash_src, target)
            copied += 1

    if copied:
        print(f"Synced branding assets: {copied} file(s) from src/assets/icon.png and src/assets/splash_android.png")


def build_web() -> None:
        """Build the web bundle after clearing Flet's stale Python package hash.

    Some Flet web build paths can reuse ``build/.hash/package`` and produce stale
    packaging artifacts. Deleting that hash forces a fresh dependency package so
    imports such as ``import flet`` resolve in the browser.

        Argument forwarding:
        - Supports direct forwarding from ``uv run build-web --output public --base-url ...``
        - Also supports the separator style ``uv run build-web -- --output public ...``
        """
        validate_examples_catalog()
        _sync_branding_assets()

        package_hash = _REPO_ROOT / "build" / ".hash" / "package"
        if package_hash.exists():
                package_hash.unlink()
                print(f"Deleted stale package hash: {package_hash.relative_to(_REPO_ROOT)}")

        cmd = ["flet", "build", "web"]
        extra_args = sys.argv[1:]
        if extra_args[:1] == ["--"]:
            extra_args = extra_args[1:]
        has_output_arg = (
            ("--output" in extra_args)
            or ("-o" in extra_args)
            or any(str(a).startswith("--output=") for a in extra_args)
        )
        if not has_output_arg:
                cmd.extend(["--output", "docs"])
        cmd.extend(extra_args)

        completed = subprocess.run(cmd, cwd=_REPO_ROOT)
        if completed.returncode:
                sys.exit(completed.returncode)


def check_syntax() -> None:
    """Syntax-check every .py under src/ using AST parsing (no .pyc written)."""
    files = sorted(
        f
        for f in _SRC.rglob("*.py")
        if "__pycache__" not in f.parts
    )
    errors = 0
    for f in files:
        try:
            ast.parse(f.read_text(encoding="utf-8"), filename=str(f))
        except SyntaxError as exc:
            print(
                f"SyntaxError: {f.relative_to(_SRC.parent)}: {exc}",
                file=sys.stderr,
            )
            errors += 1

    if errors:
        print(f"\n{errors} file(s) with syntax errors.", file=sys.stderr)
        sys.exit(1)
    print(f"Syntax OK — {len(files)} file(s) checked.")


def compile_pyc() -> None:
    """Compile every .py under src/ to .pyc inside __pycache__ dirs."""
    ok = compileall.compile_dir(
        str(_SRC),
        quiet=1,      # 1 = suppress progress, show errors only
        force=True,   # recompile even if the .pyc appears up to date
        optimize=-1,  # mirror the current interpreter's -O level
    )
    if not ok:
        print("One or more files failed to compile.", file=sys.stderr)
        sys.exit(1)
    print("Compiled all .py files to .pyc.")


def validate_examples_catalog() -> None:
    """Validate teacher-authored examples under src/examples.

    Validation runs in normal mode semantics and fails non-zero when parsing,
    vocabulary mapping, or rulebook checks fail.
    """

    from racket_list.examples_loader import validate_examples_catalog as _validate

    base_dir = _REPO_ROOT / "src" / "examples"
    errors = _validate(base_dir)
    if errors:
        for msg in errors:
            print(f"ERROR: {msg}", file=sys.stderr)
        print(f"\n{len(errors)} example validation error(s).", file=sys.stderr)
        sys.exit(1)

    count = len(sorted(base_dir.glob("*.xml"))) if base_dir.exists() else 0
    try:
        rel_base_dir = base_dir.relative_to(_REPO_ROOT)
    except ValueError:
        rel_base_dir = base_dir
    print(f"Examples OK — validated {count} file(s) in {rel_base_dir}.")


def run_tests() -> None:
    """Run pytest through one canonical entrypoint with named lanes.

    Examples:
        uv run run-tests
        uv run run-tests --lane core
        uv run run-tests --lane e2e
        uv run run-tests --lane live
        uv run run-tests --lane all --coverage
        uv run run-tests -- tests/test_core.py -q
    """

    validate_examples_catalog()

    parser = argparse.ArgumentParser(add_help=True)
    parser.add_argument(
        "--lane",
        choices=["pr", "core", "e2e", "live", "all"],
        default="pr",
        help="Test lane preset. Default: pr",
    )
    parser.add_argument(
        "--coverage",
        action="store_true",
        help="Enable coverage: --cov=src --cov-report=term-missing",
    )
    parser.add_argument(
        "--coverage-gate-animation-trace",
        action="store_true",
        help=(
            "Enable branch coverage gate for animation/trace modules "
            "(visual_engine, run_mode, run_trace_adapter, core)."
        ),
    )
    parser.add_argument(
        "--coverage-branch-threshold",
        type=float,
        default=85.0,
        help="Minimum required branch coverage percentage for the animation/trace gate. Default: 85.0",
    )
    parser.add_argument(
        "pytest_args",
        nargs=argparse.REMAINDER,
        help="Optional passthrough args for pytest. Prefix with '--'.",
    )

    args = parser.parse_args(sys.argv[1:])
    passthrough = list(args.pytest_args or [])
    if passthrough[:1] == ["--"]:
        passthrough = passthrough[1:]

    lane_markers = {
        "pr": 'not e2e_live',
        "core": 'not e2e and not e2e_live',
        "e2e": 'e2e and not e2e_live',
        "live": 'e2e_live or onecompiler',
        "all": None,
    }

    cmd = ["uv", "run", "--no-sync", "pytest"]
    marker_expr = lane_markers.get(args.lane)
    if marker_expr:
        cmd.extend(["-m", marker_expr])
    use_coverage = args.coverage or args.coverage_gate_animation_trace
    coverage_json_path: pathlib.Path | None = None
    if use_coverage:
        cmd.extend(["--cov=src", "--cov-report=term-missing"])
    if args.coverage_gate_animation_trace:
        with tempfile.NamedTemporaryFile(
            prefix="coverage-animation-trace-",
            suffix=".json",
            delete=False,
            dir=str(_REPO_ROOT),
        ) as handle:
            coverage_json_path = pathlib.Path(handle.name)

        # Focus collection to the target modules and compute branch coverage from JSON.
        cmd = [
            "uv",
            "run",
            "--no-sync",
            "pytest",
        ]
        if marker_expr:
            cmd.extend(["-m", marker_expr])
        cmd.extend(["--cov-branch"])
        cmd.extend(["--cov-report=term-missing"])
        cmd.extend([f"--cov-report=json:{coverage_json_path}"])
        for target in _ANIMATION_TRACE_COVERAGE_TARGET_MODULES:
            cmd.extend([f"--cov={target}"])

    cmd.extend(passthrough)

    completed = subprocess.run(cmd, cwd=_REPO_ROOT)
    if completed.returncode:
        if coverage_json_path and coverage_json_path.exists():
            coverage_json_path.unlink(missing_ok=True)
        sys.exit(completed.returncode)

    if args.coverage_gate_animation_trace:
        if not coverage_json_path or not coverage_json_path.exists():
            print(
                "Animation/trace coverage gate failed: coverage JSON report was not produced.",
                file=sys.stderr,
            )
            sys.exit(1)

        try:
            with coverage_json_path.open("r", encoding="utf-8") as f:
                report = json.load(f)
        except json.JSONDecodeError:
            coverage_json_path.unlink(missing_ok=True)
            print(
                "Animation/trace coverage gate failed: coverage JSON report is empty or malformed.",
                file=sys.stderr,
            )
            sys.exit(1)

        files_report = report.get("files", {})
        total_branches = 0
        covered_branches = 0
        matched_files: list[str] = []

        for file_path, file_data in files_report.items():
            normalized = str(file_path).replace("\\", "/")
            if any(normalized.endswith(suffix) for suffix in _ANIMATION_TRACE_COVERAGE_TARGET_SUFFIXES):
                summary = file_data.get("summary", {})
                covered = int(summary.get("covered_branches", 0))
                num = int(summary.get("num_branches", 0))
                covered_branches += covered
                total_branches += num
                matched_files.append(normalized)

        coverage_json_path.unlink(missing_ok=True)

        if not matched_files:
            print(
                "Animation/trace coverage gate failed: no target files were present in coverage report.",
                file=sys.stderr,
            )
            sys.exit(1)

        if total_branches == 0:
            print(
                "Animation/trace coverage gate failed: target files reported zero branch opportunities.",
                file=sys.stderr,
            )
            sys.exit(1)

        branch_pct = (covered_branches / total_branches) * 100.0
        threshold = float(args.coverage_branch_threshold)
        print(
            "Animation/trace branch coverage: "
            f"{branch_pct:.2f}% ({covered_branches}/{total_branches}) "
            f"[threshold: {threshold:.2f}%]"
        )
        if branch_pct < threshold:
            print(
                "Animation/trace coverage gate failed: "
                f"{branch_pct:.2f}% is below {threshold:.2f}%.",
                file=sys.stderr,
            )
            sys.exit(1)


def pr_pre_push() -> None:
    """Run the canonical local pre-push gate in strict order.

    Steps:
        1. uv run check-syntax
        2. uv run validate-examples
        3. uv run run-tests --lane core
        4. uv run run-tests --lane e2e (explicit PR-safe headless env)
    """

    steps: list[tuple[list[str], dict[str, str] | None]] = [
        (["uv", "run", "check-syntax"], None),
        (["uv", "run", "validate-examples"], None),
        (["uv", "run", "run-tests", "--lane", "core"], None),
        (
            ["uv", "run", "run-tests", "--lane", "e2e"],
            {
                "E2E_USE_PLAYWRIGHT": "1",
                "E2E_HEADLESS": "1",
                "E2E_OPEN_BROWSER": "0",
                "E2E_ALLOW_VISIBLE": "0",
            },
        ),
    ]

    for idx, (cmd, extra_env) in enumerate(steps, start=1):
        print(f"[pr-pre-push] Step {idx}/{len(steps)}: {' '.join(cmd)}")
        env = None
        if extra_env:
            env = os.environ.copy()
            env.update(extra_env)
        completed = subprocess.run(cmd, cwd=_REPO_ROOT, env=env)
        if completed.returncode:
            print(
                f"[pr-pre-push] FAILED at step {idx}/{len(steps)} with exit code {completed.returncode}.",
                file=sys.stderr,
            )
            sys.exit(completed.returncode)

    print("[pr-pre-push] OK — all local pre-push checks passed.")
