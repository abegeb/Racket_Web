from __future__ import annotations

import re
from typing import Iterable, Dict, List, Optional

"""Run-mode capability and step-construction helpers.

Purpose:
- Decide run eligibility from evaluation + trace/list capability signals.
- Convert parsed trace events into normalized animation steps and bundles.
- Resolve deterministic play-start behavior for media controls.

Linked usage:
- Invoked by `src/main.py` run-mode entry and sequence controls.
- Consumed with `run_trace_adapter.bundles_to_legacy_steps` for renderer input.

Traceability:
- REQ-UI-POL-003/004: run entry policy.
- REQ-CORE-FUNC-010: capability-based run gating.
- REQ-UI-FUNC-029/030: deterministic play index and control semantics.
"""


def evaluation_has_result_text(eval_status_text: str) -> bool:
    """Return True iff the Evaluation Status contains a result.

    Requirement: Evaluation Status contains the substring "Result:".
    """

    return "Result:" in str(eval_status_text or "")


def defines_list(program_lines: list[list[dict]]) -> bool:
    """Return True iff at least one list expression is defined in the builder.

    Requirement:
    - The builder contains a "define" line whose expression contains a
      supported list-expression source: `list`, `range`, or `'()`.

    This is done on the builder representation (list of pill dicts per line)
    rather than on generated code strings.
    """

    for line in program_lines or []:
        if not line:
            continue

        if not _line_starts_with_define(line):
            continue

        expr_pills = line[1:]
        if _contains_list_expression_pill(expr_pills):
            return True

    return False


def _line_starts_with_define(line: list[dict]) -> bool:
    """Return True when a builder line starts with the define head pill."""

    first = line[0] if line else None
    if not isinstance(first, dict):
        return False

    pill_id = str(first.get("id") or "")
    label = str(first.get("label") or "")

    # Prefer id match; fall back to label to be robust if ids differ.
    return pill_id == "kw-define" or label == "define"


def _contains_list_expression_pill(pills: Iterable[dict]) -> bool:
    """Return True when pills contain a list-expression source marker."""

    for pill in pills:
        if not isinstance(pill, dict):
            continue

        pill_id = str(pill.get("id") or "")
        label = str(pill.get("label") or "")

        if pill_id == "kw-list" or label in {"list", "range", "'()"}:
            return True

    return False


_ANIMATABLE_LEGACY_STEP_TYPES = {
    "range",
    "map",
    "filter",
    "sort",
    "take",
    "cons",
    "first",
    "rest",
    "empty?",
    "foldl",
    "foldr",
    "display",
    "list",
}

_LIST_LIKE_RESULT_RE = re.compile(r"^'?\(.*\)$")


def has_animatable_legacy_steps(legacy_steps: list[dict] | None) -> bool:
    """Return True when at least one legacy step maps to an animatable op."""

    for step in legacy_steps or []:
        if not isinstance(step, dict):
            continue
        step_type = str(step.get("type") or "").strip()
        if step_type in _ANIMATABLE_LEGACY_STEP_TYPES:
            return True
    return False


def result_looks_list_like(result_text: str) -> bool:
    """Heuristically detect Racket list-like result text for fallback animation."""

    text = str(result_text or "").strip()
    if not text:
        return False
    return bool(_LIST_LIKE_RESULT_RE.match(text))


def can_enter_run_mode(
    eval_status_text: str,
    *,
    legacy_steps: list[dict] | None,
    result_text: str,
) -> bool:
    """Return True when Run mode can start based on evaluation + animatable capability.

    Policy:
    - Evaluation Status must contain "Result:".
    - Then either:
      - trace-to-legacy mapping produced at least one animatable step, or
      - the final evaluated result is list-like and can be shown via display fallback.
    """

    if not evaluation_has_result_text(eval_status_text):
        return False
    if has_animatable_legacy_steps(legacy_steps):
        return True
    return result_looks_list_like(result_text)


