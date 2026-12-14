"""Where am I? One pass/fail line per milestone, the eval gate, and a block to paste in your pod channel.

  python tools/progress.py                     every milestone, then the eval gate on data/
  python tools/progress.py --pack icm-triage   also run the eval gate on your pod pack
  python tools/progress.py --only week0 task   just these milestones

It runs `pytest -m <milestone>` once per milestone, quietly, and reads the counts. A full run takes about
3 minutes. FAIL (or ERROR on the eval gate) is normal for weeks you have not reached yet: those TODOs are
still empty.
A milestone passes when it has tests and none of them fail. Skipped tests (for example Postgres
without ATLAS_TEST_PG_URL) do not count as failures.
The "n/m" line counts the core milestones only. Stretch and speech are optional: they are shown,
but never fail the run. pack with no tests (no tests/test_pack.py in your copy) is shown as "-", not a failure.
Exit code: 0 if every core milestone passes, 1 otherwise.
"""
import argparse
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# (marker, live week, what it proves). Order = the order the live weeks teach them.
MILESTONES = [
    ("week0", "live 1", "Hello Atlas: health, readiness, budget guard, record and replay"),
    ("task", "live 1", "your own task: structured output via /v1/task"),
    ("week3", "live 2", "cited answers from permission-aware hybrid retrieval"),
    ("agent", "live 3", "bounded agent loop, propose_ticket behind approval, MCP server"),
    ("week4", "live 4", "evals, a reranker and a merge gate"),
    ("week6", "live 4", "tracing, metrics and operations"),
    ("week5", "live 5", "approved, idempotent tickets with an audit trail"),
    ("deploy", "live 5", "container and Kubernetes files are well formed"),
    ("pack", "live 6", "every pod pack passes --check and the eval gate"),
    ("stretch", "optional", "stretch: stop on a repeated tool call"),
    ("speech", "optional", "stretch: speech-to-text with a word error rate eval"),
]
OPTIONAL = {"stretch", "speech"}
COUNT = re.compile(r"(\d+) (passed|failed|errors?|skipped|deselected|xfailed|xpassed)")


def run_marker(marker: str) -> dict:
    p = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-m", marker],
                       cwd=ROOT, capture_output=True, text=True)
    counts = {}
    tail = (p.stdout.strip().splitlines() or [""])[-1]
    for n, kind in COUNT.findall(tail):
        counts["error" if kind.startswith("error") else kind] = int(n)
    passed, failed = counts.get("passed", 0), counts.get("failed", 0) + counts.get("error", 0)
    ran = passed + failed
    status = "PASS" if ran and not failed else ("NONE" if not ran else "FAIL")
    return {"marker": marker, "status": status, "passed": passed, "failed": failed,
            "skipped": counts.get("skipped", 0), "exit": p.returncode}


def run_gate(data_dir: str | None) -> dict:
    report = ROOT / "var" / ("progress-eval-%s.json" % (Path(data_dir).name if data_dir else "data"))
    cmd = [sys.executable, str(ROOT / "tools" / "eval_gate.py"), "--report", str(report)]
    if data_dir:
        cmd += ["--data-dir", data_dir]
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    out = {"dataset": data_dir or "data", "status": {0: "PASS", 1: "FAIL"}.get(p.returncode, "ERROR"), "detail": ""}
    if p.returncode in (0, 1) and report.exists():
        body = json.loads(report.read_text(encoding="utf-8"))
        m = body["runs"][body["gated_run"]]["metrics"]
        out["detail"] = "cases %s, overall %s, leaks %s" % (m.get("cases"), m.get("overall"), m.get("permission_leaks"))
        if body.get("reasons"):
            out["detail"] += "; " + "; ".join(body["reasons"])
    else:
        out["detail"] = ((p.stderr or p.stdout).strip().splitlines() or ["no output"])[-1][:120]
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--pack", help="also run the eval gate on examples/<pack>")
    ap.add_argument("--only", nargs="+", metavar="MARKER", help="only these milestones")
    a = ap.parse_args(argv)
    chosen = [m for m in MILESTONES if not a.only or m[0] in a.only]
    rows = []
    for marker, week, what in chosen:
        r = run_marker(marker)
        rows.append(r)
        count = "%d/%d" % (r["passed"], r["passed"] + r["failed"]) if r["status"] != "NONE" else "no tests"
        print("%-8s %-8s %-5s %-9s %s" % (marker, week, r["status"], count, what), flush=True)
    gates = [run_gate(None)] + ([run_gate("examples/" + a.pack)] if a.pack else [])
    for g in gates:
        print("%-17s %-5s %s" % ("eval_gate " + Path(g["dataset"]).name, g["status"], g["detail"]))

    no_pack_tests = not (ROOT / "tests" / "test_pack.py").exists()
    core = [r for r in rows if r["marker"] not in OPTIONAL
            and not (r["marker"] == "pack" and r["status"] == "NONE" and no_pack_tests)]
    ok = all(r["status"] == "PASS" for r in core) and all(g["status"] == "PASS" for g in gates)
    print("\n--- paste this in your pod channel ---")
    print("Atlas progress %s: %d/%d core milestones pass" % (datetime.date.today().isoformat(),
                                                            sum(r["status"] == "PASS" for r in core), len(core)))
    print(" ".join("%s:%s" % (r["marker"], {"PASS": "ok", "FAIL": "x", "NONE": "-"}[r["status"]]) for r in rows))
    print(" | ".join("eval_gate %s %s (%s)" % (Path(g["dataset"]).name, g["status"], g["detail"]) for g in gates))
    print("--------------------------------------")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
