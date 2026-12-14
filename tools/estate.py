"""Synthetic customer data estates: list, check, build and measure them.

  python tools/estate.py list
  python tools/estate.py check <name|all|path> [--strict]
  python tools/estate.py build <name|all|path> [--small] [--out DIR]
  python tools/estate.py stats <name|all|path> [--json] [--out DIR]

Names: core = data/estate; the others are the examples/<name>/estate folders. A folder path that holds an
estate.yaml also works (for example tests/fixtures/estate-sample). The contract is in ESTATE.md.
Exit codes: 0 ok, 1 errors found, 2 usage error.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from estate_lib.build import build  # noqa: E402
from estate_lib.check import check  # noqa: E402
from estate_lib.core import EstateError, discover, load_estate, resolve  # noqa: E402
from estate_lib.stats import format_stats, stats  # noqa: E402


def _print_issues(est, issues, quiet_warn=False) -> int:
    errors = [i for i in issues if i.level == "error"]
    base = est.root
    for i in issues:
        if i.level == "warn" and quiet_warn:
            continue
        print("  " + i.format(base))
    return len(errors)


def cmd_list(_args) -> int:
    found = discover()
    if not found:
        print("no estates yet (looked in data/estate and examples/*/estate)")
        return 0
    for name, root in found.items():
        est = load_estate(root, name)
        built = (root / "build" / "MANIFEST.json").is_file()
        print("%-14s %-40s docs %3d  threads %3d  %s" % (name, est.company[:40], len(est.docs), len(est.threads),
                                                         "built" if built else "not built"))
    return 0


def cmd_check(args) -> int:
    bad = 0
    for name, root in resolve(args.name):
        est = load_estate(root, name)
        issues, counts = check(est, strict=args.strict)
        n_err = sum(1 for i in issues if i.level == "error")
        n_warn = len(issues) - n_err
        print("check %s: %s (%d errors, %d warnings)" % (name, "FAIL" if n_err else "ok", n_err, n_warn))
        _print_issues(est, issues, quiet_warn=args.quiet)
        if args.verbose:
            print("  counts: " + ", ".join("%s=%s" % kv for kv in sorted(counts.items())))
        bad += 1 if n_err else 0
    return 1 if bad else 0


def cmd_build(args) -> int:
    bad = 0
    for name, root in resolve(args.name):
        est = load_estate(root, name)
        load_errors = [i for i in est.issues if i.level == "error"]
        if load_errors:
            print("build %s: FAIL (sources do not load; run check)" % name)
            _print_issues(est, load_errors)
            bad += 1
            continue
        out = Path(args.out) / name if args.out and args.name == "all" else (Path(args.out) if args.out else None)
        try:
            _man, issues = build(est, out, small=args.small)
        except EstateError as e:
            print("build %s: FAIL: %s" % (name, e))
            bad += 1
            continue
        if issues:
            _print_issues(est, issues)
            if any(i.level == "error" for i in issues):
                bad += 1
    return 1 if bad else 0


def cmd_stats(args) -> int:
    results = []
    for name, root in resolve(args.name):
        est = load_estate(root, name)
        out = Path(args.out) / name if args.out and args.name == "all" else (Path(args.out) if args.out else None)
        results.append(stats(est, out))
    if args.json:
        print(json.dumps(results if len(results) > 1 else results[0], indent=2))
    else:
        print("\n\n".join(format_stats(s) for s in results))
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list", help="list estates")
    c = sub.add_parser("check", help="validate sources against the contract")
    c.add_argument("name")
    c.add_argument("--strict", action="store_true", help="volume targets become errors")
    c.add_argument("--quiet", action="store_true", help="hide warnings")
    c.add_argument("-v", "--verbose", action="store_true", help="also print counts")
    b = sub.add_parser("build", help="render sources to <estate>/build")
    b.add_argument("name")
    b.add_argument("--small", action="store_true", help="capped volumes for tests and CI")
    b.add_argument("--out", help="write here instead of <estate>/build")
    s = sub.add_parser("stats", help="counts, bytes and token estimates of a build")
    s.add_argument("name")
    s.add_argument("--json", action="store_true")
    s.add_argument("--out", help="read the build from here instead of <estate>/build")
    args = ap.parse_args(argv)
    try:
        return {"list": cmd_list, "check": cmd_check, "build": cmd_build, "stats": cmd_stats}[args.cmd](args)
    except EstateError as e:
        print("estate: %s" % e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
