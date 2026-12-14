"""Start a pod pack from the template, and check that a pack is well formed.

  python tools/new_example.py my-pack            copy examples/_template to examples/my-pack
  python tools/new_example.py --check my-pack    check examples/my-pack (see the rules below)
  python tools/new_example.py --check --all      check every pack in examples/
  python tools/new_example.py --check data --min-golden 30
                                                 check any data folder (here Atlas's own data/), with a
                                                 higher bar for the golden set (the u4-p rubric asks for 30+)

The rules --check applies (examples/_template/README.md explains each one):
  1. Every kb/*.md document has front matter with a non-empty acl: line.
  2. golden.json has at least 10 cases (or --min-golden N), with unique ids.
  3. Every golden case's source exists: expect_docs and forbidden_docs name files in kb/,
     and the user is in users.json.
  4. users.json exists. A pack in examples/ also needs system_prompt.txt and refusal.txt.
  5. Every email address uses a reserved test domain: example.com, example.org, example.net,
     or a made-up domain ending in .example or .test (the same list as tools/scan_data.py).
  6. A pack in examples/ has a README.md that says "Synthetic data, made for this course."
It does not run the model. The eval gate does that:  python tools/eval_gate.py --data-dir examples/my-pack
Exit codes: 0 ok, 1 the check found problems, 2 usage error.
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import scan_data  # noqa: E402  (the single list of safe email domains)

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"
TEMPLATE = EXAMPLES / "_template"
MIN_CASES = 10
NAME = re.compile(r"^[a-z0-9][a-z0-9-]{1,40}$")
FRONT = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+)")
TEXT = {".md", ".json", ".jsonl", ".txt"}
SYNTHETIC = "Synthetic data, made for this course."


def packs() -> list[str]:
    """Every folder in examples/ with a golden.json, including _template."""
    return sorted(p.name for p in EXAMPLES.iterdir() if (p / "golden.json").exists())


def check(pack: Path, min_golden: int = MIN_CASES, is_pack: bool = True) -> list[str]:
    """Return the problems in one pack. An empty list means it passes.

    is_pack=False checks a plain data folder such as data/: no README, prompt files optional."""
    pack = Path(pack)
    problems = []
    needed = ("users.json", "system_prompt.txt", "refusal.txt", "golden.json") if is_pack else ("users.json", "golden.json")
    for f in needed:
        if not (pack / f).is_file():
            problems.append("missing " + f)
    if is_pack:
        readme = pack / "README.md"
        if not readme.is_file() or SYNTHETIC not in readme.read_text(encoding="utf-8"):
            problems.append('README.md must say "%s"' % SYNTHETIC)
    docs = sorted((pack / "kb").glob("*.md"))
    if not docs:
        problems.append("no documents in kb/")
    for d in docs:
        m = FRONT.match(d.read_text(encoding="utf-8"))
        acl = re.search(r"^acl:[ \t]*(.*)$", m.group(1), re.M) if m else None
        if not m:
            problems.append("kb/%s: no front matter (the block between two --- lines)" % d.name)
        elif not acl or not [g for g in acl.group(1).split(",") if g.strip()]:
            problems.append("kb/%s: no acl: line, or it names no group" % d.name)
    doc_ids = {d.stem for d in docs}
    users = {}
    if (pack / "users.json").is_file():
        try:
            users = json.loads((pack / "users.json").read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            problems.append("users.json is not valid JSON: %s" % e)
    cases = []
    if (pack / "golden.json").is_file():
        try:
            cases = json.loads((pack / "golden.json").read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            problems.append("golden.json is not valid JSON: %s" % e)
    if len(cases) < min_golden:
        problems.append("golden.json has %d cases; it needs at least %d" % (len(cases), min_golden))
    ids = [c.get("id") for c in cases]
    for dup in sorted({i for i in ids if ids.count(i) > 1}, key=str):
        problems.append("golden.json: case id %r is used twice" % dup)
    for c in cases:
        cid = c.get("id", "?")
        if not c.get("question"):
            problems.append("%s: no question" % cid)
        if c.get("user") not in users:
            problems.append("%s: user %r is not in users.json" % (cid, c.get("user")))
        if not c.get("expect_refusal") and not c.get("expect_docs"):
            problems.append("%s: an answerable case needs expect_docs" % cid)
        for key in ("expect_docs", "forbidden_docs"):
            for doc in c.get(key, []):
                if doc not in doc_ids:
                    problems.append("%s: %s names %r, but there is no kb/%s.md" % (cid, key, doc, doc))
    for f in sorted(p for p in pack.rglob("*") if p.is_file() and p.suffix in TEXT):
        for m in EMAIL.finditer(f.read_text(encoding="utf-8", errors="replace")):
            if not scan_data.safe_email(m.group(0)):
                problems.append("%s: email address %s; use a reserved test domain such as example.com"
                                % (f.relative_to(pack).as_posix(), m.group(0)))
    return problems


def scaffold(name: str) -> Path:
    if not NAME.match(name) or name.startswith("_"):
        raise ValueError("use a short lowercase name with letters, digits and dashes, like icm-triage")
    out = EXAMPLES / name
    if out.exists():
        raise ValueError("examples/%s already exists" % name)
    shutil.copytree(TEMPLATE, out)
    design = out / "docs" / "design.md"
    if design.exists():
        design.write_text(design.read_text(encoding="utf-8").replace("<your pack name>", name), encoding="utf-8")
    return out


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("name", nargs="?", help="pack name, e.g. icm-triage")
    p.add_argument("--check", action="store_true", help="check the pack instead of creating it")
    p.add_argument("--all", action="store_true", help="with --check: every pack in examples/")
    p.add_argument("--min-golden", type=int, default=MIN_CASES, metavar="N",
                   help="with --check: the golden set needs at least N cases (default %d)" % MIN_CASES)
    a = p.parse_args(argv)
    if a.check:
        names = packs() if a.all else [a.name] if a.name else []
        if not names:
            p.print_usage()
            return 2
        bad = 0
        for n in names:
            folder, is_pack = EXAMPLES / n, True
            if not folder.is_dir():
                folder, is_pack = next((d for d in (Path(n), ROOT / n) if d.is_dir() and (d / "golden.json").is_file()), None), False
            if folder is None:
                print("%s: no folder examples/%s, and no folder %s with a golden.json" % (n, n, n))
                bad += 1
                continue
            problems = check(folder, a.min_golden, is_pack)
            if problems:
                print("%s: %d problem(s)" % (n, len(problems)))
            else:
                cases = json.loads((folder / "golden.json").read_text(encoding="utf-8"))
                print("%s: ok (%d documents, %d golden cases)" % (n, len(list((folder / "kb").glob("*.md"))), len(cases)))
            for x in problems:
                print("  - " + x)
            bad += bool(problems)
        return 1 if bad else 0
    if not a.name:
        p.print_usage()
        return 2
    try:
        out = scaffold(a.name)
    except ValueError as e:
        print(e)
        return 2
    shown = out.relative_to(ROOT).as_posix() if out.is_relative_to(ROOT) else str(out)
    print("created %s from the template. Next:" % shown)
    print("  1. replace kb/, users.json and golden.json with your synthetic data (see README.md there)")
    print("  2. python tools/new_example.py --check " + a.name)
    print("  3. python tools/eval_gate.py --data-dir examples/%s --compare" % a.name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
