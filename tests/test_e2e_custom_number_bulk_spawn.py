from __future__ import annotations

import pytest


@pytest.mark.e2e
def test_bulk_custom_number_spawns_multiple_number_pills_in_list_context(http_post_json):
    http_post_json("/e2e/apply", {"action": "clear"})
    # Build a list line.
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "kw-list"})

    # Bulk input into a custom-number pill should spawn multiple pills.
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "1 2 3"})

    st = http_post_json("/e2e/state", {})
    line0 = st.get("lines", [[]])[0]
    labels = [p.get("label") for p in line0]

    # After spawning, we expect list + three numeric pills.
    assert labels[:1] == ["list"]
    assert labels[1:4] == ["1", "2", "3"]


@pytest.mark.e2e
def test_bulk_custom_number_trims_to_remaining_list_capacity(http_post_json):
    http_post_json("/e2e/apply", {"action": "clear"})
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "kw-list"})

    # Pre-fill 6 elements using a single bulk insert (more robust than multiple
    # append_pill calls, which can be rejected by expression-completeness rules).
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "1 2 3 4 5 6"})

    # Now bulk input of 3 should be trimmed to 1.
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "7 8 9"})

    st = http_post_json("/e2e/state", {})
    line0 = st.get("lines", [[]])[0]
    labels = [p.get("label") for p in line0]

    # list + 7 numbers total.
    assert labels[0] == "list"
    assert labels[1:] == ["1", "2", "3", "4", "5", "6", "7"]


@pytest.mark.e2e
def test_bulk_custom_number_spawns_via_palette_double_click_into_last_interacted_line(http_post_json):
    http_post_json("/e2e/apply", {"action": "clear"})
    http_post_json("/e2e/apply", {"action": "append_line"})

    # Line 0: list
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "kw-list"})
    # Line 1: list
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 1, "pill_id": "kw-list"})

    # Set palette state for num-custom to a bulk list, then double-click.
    http_post_json("/e2e/apply", {"action": "set_palette_state", "pill_id": "num-custom", "label": "1 2 3"})
    http_post_json("/e2e/apply", {"action": "set_last_interacted_line", "line_idx": 1})
    http_post_json("/e2e/apply", {"action": "double_click_palette", "pill_id": "num-custom"})

    st = http_post_json("/e2e/state", {})
    line1 = st.get("lines", [[], []])[1]
    labels = [p.get("label") for p in line1]

    assert labels[:1] == ["list"]
    assert labels[1:4] == ["1", "2", "3"]


@pytest.mark.e2e
def test_bulk_custom_number_trims_via_palette_double_click_in_list_context(http_post_json):
    http_post_json("/e2e/apply", {"action": "clear"})
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "kw-list"})

    # Pre-fill 6 elements: remaining capacity = 1.
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "1 2 3 4 5 6"})

    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "7 8 9"})
    http_post_json("/e2e/apply", {"action": "set_last_interacted_line", "line_idx": 0})
    http_post_json("/e2e/apply", {"action": "double_click_palette", "pill_id": "num-custom"})

    st = http_post_json("/e2e/state", {})
    line0 = st.get("lines", [[]])[0]
    labels = [p.get("label") for p in line0]

    assert labels[0] == "list"
    assert labels[1:] == ["1", "2", "3", "4", "5", "6", "7"]


@pytest.mark.e2e
def test_inline_edit_num_custom_bulk_is_rejected_on_blur(http_post_json):
    http_post_json("/e2e/apply", {"action": "clear"})
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "kw-list"})
    # Start with a single custom number pill.
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "1"})

    # Simulate editing the existing pill to a bulk list (unvalidated), then blur/commit.
    # In-builder num-custom is single-value only, so this must fail.
    http_post_json("/e2e/apply", {"action": "set_pill_label_unvalidated", "line_idx": 0, "pill_idx": 1, "label": "2 3 4"})
    # E2E hook returns HTTP 400 on invalid action/commit.
    with pytest.raises(AssertionError):
        http_post_json("/e2e/apply", {"action": "commit_custom_number_blur", "line_idx": 0, "pill_idx": 1})

    st = http_post_json("/e2e/state", {})
    line0 = st.get("lines", [[]])[0]
    labels = [p.get("label") for p in line0]

    assert labels[:1] == ["list"]
    # Label should remain as the unvalidated edit (the blur commit failed).
    assert labels[1:] == ["2 3 4"]


@pytest.mark.e2e
def test_inline_edit_num_custom_bulk_edit_does_not_trim_or_expand(http_post_json):
    http_post_json("/e2e/apply", {"action": "clear"})
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "kw-list"})

    # Pre-fill 7 elements (full list).
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "0 4 1 4 5 4 5"})

    # Bulk-edit one existing element to '6 7 8'. Builder editing is single-value only,
    # so commit must fail and no trimming/expansion occurs.
    http_post_json("/e2e/apply", {"action": "set_pill_label_unvalidated", "line_idx": 0, "pill_idx": 3, "label": "6 7 8"})
    with pytest.raises(AssertionError):
        http_post_json("/e2e/apply", {"action": "commit_custom_number_blur", "line_idx": 0, "pill_idx": 3})

    st = http_post_json("/e2e/state", {})
    line0 = st.get("lines", [[]])[0]
    labels = [p.get("label") for p in line0]

    assert labels[0] == "list"
    assert len(labels[1:]) == 7
    # pill_idx=3 is the 3rd element after the 'list' pill.
    # The edited pill holds the unvalidated bulk string because commit failed.
    assert labels[1:] == ["0", "4", "6 7 8", "4", "5", "4", "5"]


@pytest.mark.e2e
def test_beginner_mode_range_incremental_end_is_autocorrected_to_start_plus_7(http_post_json):
    http_post_json("/e2e/apply", {"action": "clear"})
    http_post_json("/e2e/apply", {"action": "set_beginner_mode", "enabled": True})

    # Build incrementally: (range 5 20) -> should become (range 5 12)
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "func-range"})
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "5"})
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "20"})

    st = http_post_json("/e2e/state", {})
    line0 = st.get("lines", [[]])[0]
    labels = [p.get("label") for p in line0]

    assert labels[:3] == ["range", "5", "12"]


@pytest.mark.e2e
def test_beginner_mode_range_bulk_triplet_autocorrects_end_with_step(http_post_json):
    http_post_json("/e2e/apply", {"action": "clear"})
    http_post_json("/e2e/apply", {"action": "set_beginner_mode", "enabled": True})

    # Bulk triplet: (range 2 25 3) -> end should normalize to start + 7*step = 23
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "func-range"})
    http_post_json("/e2e/apply", {"action": "append_pill", "line_idx": 0, "pill_id": "num-custom", "label": "2 25 3"})

    st = http_post_json("/e2e/state", {})
    line0 = st.get("lines", [[]])[0]
    labels = [p.get("label") for p in line0]

    assert labels[:4] == ["range", "2", "23", "3"]
