"""Maintainer gate for the starter repo. It uses the same rule as the browser labs' checker.

  - The starter must fail each milestone's tests (pytest -m <milestone> exits 1).
  - The starter plus the worked solutions must pass them (exit 0).
Milestones are the folders in solutions/, in the order of apply_solutions.ORDER:
week0, week3, ingest, agent, week4, week5, week6, then any extra folder (such as task).
Solutions are applied **cumulatively** (adding up): checking week5 also applies week0, week3, ingest, agent and week4.
Then it checks that every liveN alias in conftest.py selects tests, and that a milestone with no tests
is reported instead of passing quietly. Finally the whole suite runs once on the fully solved build.

  python tools/check_starter.py

This is for maintainers. Learners run pytest -m <milestone> on their own code (see .github/workflows/ci.yml).
"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import apply_solutions  # noqa: E402

ROOT = apply_solutions.ROOT
WEEKS = apply_solutions.weeks()
NO_TESTS = 5   # pytest's exit code when the marker selects nothing


def pytest(cwd: Path, marker: str | None, *extra: str) -> int:
    args = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *extra] + (["-m", marker] if marker else [])
    return subprocess.run(args, cwd=cwd, capture_output=True, text=True).returncode


def live_aliases() -> list[str]:
    sys.path.insert(0, str(ROOT))
    import conftest  # noqa: E402
    return sorted(conftest.LIVE_WEEKS)


def main() -> int:
    ok = True
    for week in WEEKS:
        starter = pytest(ROOT, week)
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "repo"
            apply_solutions.build(work, upto=week)
            solved = pytest(work, week)
        print("%s: starter %s, solution %s" % (
            week,
            "fails (good)" if starter == 1 else ("has NO TESTS" if starter == NO_TESTS else "UNEXPECTED exit %d" % starter),
            "passes" if solved == 0 else "FAILS (exit %d)" % solved))
        ok = ok and starter == 1 and solved == 0
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "repo"
        apply_solutions.build(work)
        full = pytest(work, None)
        empty = [a for a in live_aliases() if pytest(work, a, "--collect-only") == NO_TESTS]
    print("all milestones: full suite on the solved build %s" % ("passes" if full == 0 else "FAILS"))
    print("live aliases: %s" % ("every one selects tests" if not empty else "NO TESTS for " + ", ".join(empty)
                                 + " (fine only while that milestone is still being written)"))
    return 0 if ok and full == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
