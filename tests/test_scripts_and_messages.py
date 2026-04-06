from __future__ import annotations

import pathlib

import pytest

from racket_list import _scripts, messages


def test_messages_constants_contract_non_empty_and_sentinel_prefix():
    assert "Result:" in messages.RUN_MODE_NEEDS_RESULT_AND_LIST
    assert "Nothing to evaluate" in messages.EVAL_STATUS_EMPTY_BUILDER
    assert messages.ONECOMPILER_NO_OUTPUT_SENTINEL.startswith("// OneCompiler")


def test_check_syntax_reports_error_and_exits(monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path, capsys):
    src_dir = tmp_path / "src"
    src_dir.mkdir(parents=True)
    (src_dir / "ok.py").write_text("x = 1\n", encoding="utf-8")
    (src_dir / "bad.py").write_text("if True print('x')\n", encoding="utf-8")

    monkeypatch.setattr(_scripts, "_SRC", src_dir)

    with pytest.raises(SystemExit) as ex:
        _scripts.check_syntax()
    assert ex.value.code == 1

    err = capsys.readouterr().err
    assert "SyntaxError:" in err
    assert "bad.py" in err


def test_compile_pyc_exits_when_compileall_fails(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(_scripts.compileall, "compile_dir", lambda *args, **kwargs: False)
    with pytest.raises(SystemExit) as ex:
        _scripts.compile_pyc()
    assert ex.value.code == 1


def test_build_web_adds_default_output_and_forwards_args(monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path):
    repo_root = tmp_path / "repo"
    src_dir = repo_root / "src"
    assets_dir = src_dir / "assets"
    assets_dir.mkdir(parents=True)
    (assets_dir / "icon.png").write_bytes(b"icon")
    (assets_dir / "splash_android.png").write_bytes(b"splash")

    package_hash = repo_root / "build" / ".hash" / "package"
    package_hash.parent.mkdir(parents=True)
    package_hash.write_text("x", encoding="utf-8")

    monkeypatch.setattr(_scripts, "_REPO_ROOT", repo_root)
    monkeypatch.setattr(_scripts, "_SRC", src_dir)

    seen = {}

    class _Done:
        returncode = 0

    def _fake_run(cmd, cwd):
        seen["cmd"] = cmd
        seen["cwd"] = cwd
        return _Done()

    monkeypatch.setattr(_scripts.subprocess, "run", _fake_run)
    monkeypatch.setattr(_scripts.sys, "argv", ["build-web", "--base-url", "/racket-list/"])

    _scripts.build_web()

    assert seen["cmd"][:3] == ["flet", "build", "web"]
    assert "--output" in seen["cmd"]
    assert "docs" in seen["cmd"]
    assert "--base-url" in seen["cmd"]
    assert seen["cwd"] == repo_root
    assert not package_hash.exists()


def test_build_web_exits_with_subprocess_code(monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path):
    repo_root = tmp_path / "repo"
    src_dir = repo_root / "src"
    src_dir.mkdir(parents=True)

    monkeypatch.setattr(_scripts, "_REPO_ROOT", repo_root)
    monkeypatch.setattr(_scripts, "_SRC", src_dir)

    class _Done:
        returncode = 3

    monkeypatch.setattr(_scripts.subprocess, "run", lambda *args, **kwargs: _Done())
    monkeypatch.setattr(_scripts.sys, "argv", ["build-web", "--", "--output", "public"])

    with pytest.raises(SystemExit) as ex:
        _scripts.build_web()
    assert ex.value.code == 3


def test_pr_pre_push_runs_expected_steps_in_order(monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path):
    repo_root = tmp_path / "repo"
    repo_root.mkdir(parents=True)
    monkeypatch.setattr(_scripts, "_REPO_ROOT", repo_root)

    seen: list[tuple[list[str], pathlib.Path, dict | None]] = []

    class _Done:
        returncode = 0

    def _fake_run(cmd, cwd, env=None):
        seen.append((list(cmd), cwd, env))
        return _Done()

    monkeypatch.setattr(_scripts.subprocess, "run", _fake_run)

    _scripts.pr_pre_push()

    assert [x[0] for x in seen] == [
        ["uv", "run", "check-syntax"],
        ["uv", "run", "validate-examples"],
        ["uv", "run", "run-tests", "--lane", "core"],
        ["uv", "run", "run-tests", "--lane", "e2e"],
    ]
    assert all(x[1] == repo_root for x in seen)
    assert seen[0][2] is None
    assert seen[1][2] is None
    assert seen[2][2] is None
    assert isinstance(seen[3][2], dict)
    assert seen[3][2].get("E2E_USE_PLAYWRIGHT") == "1"
    assert seen[3][2].get("E2E_HEADLESS") == "1"
    assert seen[3][2].get("E2E_OPEN_BROWSER") == "0"


def test_pr_pre_push_exits_on_first_failing_step(monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path):
    repo_root = tmp_path / "repo"
    repo_root.mkdir(parents=True)
    monkeypatch.setattr(_scripts, "_REPO_ROOT", repo_root)

    calls: list[list[str]] = []

    class _Done:
        def __init__(self, code: int):
            self.returncode = code

    def _fake_run(cmd, cwd, env=None):
        calls.append(list(cmd))
        if cmd[:3] == ["uv", "run", "validate-examples"]:
            return _Done(2)
        return _Done(0)

    monkeypatch.setattr(_scripts.subprocess, "run", _fake_run)

    with pytest.raises(SystemExit) as ex:
        _scripts.pr_pre_push()
    assert ex.value.code == 2
    assert calls == [
        ["uv", "run", "check-syntax"],
        ["uv", "run", "validate-examples"],
    ]
