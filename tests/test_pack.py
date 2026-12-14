"""Pod pack tests: every pack in examples/ is well formed and passes the eval gate.

Run:  pytest -m pack
Offline: the stub model and the hash embedder, the same as tools/eval_gate.py without --live.
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import new_example  # noqa: E402

pytestmark = pytest.mark.pack
PACKS = new_example.packs()


def test_the_template_and_the_seeded_packs_exist():
    assert {"_template", "icm-triage", "erp-sop", "mortgage-docs"} <= set(PACKS)


@pytest.mark.parametrize("pack", PACKS)
def test_pack_passes_check(pack):
    assert new_example.check(ROOT / "examples" / pack) == []


@pytest.mark.parametrize("pack", PACKS)
def test_pack_passes_the_eval_gate_offline(pack, tmp_path):
    report = tmp_path / "report.json"
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "eval_gate.py"), "--data-dir", "examples/" + pack,
                        "--report", str(report)], cwd=ROOT, capture_output=True, text=True, timeout=300,
                       env={k: v for k, v in os.environ.items() if not k.startswith(("LLM_", "ATLAS_", "EMBED_"))})
    assert r.returncode == 0 and "GATE: PASS" in r.stdout, r.stdout + r.stderr
    body = json.loads(report.read_text(encoding="utf-8"))
    m = body["runs"][body["gated_run"]]["metrics"]
    assert m["cases"] >= new_example.MIN_CASES and m["permission_leaks"] == 0


# Built from pieces, so tools/scan_data.py does not flag this file as real data.
REAL_LOOKING_EMAIL = "jane.doe" + "@" + "realcorp.com"


def test_check_finds_each_kind_of_problem(tmp_path):
    pack = tmp_path / "broken"
    shutil.copytree(ROOT / "examples" / "_template", pack)
    doc = pack / "kb" / "expenses.md"
    doc.write_text(doc.read_text(encoding="utf-8").replace("acl: all-staff\n", ""), encoding="utf-8")
    cases = json.loads((pack / "golden.json").read_text(encoding="utf-8"))
    cases[0]["expect_docs"] = ["no-such-doc"]
    cases[1]["user"] = "nobody"
    (pack / "golden.json").write_text(json.dumps(cases[:9] + [cases[0]]), encoding="utf-8")
    (pack / "kb" / "office-access.md").write_text(
        (pack / "kb" / "office-access.md").read_text(encoding="utf-8") + "\nAsk %s.\n" % REAL_LOOKING_EMAIL, encoding="utf-8")
    problems = "\n".join(new_example.check(pack))
    for expected in ("kb/expenses.md: no acl", "no kb/no-such-doc.md", "'nobody' is not in users.json",
                     "is used twice", REAL_LOOKING_EMAIL):
        assert expected in problems, problems
    assert new_example.check(ROOT / "examples" / "_template") == []


def test_check_shares_the_safe_domains_with_scan_data_and_needs_the_synthetic_line(tmp_path):
    pack = tmp_path / "p"
    shutil.copytree(ROOT / "examples" / "_template", pack)
    (pack / "kb" / "office-access.md").write_text(
        (pack / "kb" / "office-access.md").read_text(encoding="utf-8")
        + "\nAsk it-desk" + "@" + "northwind.example or git" + "@" + "github.com:you/atlas.git\n", encoding="utf-8")
    (pack / "README.md").write_text("# My pack\n", encoding="utf-8")
    assert new_example.check(pack) == ['README.md must say "Synthetic data, made for this course."']


def test_min_golden_checks_any_data_folder(capsys):
    assert new_example.main(["--check", "data", "--min-golden", "10"]) == 0
    assert new_example.main(["--check", "data", "--min-golden", "999"]) == 1
    assert "it needs at least 999" in capsys.readouterr().out


def test_new_example_scaffolds_a_passing_pack(tmp_path, monkeypatch):
    monkeypatch.setattr(new_example, "EXAMPLES", tmp_path)
    assert new_example.main(["my-pack"]) == 0
    assert new_example.check(tmp_path / "my-pack") == []
    assert "my-pack" in (tmp_path / "my-pack" / "docs" / "design.md").read_text(encoding="utf-8")
    assert new_example.main(["my-pack"]) == 2, "never overwrite an existing pack"
    assert new_example.main(["../escape"]) == 2
