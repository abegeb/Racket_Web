from __future__ import annotations

import pytest


pytestmark = [pytest.mark.e2e]


def _apply(http_post_json, payload: dict) -> dict:
    res = http_post_json("/e2e/apply", payload)
    assert res.get("ok") is True, (payload, res)
    return res


def _animation_state(http_post_json) -> dict:
    st = http_post_json("/e2e/state", {})
    assert st.get("ok") is True
    return dict(st.get("animation") or {})


def test_e2e_run_sequence_play_pause_transitions_in_run_mode(http_post_json):
    _apply(http_post_json, {"action": "set_mode", "mode": "run"})

    # Branch: rendering active -> toggle to paused.
    _apply(
        http_post_json,
        {
            "action": "set_sequence_steps",
            "count": 3,
            "playing": False,
            "rendering": True,
            "paused": False,
        },
    )
    _apply(http_post_json, {"action": "sequence_play_pause"})
    s1 = _animation_state(http_post_json)
    assert s1.get("rendering") is True
    assert s1.get("paused") is True
    assert s1.get("playing") is False

    # Branch: rendering + paused -> resume.
    _apply(http_post_json, {"action": "sequence_play_pause"})
    s2 = _animation_state(http_post_json)
    assert s2.get("rendering") is True
    assert s2.get("paused") is False
    assert s2.get("playing") is True

    # Branch: currently playing (not rendering) -> stop to idle.
    _apply(
        http_post_json,
        {
            "action": "set_sequence_steps",
            "count": 3,
            "playing": True,
            "rendering": False,
            "paused": False,
        },
    )
    _apply(http_post_json, {"action": "sequence_play_pause"})
    s3 = _animation_state(http_post_json)
    assert s3.get("playing") is False
    assert s3.get("paused") is False


def test_e2e_run_sequence_navigation_updates_index_when_idle(http_post_json):
    _apply(http_post_json, {"action": "set_mode", "mode": "run"})
    _apply(http_post_json, {"action": "set_sequence_steps", "count": 4})

    s0 = _animation_state(http_post_json)
    assert int(s0.get("current_idx") or 0) == 0
    assert int(s0.get("steps_count") or 0) == 4

    _apply(http_post_json, {"action": "sequence_next"})
    s1 = _animation_state(http_post_json)
    assert int(s1.get("current_idx") or 0) == 1

    _apply(http_post_json, {"action": "sequence_back"})
    s2 = _animation_state(http_post_json)
    assert int(s2.get("current_idx") or 0) == 0
