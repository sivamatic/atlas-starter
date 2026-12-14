"""Build a solved copy of the repo: the starter plus every worked solution, applied in week order.

  python tools/apply_solutions.py OUT_DIR             all weeks
  python tools/apply_solutions.py OUT_DIR --upto week4

Who uses it:
  - check_starter.py.
  - CI. The eval gate runs on the solved build.
  - The Dockerfile, when you pass the build arg APPLY_SOLUTIONS=1.
Learners do not need it. Your own atlas/ folder becomes the solved build as you finish each week.
"""
import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_IGNORE = shutil.ignore_patterns(".venv", ".venv-x64", "__pycache__", ".pytest_cache", "var", ".env", "reports")


def IGNORE(folder, names):
    """The usual junk, plus an estate's build/ folder (tens of MB, rebuilt by tools/estate.py, never needed by tests)."""
    skip = set(_IGNORE(folder, names))
    if "build" in names and "estate.yaml" in names:
        skip.add("build")
    return skip


# The core milestones, in the order the live weeks teach them. Each may build on the ones before it
# (week 6 tests call /v1/chat, so the agent loop comes first; ingest tests load the curated KB with week3's retrieval).
ORDER = ["week0", "week3", "ingest", "agent", "week4", "week5", "week6"]


def weeks() -> list[str]:
    """The core milestones in ORDER, then any other milestone folder (such as task) by name."""
    found = {p.name for p in (ROOT / "solutions").iterdir() if p.is_dir() and p.name != "__pycache__"}
    return [w for w in ORDER if w in found] + sorted(found - set(ORDER))


def apply(target: Path, upto: str | None = None) -> list[str]:
    """Copy solutions/<week>/**/*.py over target/atlas for every week up to and including upto.

    Sub-folders keep their place: solutions/ingest/ingest/clean.py replaces atlas/ingest/clean.py.
    """
    all_weeks = weeks()
    chosen = all_weeks[:all_weeks.index(upto) + 1] if upto else all_weeks
    for week in chosen:
        src = ROOT / "solutions" / week
        for f in sorted(src.rglob("*.py")):
            if "__pycache__" in f.parts:
                continue
            dest = Path(target) / "atlas" / f.relative_to(src)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(f, dest)
    return chosen


def build(out: Path, upto: str | None = None) -> list[str]:
    """Copy the repo to out (which must not exist) and apply solutions."""
    shutil.copytree(ROOT, out, ignore=IGNORE)
    return apply(out, upto)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("out", help="directory to create, or '.' to apply in place (only inside a throwaway copy)")
    p.add_argument("--upto", help="last week to apply, e.g. week4")
    a = p.parse_args(argv)
    if a.out == ".":
        applied = apply(Path.cwd(), a.upto)
    else:
        applied = build(Path(a.out), a.upto)
    print("applied " + ", ".join(applied))
    return 0


if __name__ == "__main__":
    sys.exit(main())
