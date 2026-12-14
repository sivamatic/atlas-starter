"""Optional stretch (not graded): stop a model that repeats itself, and hand over a note.

Run:  pytest -m stretch   (needs your agent loop first: pytest -m agent)
With ATLAS_STOP_ON_REPEAT=1, the same tool calls twice in a row stop the run with
stop_reason "repeated". Every "repeated" or "max_steps" stop returns a hand-off note:
{"expected", "saw", "tried"}, the same three lines as the check loop lesson (u2-l3b).
"""
import pytest

from tests.test_agent import answer, no_network, run_scripted, tool_call  # noqa: F401  (no_network is an autouse fixture)

pytestmark = pytest.mark.stretch


def test_same_tool_call_twice_stops_as_repeated():
    looping = [tool_call('{"service": "vpn"}', id="c%d" % i) for i in range(10)]
    out, live = run_scripted(*looping, ATLAS_MAX_STEPS=6, ATLAS_STOP_ON_REPEAT=1)
    assert out["stop_reason"] == "repeated" and out["answer"] is None
    assert out["steps"] == 2 and live.calls == 2
    note = out["handoff"]
    assert set(note) == {"expected", "saw", "tried"}
    assert "check_status" in note["saw"] and "vpn" in note["saw"]
    assert all(isinstance(v, str) and v for v in note.values())


def test_different_arguments_are_not_a_repeat():
    out, _ = run_scripted(tool_call('{"service": "printer"}'), tool_call('{"service": "vpn"}', id="c2"),
                          answer("INC-2041. Use US-East."), ATLAS_STOP_ON_REPEAT=1)
    assert out["stop_reason"] == "answered" and out["steps"] == 3


def test_repeat_stop_is_off_by_default_and_max_steps_hands_over():
    out, live = run_scripted(*[tool_call('{"service": "vpn"}', id="c%d" % i) for i in range(10)], ATLAS_MAX_STEPS=3)
    assert out["stop_reason"] == "max_steps" and live.calls == 3
    assert set(out["handoff"]) == {"expected", "saw", "tried"}