def resolve_play_start_index(current_idx: int, total_steps: int, paused_at_event_end: bool) -> int:
    """Return the next index when the learner presses Play.

    Behavior:
    - If playback was auto-paused at an event boundary, advance to the next event.
    - If already on the last event at that boundary, wrap to the first event.
    - If not at an event boundary, keep the current index (including the last event).
    """

    total = max(0, int(total_steps or 0))
    if total <= 0:
        return 0

    idx = max(0, min(int(current_idx or 0), total - 1))
    if paused_at_event_end:
        return 0 if idx >= (total - 1) else idx + 1
    return idx


_ANIMATED_FUNCTIONS = {
    "range",
    "map",
    "filter",
    "sort",
    "take",
    "cons",
    "first",
    "rest",
    "empty?",
    "foldl",
    "foldr",
    "display",
    "list",
}

_STEP_ACCENTS = {
    "call": "#1e88e5",  # blue
    "return": "#2e7d32",  # green
    "output": "#424242",  # gray
}

_DEFAULT_WRAPPER_PREFIX = "rl-"


def create_sequence_state() -> dict:
    """Return default run-sequence state container used by UI controls."""

    return {
        "steps": [],
        "container": None,
        "single_step_mode": True,
        "current_idx": 0,
        "playing": False,
        "rendering": False,
        "play_task": None,
        "result_text": "",
        "resize_epoch": 0,
        "auto_pause_pulse": 0,
        "render_epoch": 0,
        "paused": False,
        "paused_at_event_end": False,
    }


def reset_sequence_playback_flags(sequence_state: dict) -> None:
    """Reset paused boundary flags in place without forcing play state."""

    sequence_state["paused"] = False
    sequence_state["paused_at_event_end"] = False


def normalize_fn_name(raw_fn: Optional[str], wrapper_prefix: str = _DEFAULT_WRAPPER_PREFIX) -> str:
    """Strip wrapper prefix from traced function names for UI presentation."""

    raw = str(raw_fn or "")
    if wrapper_prefix and raw.startswith(wrapper_prefix):
        return raw[len(wrapper_prefix) :]
    return raw


def build_animation_steps(
    trace: Optional[Dict],
    *,
    wrapper_prefix: str = _DEFAULT_WRAPPER_PREFIX,
    trace_meta: Optional[Dict] = None,
) -> Dict:
    """Convert parsed trace into ordered animation steps.

    Returns a dict with `steps` (ordered list) and `result_text` (joined non-trace output).
    Each step carries `kind` (call/return/output), `fn` (normalized), `raw_fn`,
    `op_tag` (if the fn is one of the animated built-ins), `text` (display-friendly),
    and `accent` (a hex color string for UI badges).
    A deterministic fallback step is produced if no trace events are available.
    """

    trace = trace or {}
    events: List[Dict] = list(trace.get("trace_events") or [])
    steps: List[Dict] = []
    result_text = str(trace.get("result") or "")

    wrappers = set((trace_meta or {}).get("wrappers") or [])

    for ev in events:
        direction = ev.get("direction")
        if direction not in {"call", "return", "output"}:
            continue

        raw_fn = ev.get("fn") if isinstance(ev, dict) else None
        base_fn = normalize_fn_name(raw_fn, wrapper_prefix)
        op_tag = base_fn if base_fn in _ANIMATED_FUNCTIONS else None

        args = ev.get("args") if isinstance(ev, dict) else None
        result_val = ev.get("result") if isinstance(ev, dict) else None

        if direction == "call":
            arg_text = " ".join(args) if args else ""
            fn_label = op_tag or base_fn or "call"
            display_text = f"{fn_label} called" + (f" with {arg_text}" if arg_text else "")
        elif direction == "return":
            fn_label = op_tag or base_fn or "return"
            display_text = f"{fn_label} returned {result_val or '(no value)'}"
        else:
            text = ev.get("text") if isinstance(ev, dict) else None
            display_text = f"output: {text or ''}".strip()
            base_fn = base_fn or "output"
            op_tag = op_tag or (base_fn if base_fn in wrappers else None)

        steps.append(
            {
                "kind": direction,
                "fn": base_fn,
                "raw_fn": raw_fn or "",
                "op_tag": op_tag,
                "text": display_text,
                "args": args or [],
                "result": result_val,
                "accent": _STEP_ACCENTS.get(direction, "#424242"),
            }
        )

    if not steps:
        fallback_text = result_text or "Trace unavailable; showing evaluation result only."
        steps.append(
            {
                "kind": "output",
                "fn": "output",
                "raw_fn": "",
                "op_tag": None,
                "text": fallback_text,
                "accent": _STEP_ACCENTS.get("output", "#424242"),
            }
        )

    return {"steps": steps, "result_text": result_text}


