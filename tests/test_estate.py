"""Tests for the estate engine: tools/estate.py and tools/estate_lib/.

Run:  pytest -m tools
"""
import json
import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from estate_lib.build import build  # noqa: E402
from estate_lib.check import check, plan_paths  # noqa: E402
from estate_lib.core import discover, load_estate  # noqa: E402
from estate_lib.r_tabular import sqlite_schema  # noqa: E402

pytestmark = pytest.mark.tools

SAMPLE = ROOT / "tests" / "fixtures" / "estate-sample"


def _errors(issues):
    return [i.format(ROOT) for i in issues if i.level == "error"]


@pytest.fixture(scope="module")
def sample_builds(tmp_path_factory):
    """The sample estate built --small twice, into two separate folders."""
    outs = []
    for name in ("a", "b"):
        out = tmp_path_factory.mktemp("estate-" + name)
        est = load_estate(SAMPLE)
        assert not _errors(est.issues)
        build(est, out, small=True)
        outs.append(out)
    yield outs
    for out in outs:
        shutil.rmtree(out, ignore_errors=True)


def test_sample_estate_checks_clean():
    issues, counts = check(load_estate(SAMPLE), strict=False)
    assert _errors(issues) == []
    assert counts["docs"] == 5 and counts["form_instances"] == 2 and counts["db_tables"] == 2


@pytest.mark.parametrize("name", sorted(discover()))
def test_every_course_estate_loads(name):
    # Load only (fast); `python tools/estate.py check all` is the full check.
    est = load_estate(discover()[name])
    assert est.meta.get("name"), "estate.yaml must have a name"


def test_build_is_byte_identical(sample_builds):
    a, b = sample_builds
    ma = (a / "MANIFEST.json").read_bytes()
    assert ma == (b / "MANIFEST.json").read_bytes()
    files_a = sorted(p.relative_to(a).as_posix() for p in a.rglob("*") if p.is_file())
    files_b = sorted(p.relative_to(b).as_posix() for p in b.rglob("*") if p.is_file())
    assert files_a == files_b


def test_manifest_matches_files_and_plan(sample_builds):
    out = sample_builds[0]
    man = json.loads((out / "MANIFEST.json").read_text(encoding="utf-8"))
    listed = {f["path"]: f for f in man["files"]}
    import hashlib
    for path, f in listed.items():
        data = (out / path).read_bytes()
        assert len(data) == f["bytes"], path
        assert hashlib.sha256(data).hexdigest() == f["sha256"], path
    on_disk = {p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_file()} - {"MANIFEST.json"}
    assert on_disk == set(listed)
    # every path golden/tasks.jsonl may point at is really built
    assert plan_paths(load_estate(SAMPLE), small=True) <= set(listed)
    kinds = {f["kind"] for f in man["files"]}
    for k in ("wiki", "pdf", "scan", "docx", "email", "chat", "transcript", "sheet", "form", "db", "logs", "records"):
        assert k in kinds, k


def test_small_build_is_small(sample_builds):
    total = sum(p.stat().st_size for p in sample_builds[0].rglob("*") if p.is_file())
    assert total < 2_000_000


def test_planted_defects_reach_the_files(sample_builds):
    out = sample_builds[0]
    csv = (out / "raw/sheets/vpn-gateways.csv").read_bytes()
    assert csv.startswith(b"\xef\xbb\xbf")                       # D-010 BOM
    assert "Ã".encode("utf-8") in csv                             # D-010 mojibake
    eml = (out / "raw/email/TH-501/02.eml").read_text(encoding="utf-8")
    assert "-0000" in eml and "Content-Disposition: attachment" in eml   # D-013, attachment
    assert "Tw-Temp-2026!" in (out / "raw/chat/it-help/2026-03-02.json").read_text(encoding="utf-8")  # D-008
    ocr = (out / "ocr-replay/scans/FG-310.txt").read_text(encoding="utf-8")
    source = (SAMPLE / "sources/docs/FG-310-equipment-form-guide.md").read_text(encoding="utf-8")
    vocab = set(source.split()) | {"TAILWIND", "OUTFITTERS", "FG-310", "Page", "of", "1"}
    unknown = [w for w in ocr.split() if w not in vocab and w.isalpha()]
    assert len(unknown) >= 3, unknown                                                    # D-005 noisy OCR


def test_acl_reaches_files_and_manifest(sample_builds):
    out = sample_builds[0]
    acl = {f["path"]: f.get("acl") for f in json.loads((out / "MANIFEST.json").read_text(encoding="utf-8"))["files"]}
    own = (out / "raw/email/TH-501/01.eml").read_text(encoding="utf-8")
    assert "X-Atlas-ACL: it-staff\n" in own.replace("\r\n", "\n") and acl["raw/email/TH-501/01.eml"] == ["it-staff"]
    gen = (out / "raw/email/GEN-TH-001/01.eml").read_text(encoding="utf-8")
    assert "X-Atlas-ACL: it-staff" in gen                                    # default_acl.email for generated mail
    assert acl["raw/records/vpn_cases.jsonl"] == ["it-staff"]               # default_acl.records
    assert "NOTE acl: finance, it-staff" in (out / "raw/transcripts/TR-801.vtt").read_text(encoding="utf-8")
    channels = json.loads((out / "raw/chat/channels.json").read_text(encoding="utf-8"))
    assert all("acl" not in c for c in channels)          # TH-502 is authored with no acl: no default, no label
    assert acl["raw/chat/it-help/2026-03-02.json"] is None

def test_postgres_types_translate_without_touching_column_names():
    sql = sqlite_schema("CREATE TABLE a (\n id SERIAL PRIMARY KEY,\n serial TEXT NOT NULL\n);")
    assert "id  INTEGER PRIMARY KEY" in sql and "serial TEXT NOT NULL" in sql
