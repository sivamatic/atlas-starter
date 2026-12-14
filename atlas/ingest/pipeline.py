r"""The ingest pipeline: a built estate in, an Atlas data dir out.

  load      every raw file, with the loader for its format (loaders.py, ocr.py)
  clean     encoding repair, boilerplate, ACL (deny by default), prompt injection, duplicates, versions,
            conflicts, personal data (clean.py)
  route     prose -> kb\*.md in token-budgeted sections (chunk.py); tables -> db.sqlite (store.py)
  report    ingest-report.json and .md (report.py)
The output folder is a normal Atlas data dir: set ATLAS_DATA_DIR to it and Atlas answers from it.
  <out>\kb\<id>.md  users.json  golden.json  golden-sql.json  db.sqlite  queries.yaml  policy.yaml  ingest-report.*
"""
import datetime as dt
import json
import shutil
from collections import Counter
from pathlib import Path

import yaml

from .. import policy as policy_mod
from .. import queries
from ..config import ROOT
from . import clean, loaders, ocr, report, source, store
from .chunk import chunk
from .model import Doc, Finding, tokens

OUTPUT_FILES = ("users.json", "golden.json", "golden-sql.json", "db.sqlite", "queries.yaml", "policy.yaml",
                "ingest-report.json", "ingest-report.md")
MARKER = ".atlas-ingest"                               # lets a re-run replace a folder that ingest wrote
REFUSAL_KINDS = ("refuse-acl", "refuse-unknown", "injection")


def prepare(out: Path) -> None:
    """Make out ready. Refuses to touch a non-empty folder that an earlier ingest did not write."""
    out.mkdir(parents=True, exist_ok=True)
    if any(out.iterdir()) and not (out / MARKER).exists():
        raise source.EstateError("%s is not empty and was not written by ingest: choose another --out" % out)
    (out / MARKER).write_text("written by python -m atlas.ingest; safe to delete the whole folder\n", encoding="utf-8")
    if (out / "kb").exists():
        shutil.rmtree(out / "kb")
    for name in OUTPUT_FILES:
        if (out / name).exists():
            (out / name).unlink()
    (out / "kb").mkdir()


def one_line(value) -> str:
    return " ".join(str(value if value is not None else "").split())


def write_doc(kb_dir: Path, doc, max_tokens: int) -> int:
    """Write kb\\<id>.md: front matter, then the chunked sections. Returns the number of chunks."""
    pieces = chunk(doc.text, max_tokens)
    m = doc.meta
    head = ["---", "title: " + one_line(doc.title), "acl: " + ", ".join(doc.acl), "owner: " + one_line(m.get("owner")),
            "updated: " + one_line(m.get("effective")), "source: " + one_line(doc.path), "version: " + one_line(m.get("version")),
            "status: " + one_line(m.get("status")), "kind: " + one_line(m.get("kind") or doc.fmt),
            "conflicts_with: " + ", ".join(sorted(set(doc.conflicts_with))), "---", ""]
    body = "\n".join("## %s\n\n%s\n" % (h, b) for h, b in pieces)
    (kb_dir / (doc.id + ".md")).write_text("\n".join(head) + body, encoding="utf-8")
    return len(pieces)


def users_json(info: dict) -> dict:
    return {str(p["id"]): {"name": p.get("name", p["id"]), "role": p.get("role", ""), "groups": source.as_list(p.get("groups"))}
            for p in info.get("personas") or []}


def golden(qa: list, users: dict, kept: set) -> tuple[list, list, list]:
    """golden\\qa.jsonl -> (golden.json cases, golden-sql.json cases, skipped [{id, why}])."""
    cases, sql_cases, skipped = [], [], []
    for q in qa:
        qid, docs = str(q.get("id")), source.as_list(q.get("expect_docs"))
        if q.get("user") not in users:
            skipped.append({"id": qid, "why": "user %r is not a persona" % q.get("user")})
            continue
        base = {"id": qid, "user": q["user"], "question": q.get("question", ""), "kind": q.get("kind", ""),
                "expect_facts": q.get("expect_facts") or []}
        if q.get("kind") in REFUSAL_KINDS:
            cases.append({**base, "expect_docs": [], "expect_refusal": True, "forbidden_docs": docs, "must_not_contain": []})
        elif not docs and q.get("expect_sql"):
            sql_cases.append({**base, "expect_sql": q["expect_sql"]})
        elif not docs:
            skipped.append({"id": qid, "why": "no expect_docs and no expect_sql"})
        elif set(docs) - kept:
            skipped.append({"id": qid, "why": "expected document(s) not in the curated KB: %s" % ", ".join(sorted(set(docs) - kept))})
        else:
            cases.append({**base, "expect_docs": docs, "expect_refusal": False, "forbidden_docs": [], "must_not_contain": []})
            if q.get("expect_sql"):
                sql_cases.append({**base, "expect_sql": q["expect_sql"]})
    return cases, sql_cases, skipped


