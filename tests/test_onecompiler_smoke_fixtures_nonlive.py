from __future__ import annotations

import json
from pathlib import Path

import pytest

from racket_list.core import parse_onecompiler_response_data
from racket_list.run_mode import build_animation_steps, bundle_animation_steps
from racket_list.run_trace_adapter import bundles_to_legacy_steps

_FIXTURE_PATH = Path(__file__).parent / "fixtures" / "onecompiler_trace_smoke_snapshots.json"


def _load_fixture_cases() -> list[dict]:
    raw = _FIXTURE_PATH.read_text(encoding="utf-8")
    data = json.loads(raw)
    assert isinstance(data, list)
    return data


def _legacy_steps_from_trace_stdout(trace_stdout: str) -> list[dict]:
    parsed = parse_onecompiler_response_data({"stdout": trace_stdout}, parse_trace=True)
    assert parsed["isValid"] is True
    built = build_animation_steps(parsed["trace"], wrapper_prefix="rl-", trace_meta={"wrappers": set()})
    bundles = bundle_animation_steps(built["steps"])
    return bundles_to_legacy_steps(bundles, wrapper_prefix="rl-")


@pytest.mark.parametrize("case", _load_fixture_cases(), ids=lambda c: c["id"])
def test_smoke_fixture_schema_contract(case: dict):
    assert isinstance(case.get("id"), str) and case["id"].strip()
    assert isinstance(case.get("group"), str) and case["group"].strip()
    assert isinstance(case.get("example"), str) and case["example"].strip()
    assert isinstance(case.get("onecompiler_source"), str) and case["onecompiler_source"].strip()
    assert isinstance(case.get("trace_stdout"), str) and case["trace_stdout"].strip()

    expected = case.get("expected")
    assert isinstance(expected, dict)
    assert isinstance(expected.get("types"), list) and expected["types"]
    assert isinstance(expected.get("first_step"), dict)


@pytest.mark.parametrize("case", _load_fixture_cases(), ids=lambda c: c["id"])
def test_smoke_fixture_nonlive_pipeline_contract(case: dict):
    legacy_steps = _legacy_steps_from_trace_stdout(case["trace_stdout"])

    expected = case["expected"]
    expected_types = expected["types"]
    assert [step.get("type") for step in legacy_steps] == expected_types

    first_step_expectations = expected["first_step"]
    first_step_actual = legacy_steps[0]
    for key, expected_value in first_step_expectations.items():
        assert first_step_actual.get(key) == expected_value
