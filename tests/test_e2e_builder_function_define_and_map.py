import pytest


def _kw(label: str) -> dict:
    return {"category": "keyword", "label": label}


def _var(name: str) -> dict:
    return {"category": "variable", "label": name}


def _op(op: str) -> dict:
    return {"category": "operator", "label": op}



pytestmark = [pytest.mark.e2e]


def _apply(http_post_json, payload: dict) -> dict:
    res = http_post_json("/e2e/apply", payload)
    assert res.get("ok") is True, f"E2E apply failed: payload={payload!r} res={res!r}"
    return res


def _append(http_post_json, line_idx: int, pill_id: str, label=None) -> None:
    payload = {"action": "append_pill", "line_idx": line_idx, "pill_id": pill_id}
    if label is not None:
        payload["label"] = label
    _apply(http_post_json, payload)


def test_builder_can_create_function_define_and_map_hook_only(http_post_json) -> None:
    """Regression: build real Racket forms via the expression builder.

    Verifies:
    - (define (item x) (* x x))
    - (map item (list 1 2 3 4 5))
    - (foldr + 0 (map item (list 1 2 3 4 5)))

    This uses the E2E HTTP hook (PR-safe, no Playwright required).
    """

    _apply(http_post_json, {"action": "clear"})

    # Ensure this test exercises a known-good validator build.
    # (If this fails, the hooks aren't aligned with validate_program semantics.)
    from racket_list.rules import validate_program
    assert validate_program(
        [
            [_kw("define"), _var("item"), _var("x"), _op("*"), _var("x"), _var("x")],
            [
                {"category": "function", "label": "map"},
                _var("item"),
                _kw("list"),
                {"category": "number", "label": "1"},
            ],
        ]
    ).ok

    # Line 0: define function item.
    _append(http_post_json, 0, "kw-define")

    # Function name: item (custom var)
    _append(http_post_json, 0, "var-custom", label="item")

    # Param: x (use a custom var so it's non-terminal and treated as a parameter)
    _append(http_post_json, 0, "var-custom", label="x")

    # Body: (* x x)
    _append(http_post_json, 0, "op-plus", label="*")
    _append(http_post_json, 0, "var-custom", label="x")
    _append(http_post_json, 0, "var-custom", label="x")

    # Line 1: (map item (list 1 2 3 4 5))
    _apply(http_post_json, {"action": "append_line"})
    _append(http_post_json, 1, "func-map")
    _append(http_post_json, 1, "var-custom", label="item")
    _append(http_post_json, 1, "kw-list")
    _append(http_post_json, 1, "num-custom", label="1")
    _append(http_post_json, 1, "num-custom", label="2")
    _append(http_post_json, 1, "num-custom", label="3")
    _append(http_post_json, 1, "num-custom", label="4")
    _append(http_post_json, 1, "num-custom", label="5")

    # Line 2: (foldr + 0 (map item (list 1 2 3 4 5)))
    _apply(http_post_json, {"action": "append_line"})
    _apply(http_post_json, {"action": "set_last_interacted_line", "line_idx": 2})
    _append(http_post_json, 2, "func-foldr")
    _append(http_post_json, 2, "op-plus", label="+")
    _append(http_post_json, 2, "num-0")
    _append(http_post_json, 2, "func-map")
    _append(http_post_json, 2, "var-custom", label="item")
    _append(http_post_json, 2, "kw-list")
    _append(http_post_json, 2, "num-custom", label="1")
    _append(http_post_json, 2, "num-custom", label="2")
    _append(http_post_json, 2, "num-custom", label="3")
    _append(http_post_json, 2, "num-custom", label="4")
    _append(http_post_json, 2, "num-custom", label="5")

    state = http_post_json("/e2e/state", {})
    code = (state.get("code_view") or "").strip()

    if not code:
        raise AssertionError(
            "E2E state did not include derived code_view. "
            f"Keys={sorted(state.keys())}; lines={state.get('lines')!r}"
        )

    # NOTE: The builder emits real Racket for function define:
    # (define (item x) (* x x))
    assert "(define (item x) (* x x))" in code
    assert "(map item (list 1 2 3 4 5))" in code
    assert "(foldr + 0 (map item (list 1 2 3 4 5)))" in code