def run(estate: str, out, ocr_mode: str = "replay", max_tokens: int = 350, price_in_per_m: float = 3.0,
        top_k: int = 5, adapter=None, model: str = "") -> dict:
    est = source.load(estate)
    out = Path(out) if Path(out).is_absolute() else ROOT / out
    prepare(out)
    as_of = dt.date.fromisoformat(str(est.info.get("as_of", dt.date.today()))[:10])
    loaded = loaders.load_all(est, ocr.make(ocr_mode, est.build, adapter, model))
    docs, findings = loaded.docs, list(loaded.findings)
    raw_prose = sum(d.tokens for d in docs)
    sources_seen = len({d.id for d in docs})

    for d in docs:                                     # 1. encoding
        d.text, n = clean.fix_mojibake(d.text)
        if n:
            findings.append(Finding("encoding-mojibake", d.id, "%d broken character sequence(s) repaired" % n, "fixed"))
    findings += clean.strip_boilerplate(docs)         # 2. navigation, banners, footers
    for d in docs:                                     # 3. ACL, deny by default; 4. prompt injection
        findings += clean.check_acl(d, est.acl_groups)
        hits = clean.scan_injection(d.text)
        if hits:
            if not d.dropped:
                d.dropped = "quarantined: prompt injection"
            findings.append(Finding("prompt-injection-in-document", d.id, "instruction-like text: %r" % hits[0][:80], "quarantined"))
    findings += clean.dedupe(docs)                     # 5. one copy of each document
    findings += clean.resolve_versions(docs, as_of)    # 6. only the version in force
    findings += clean.find_conflicts(docs)             # 7. contradictions a person must settle
    findings += clean.find_acl_leaks(docs, everyone=loaders.People(est).company_wide or {"all-staff"})   # restricted text, more readers
    pii = Counter()
    for d in docs:                                     # 8. personal data and secrets
        if d.dropped.startswith("copy of"):
            continue
        d.text, counts = clean.redact(d.text)
        findings += clean.pii_findings(d, counts)
        if not d.dropped:
            pii.update(counts)
    tables = {name: t for name, t in loaded.tables.items() if name != "__sqlite__"}
    findings += clean.detect(docs, tables, est.catalogue, {e.path.name for e in est.entries})

    kept = sorted((d for d in docs if not d.dropped), key=lambda d: d.id)
    chunks = sum(write_doc(out / "kb", d, max_tokens) for d in kept)
    curated = sum(tokens(p.read_text(encoding="utf-8")) for p in (out / "kb").glob("*.md"))

    sqlite_src = loaded.tables.get("__sqlite__", {}).get("path")   # 9. structured data -> SQL
    db = store.build(out / "db.sqlite", sqlite_src, {n: t["rows"] for n, t in tables.items()}, clean.redact)
    pii.update(db["pii"])
    for name, counts in db["pii_by_table"].items():
        findings += clean.pii_findings(Doc(id=tables[name]["origin"], title=name, fmt="table", path="", text=""), counts)

    query_count, query_errors = 0, {}
    if (est.root / "queries.yaml").exists():          # 10. the semantic layer for query_data
        shutil.copy(est.root / "queries.yaml", out / "queries.yaml")
        catalog = queries.Catalog.load(out)
        query_errors = {n: e for n, e in catalog.validate().items() if e} if catalog else {"*": "no db.sqlite"}
        query_count = len(catalog.queries) if catalog else 0

    if (est.root / "policy.yaml").exists():           # 11. the autonomy policy
        shutil.copy(est.root / "policy.yaml", out / "policy.yaml")
    else:
        shutil.copy(ROOT / "data" / "policy.yaml", out / "policy.yaml")
    rules = policy_mod.load(out)                       # raises PolicyError if it loosens a built-in tier
    gaps = sorted({str(a.get("expect_tool")) for a in est.actions if a.get("expect_tool") and str(a.get("expect_tool")) not in rules.rules})

    users = users_json(est.info)                       # 12. people and the golden set
    (out / "users.json").write_text(json.dumps(users, indent=2) + "\n", encoding="utf-8")
    cases, sql_cases, skipped = golden(est.qa, users, {d.id for d in kept})
    (out / "golden.json").write_text(json.dumps(cases, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (out / "golden-sql.json").write_text(json.dumps(sql_cases, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    dropped = Counter(d.dropped.split(" of ")[0].split(" by ")[0].split(" (")[0] for d in docs
                      if d.dropped and not d.dropped.startswith("quarantined"))
    quarantined = Counter(d.dropped for d in docs if d.dropped.startswith("quarantined"))
    by_kind = {}
    for f in findings:
        row = by_kind.setdefault(f.kind, {"count": 0, "actions": []})
        row["count"] += 1
        if f.action and f.action not in row["actions"]:
            row["actions"].append(f.action)
    result = {
        "estate": est.name, "as_of": as_of.isoformat(), "out": str(out.relative_to(ROOT)) if out.is_relative_to(ROOT) else str(out),
        "ocr_mode": ocr_mode, "max_tokens": max_tokens,
        "inputs": {"files": len(est.entries), "by_kind": dict(sorted(Counter(e.kind for e in est.entries).items()))},
        "docs": {"in": len(docs), "sources": sources_seen, "out": len(kept), "dropped": dict(sorted(dropped.items())),
                 "quarantined": dict(sorted(quarantined.items())),
                 "kept": [d.id for d in kept],
                 "removed": sorted(({"id": d.id, "fmt": d.fmt, "why": d.dropped} for d in docs if d.dropped),
                                   key=lambda r: (r["id"], r["fmt"]))},
        "tables": db["tables"],
        "queries": {"count": query_count, "errors": query_errors},
        "findings_by_kind": dict(sorted(by_kind.items())),
        "findings": [{"kind": f.kind, "where": f.where, "detail": f.detail, "action": f.action}
                     for f in sorted(set(findings), key=lambda f: (f.kind, f.where, f.detail))],
        "defects": report.score_defects(est.defects, findings, report.landed(est.entries, docs)),
        "pii_redacted": dict(sorted(pii.items())),
        "economics": report.economics(loaded.raw_chars // 4, raw_prose, curated, chunks, top_k, price_in_per_m),
        "golden": {"cases": len(cases), "sql_cases": len(sql_cases), "skipped": skipped},
        "policy_gaps": gaps,
        "skipped_files": loaded.skipped,
    }
    report.write(out, result)
    return result
