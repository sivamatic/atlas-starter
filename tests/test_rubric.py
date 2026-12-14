"""Rubric tests: cheap checks that prove project rubric lines the milestone tests do not cover directly.

See RUBRIC-MAP.md for which test proves which rubric line.
Run:  pytest tests/test_rubric.py
Offline: the stub model and the hash embedder. No network, no model.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from atlas import config, evals

ROOT = Path(__file__).resolve().parent.parent
THRESHOLDS = json.loads((ROOT / "evals.thresholds.json").read_text(encoding="utf-8"))


def data_copy(tmp_path) -> Path:
    dst = tmp_path / "data"
    shutil.copytree(ROOT / "data", dst)
    return dst


def regress_permissions(data: Path) -> str:
    """Someone 'simplifies' the ACL: the IT-only runbook becomes readable by all staff."""
    p = data / "kb" / "vpn-runbook.md"
    p.write_text(p.read_text(encoding="utf-8").replace("acl: it-staff", "acl: all-staff"), encoding="utf-8")
    return "permission_leaks"


def regress_lost_article(data: Path) -> str:
    """A content clean-up deletes the main VPN article."""
    (data / "kb" / "vpn.md").unlink()
    return "recall_at_k"


# u4-p "CI gate fails on an injected regression": the gate itself goes red, before any CI run.
@pytest.mark.week4
@pytest.mark.parametrize("regress", [regress_permissions, regress_lost_article], ids=["acl-leak", "lost-article"])
def test_an_injected_regression_fails_the_gate(tmp_path, regress):
    data = data_copy(tmp_path)
    _, before = evals.evaluate(config.load({"LLM_MODE": "stub", "ATLAS_DATA_DIR": str(data)}))
    assert evals.gate(before, THRESHOLDS) == (True, [])
    broken = regress(data)
    _, after = evals.evaluate(config.load({"LLM_MODE": "stub", "ATLAS_DATA_DIR": str(data)}))
    ok, reasons = evals.gate(after, THRESHOLDS)
    assert not ok and any(broken in r for r in reasons), reasons


@pytest.mark.week4
def test_the_eval_gate_cli_exits_1_on_a_regressed_dataset(tmp_path):
    data = data_copy(tmp_path)
    regress_permissions(data)
    run = subprocess.run([sys.executable, str(ROOT / "tools" / "eval_gate.py"), "--data-dir", str(data),
                          "--report", str(tmp_path / "report.json")],
                         cwd=ROOT, capture_output=True, text=True, timeout=300)
    assert run.returncode == 1 and "GATE: FAIL" in run.stdout, run.stdout + run.stderr


# u4-p and u5-p: the CI workflow runs the milestone tests, the eval gate and the data scan.
@pytest.mark.deploy
def test_ci_runs_milestones_the_eval_gate_and_the_data_scan():
    path = ROOT / ".github" / "workflows" / "ci.yml"
    if not path.exists():
        pytest.skip("no .github/workflows/ci.yml in this copy")
    ci = path.read_text(encoding="utf-8")
    for step in ('pytest -q -m "$MILESTONES"', "tools/eval_gate.py", "tools/scan_data.py", "gitleaks"):
        assert step in ci, step
    assert "pull_request" in ci, "the gate must run on pull requests, not only on main"
