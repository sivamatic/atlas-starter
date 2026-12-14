"""Live-week aliases for the milestone markers, so the class can say "run pytest -m live3".

The milestone markers (week0, week3, agent, ...) stay the real names: test files, solutions/ and
tools/check_starter.py all use them. This hook only adds a liveN marker next to them.
"""
import pytest

LIVE_WEEKS = {
    "live1": ("week0", "task"),
    "live2": ("week3", "ingest", "pg"),
    "live3": ("agent",),
    "live4": ("week4", "week6"),
    "live5": ("week5", "deploy"),
    "live6": ("pack",),
}


def pytest_collection_modifyitems(config, items):
    for item in items:
        have = {m.name for m in item.iter_markers()}
        for alias, milestones in LIVE_WEEKS.items():
            if have.intersection(milestones):
                item.add_marker(getattr(pytest.mark, alias))
