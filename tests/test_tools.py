"""Tests for the learner tools: tools/scan_data.py (no real data in the repo) and tools/doctor.py.

Run:  pytest -m deploy      (or pytest -m live5)
"""
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import progress  # noqa: E402
import scan_data  # noqa: E402

pytestmark = pytest.mark.deploy

# Built from pieces, so this file itself never looks like real data to the scanner.
AT = "@"
REAL_LOOKING = {
    "email": "ravi.kumar" + AT + "acme-bank.co.in",
    "phone": "+91 98765 " + "43210",
    "national-id": "219-09-" + "9999",
    "account": "Loan No: 4400" + "1234 5678",
    "hostname": "payroll-db" + ".corp",
    "secret": "AKIA" + "Z" * 16,
}


def test_scan_finds_each_kind_with_file_and_line(tmp_path):
    lines = ["# notes", *("%s: %s" % kv for kv in REAL_LOOKING.items())]
    (tmp_path / "notes.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    found = scan_data.scan(tmp_path, ["notes.md"])
    assert {f.split(": ")[1] for f in found} >= set(REAL_LOOKING)
    assert any(f.startswith("notes.md:2: email: ravi.kumar" + AT) for f in found)
    secret = [f for f in found if ": secret: " in f]
    assert secret and REAL_LOOKING["secret"] not in secret[0], "secrets are masked in the output"


def test_synthetic_look_alikes_pass(tmp_path):
    ok = ["priya" + AT + "example.com", "it-desk" + AT + "meridian.example", "call 425-555-0142",
          "INC-2041 on vpn-gw-2", "Python 3.12.10, 2026-12-13 17:37", "http://127.0.0.1:5433",
          "atlas.default.svc.cluster.local", "LLM_API_KEY=lab_...", "account for 20 minutes"]
    (tmp_path / "ok.md").write_text("\n".join(ok) + "\n", encoding="utf-8")
    assert scan_data.scan(tmp_path, ["ok.md"]) == []


def test_scan_catches_indian_mobiles_short_account_numbers_and_private_keys(tmp_path):
    lines = ["call 98765 " + "43210 after lunch", "mobile: 0" + "9123" + "456780", "Account no. 1234" + "5678",
             "-----BEGIN " + "RSA PRIVATE KEY-----", "-----BEGIN " + "OPENSSH PRIVATE KEY-----"]
    (tmp_path / "n.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    kinds = [f.split(": ")[1] for f in scan_data.scan(tmp_path, ["n.md"])]
    assert kinds == ["phone", "phone", "account", "secret", "secret"], kinds


def test_code_attributes_and_git_remotes_are_not_findings(tmp_path):
    (tmp_path / "app.py").write_text("x = request" + ".local\ny = self.settings" + ".internal\nDB = 'payroll-db" + ".corp'\n",
                                     encoding="utf-8")
    (tmp_path / "notes.md").write_text("git clone git" + AT + "github.com:you/atlas-starter.git\n", encoding="utf-8")
    assert scan_data.scan(tmp_path, ["app.py", "notes.md"]) == ["app.py:3: hostname: payroll-db" + ".corp"]


def test_allowlist_values_and_files(tmp_path):
    (tmp_path / "a.md").write_text("owner: helpdesk" + AT + "meridian.com\n", encoding="utf-8")
    (tmp_path / "old").mkdir()
    (tmp_path / "old" / "b.md").write_text("db: hr" + ".internal\n", encoding="utf-8")
    assert len(scan_data.scan(tmp_path, ["a.md", "old"])) == 2
    (tmp_path / ".scan-data-allow").write_text("# synthetic company domain\nvalue meridian\\.com$\nfile old/*\n", encoding="utf-8")
    assert scan_data.scan(tmp_path, ["a.md", "old"]) == []


def test_cli_exits_1_on_findings_and_0_when_clean(tmp_path):
    (tmp_path / "x.txt").write_text("key " + "ghp_" + "a" * 36 + "\n", encoding="utf-8")
    cli = [sys.executable, str(ROOT / "tools" / "scan_data.py"), "--root", str(tmp_path)]
    bad = subprocess.run(cli + ["x.txt"], capture_output=True, text=True)
    assert bad.returncode == 1 and "x.txt:1: secret:" in bad.stdout
    (tmp_path / "x.txt").write_text("nothing here\n", encoding="utf-8")
    assert subprocess.run(cli + ["x.txt"], capture_output=True, text=True).returncode == 0


def test_this_repo_has_no_real_looking_data():
    assert scan_data.scan(ROOT) == []


def test_doctor_prints_one_summary_line_and_no_secrets():
    secret, password = "lab_" + "S3cretKeyForTheDoctorTest", "hunter2" + "Pg"
    env = {**os.environ, "LLM_API_KEY": secret, "LLM_BASE_URL": "https://ai4e.phenome.app/api/lab/v1",
           "ATLAS_TEST_PG_URL": "postgresql://atlas:%s@127.0.0.1:1/atlas" % password}
    out = subprocess.run([sys.executable, str(ROOT / "tools" / "doctor.py"), "--offline"], cwd=ROOT, env=env,
                         capture_output=True, text=True, timeout=300)
    text = out.stdout + out.stderr
    assert secret not in text and password not in text
    last = out.stdout.strip().splitlines()[-1]
    assert last.startswith("doctor: python ") and " ok, " in last and " fail, " in last
    for name in ("deps", "psycopg", "docker", "postgres", "proxy skip:offline", "replay"):
        assert name in last

def test_live_calls_name_the_client_in_the_user_agent(monkeypatch):
    # Cloudflare in front of the course proxy answers the default "Python-urllib/3.x" User-Agent with 403.
    import urllib.request
    from atlas import adapter, embed
    seen = []

    def fake_urlopen(req, timeout=None):
        seen.append(req.get_header("User-agent"))
        raise OSError("offline test")

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    with pytest.raises(adapter.ProviderError):
        adapter.openai_compatible("https://proxy.example.com/v1", "k")({"model": "m", "messages": []})
    with pytest.raises(adapter.ProviderError):
        embed.LiveEmbedder("https://proxy.example.com/v1", "m", "k")
    assert seen == [adapter.USER_AGENT] * 2 and adapter.USER_AGENT.startswith("atlas-starter/")


def test_progress_counts_core_milestones_only_and_a_missing_pack_test_is_not_a_failure(tmp_path, monkeypatch, capsys):
    status = {"week0": "PASS", "week3": "PASS", "agent": "PASS", "week4": "PASS", "week6": "PASS", "week5": "PASS",
              "deploy": "PASS", "pack": "NONE", "task": "PASS", "stretch": "FAIL", "speech": "NONE"}
    monkeypatch.setattr(progress, "run_marker", lambda m: {"marker": m, "status": status[m], "passed": 1,
                                                           "failed": status[m] == "FAIL", "skipped": 0, "exit": 0})
    monkeypatch.setattr(progress, "run_gate", lambda d: {"dataset": d or "data", "status": "PASS", "detail": ""})
    monkeypatch.setattr(progress, "ROOT", tmp_path)   # a copy without tests/test_pack.py
    assert progress.main([]) == 0, "optional stretch failures, and no pack tests, never fail the run"
    assert ": 8/8 core milestones pass" in capsys.readouterr().out
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "test_pack.py").write_text("", encoding="utf-8")
    assert progress.main([]) == 1, "with test_pack.py, pack must have tests that pass"
    assert ": 8/9 core milestones pass" in capsys.readouterr().out