# ---------------------------------------------------------------------------
# Step bundling — groups flat trace steps into operation bundles for fluid
# animation.  Each bundle represents one top-level operation (filter, map,
# fold, etc.) and contains pre-collected sub-step results so the animation
# coroutine can iterate through them in a single continuous scene.
# ---------------------------------------------------------------------------

_MULTI_STEP_OPS = {"filter", "map", "foldl", "foldr"}


def bundle_animation_steps(steps: List[Dict]) -> List[Dict]:
    """Post-process flat trace steps into operation bundles.

    A *bundle* is a dict with:
        ``op``          – the operation name (``"filter"``, ``"map"``, …)
        ``kind``        – ``"bundle"`` for multi-step, or original kind for simple
        ``call_step``   – the opening call step dict
        ``return_step`` – the closing return step dict (may be ``None``)
        ``sub_steps``   – ordered list of inner call/return step dicts
        ``text``        – human-readable summary
        ``accent``      – badge color
        ``args``        – args from the call step
        ``result``      – result from the return step

    Simple (non-multi-step) operations are wrapped in a trivial bundle with
    ``sub_steps == []``.
    """

    bundles: List[Dict] = []
    i = 0
    n = len(steps)

    while i < n:
        step = steps[i]
        fn = step.get("op_tag") or step.get("fn") or ""
        kind = step.get("kind")

        # Multi-step operation: collect everything until the matching return.
        if kind == "call" and fn in _MULTI_STEP_OPS:
            call_step = step
            sub_steps: List[Dict] = []
            return_step = None
            depth = 1
            j = i + 1

            while j < n and depth > 0:
                s = steps[j]
                s_fn = s.get("op_tag") or s.get("fn") or ""
                s_kind = s.get("kind")

                if s_kind == "call" and s_fn == fn:
                    depth += 1
                elif s_kind == "return" and s_fn == fn:
                    depth -= 1
                    if depth == 0:
                        return_step = s
                        j += 1
                        break

                sub_steps.append(s)
                j += 1

            args = call_step.get("args") or []
            result = (return_step or {}).get("result")
            bundles.append({
                "op": fn,
                "kind": "bundle",
                "call_step": call_step,
                "return_step": return_step,
                "sub_steps": sub_steps,
                "args": args,
                "result": result,
                "text": call_step.get("text", f"{fn} (multi-step)"),
                "accent": call_step.get("accent", "#1e88e5"),
            })
            i = j
            continue

        # Simple single-step operation (range, cons, first, rest, …).
        # If this is a "call" and the very next step is the matching "return",
        # merge them into one bundle so they show as a single animation frame.
        if kind == "call" and (i + 1) < n:
            next_step = steps[i + 1]
            next_fn = next_step.get("op_tag") or next_step.get("fn") or ""
            next_kind = next_step.get("kind")
            if next_fn == fn and next_kind == "return":
                bundles.append({
                    "op": fn,
                    "kind": kind or "output",
                    "call_step": step,
                    "return_step": next_step,
                    "sub_steps": [],
                    "args": step.get("args") or [],
                    "result": next_step.get("result"),
                    "text": step.get("text", ""),
                    "accent": step.get("accent", "#424242"),
                })
                i += 2
                continue

        bundles.append({
            "op": fn,
            "kind": kind or "output",
            "call_step": step if kind == "call" else None,
            "return_step": step if kind == "return" else None,
            "sub_steps": [],
            "args": step.get("args") or [],
            "result": step.get("result"),
            "text": step.get("text", ""),
            "accent": step.get("accent", "#424242"),
        })
        i += 1

    return bundles
