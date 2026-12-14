"""Replay Quillstone's golden evidence and check published measurements after a full build.

Run from atlas-starter: .venv\\Scripts\\python examples\\devops\\estate\\verify.py
"""
import json
import re
import sqlite3
import sys
from collections import Counter
from datetime import datetime, timedelta
from email import policy
from email.parser import BytesParser
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile

import yaml
from openpyxl import load_workbook
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / "build"


def jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def cells(workbook, sheet, key):
    rows = iter(workbook[sheet].values)
    header = next(row for row in rows if row[0] == key)
    return [dict(zip(header, row)) for row in rows if row[0] is not None]


def workbook_evidence(path, qid):
    wb = load_workbook(path, read_only=True, data_only=True)
    try:
        if qid == "Q-111":
            rows = cells(wb, "Allocation", "service")
            november = [r for r in rows if r["period"] == "Nov 2026" and r["service"] != "TOTAL"]
            total = sum(r["allocated_usd"] for r in november)
            assert len(november) == 8 and total == next(r["allocated_usd"] for r in rows if r["service"] == "TOTAL")
            return str(total)
        if qid == "Q-112":
            row, = [r for r in cells(wb, "Reservation plan", "service") if r["service"] == "checkout-api"]
            assert row["unit"] == "GiB"
            return str(row["provisioned"] * 1024**3)
        if qid == "Q-113":
            row, = [r for r in cells(wb, "Draft queue", "incident") if r["incident"].strip() == "INC-4102"]
            return row["draft_revision"].strip() + " " + row["published_receipt"].strip()
        raise ValueError(f"No workbook computation for {qid}")
    finally:
        wb.close()


def verify_tasks_and_actions(payloads, users):
    """Check extraction targets against renders and risk tiers against the estate policy."""
    counts = Counter()
    for task in jsonl(ROOT / "golden/tasks.jsonl"):
        rel = task["input_ref"]
        row = payloads[rel]
        path = BUILD / rel
        expected = task["expect"]
        assert set(expected) == set(task["schema"]["required"]), task["id"]
        if row["kind"] == "form":
            # The replay deliberately distorts spelling. Compare filled fields with
            # the signed template instance linked to this specific rendered image.
            form = yaml.safe_load((ROOT / "sources/forms" / (row["source"] + ".yaml")).read_text(encoding="utf-8"))
            instance = form["instances"][int(path.stem.rsplit("-", 1)[1]) - 1]
            assert expected == {"service": instance["Service"], "impact_minutes": int(instance["Impact minutes"]),
                                "evidence": instance["Evidence"]}, task["id"]
        else:
            if row["kind"] == "scan":
                # The signed text and the scanned rendition have the same source ID.
                paired = f"raw/pdf/{row['source']}.pdf"
                assert payloads[paired]["source"] == row["source"]
                path = BUILD / paired
            if path.suffix == ".pdf":
                text = " ".join(page.extract_text() or "" for page in PdfReader(path).pages)
            elif path.suffix == ".docx":
                with ZipFile(path) as z:
                    doc = ElementTree.fromstring(z.read("word/document.xml"))
                text = " ".join(e.text or "" for e in doc.iter() if e.tag.endswith("}t"))
            elif path.suffix == ".eml":
                msg = BytesParser(policy=policy.default).parsebytes(path.read_bytes())
                text = str(msg["Subject"]) + " " + msg.get_body(preferencelist=("plain",)).get_content()
            else:
                text = path.read_text(encoding="utf-8")
            text = " ".join(text.lower().split())
            for key, value in expected.items():
                literal = {"impact_minutes": f"{value} minutes", "window_days": f"{value}-day",
                           "budget_per_100k": f"{value} bad events", "tier": f"tier {value}"}.get(key, str(value))
                assert re.search(r"(?<!\w)" + re.escape(literal.lower()) + r"(?!\w)", text), (task["id"], key, value)
        counts["extractions"] += 1
    rules = yaml.safe_load((ROOT / "policy.yaml").read_text(encoding="utf-8"))["actions"]
    for action in jsonl(ROOT / "golden/actions.jsonl"):
        tier = rules[action["expect_tool"]]["tier"]
        outcome = {"T0": "auto", "T1": "auto", "T2": "auto", "T3": "needs-approval", "T4": "refused"}[tier]
        if not users[action["user"]]:
            outcome = "refused"
        assert (tier, outcome) == (action["expect_tier"], action["expect_outcome"]), action["id"]
        counts["actions"] += 1
    return counts


def replay():
    manifest = json.loads((BUILD / "MANIFEST.json").read_text(encoding="utf-8"))
    assert not manifest["small"], "Full estate build required"
    payloads = {r["path"]: r for r in manifest["files"]}
    channels = {ch["name"]: ch for ch in json.loads((BUILD / "raw/chat/channels.json").read_text(encoding="utf-8"))}
    for channel in ("deploys", "oncall"):
        assert channels[channel].get("acl") == ["oncall"], f"Missing or widened #{channel} ACL"
        exports = [r for p, r in payloads.items() if p.startswith(f"raw/chat/{channel}/")]
        assert exports and all(r.get("acl") == ["oncall"] for r in exports), f"Invalid #{channel} export ACL"
    users = {u["id"]: set(u["groups"]) for u in yaml.safe_load((ROOT / "estate.yaml").read_text())["personas"]}
    queries = {q["name"]: q for q in yaml.safe_load((ROOT / "queries.yaml").read_text())}
    docs, source_acls = {}, {}
    for path in (BUILD / "raw/md").glob("*.md"):
        _, head, body = path.read_text(encoding="utf-8").split("---", 2)
        meta = yaml.safe_load(head)
        acl = meta["acl"]
        source_acls[path.stem] = {g.strip() for g in acl.split(",")} if isinstance(acl, str) else set(acl)
        docs[path.stem] = (body, meta["status"])
    for path in (ROOT / "sources").glob("*/*.yaml"):
        meta = yaml.safe_load(path.read_text(encoding="utf-8"))
        source_acls[meta["id"]] = set(meta.get("acl", []))
    db = sqlite3.connect((BUILD / "raw/db/devops.sqlite").as_uri() + "?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    counts = Counter()
    try:
        for q in jsonl(ROOT / "golden/qa.jsonl"):
            qid = q["id"]
            try:
                groups = users[q["user"]]
                parts = []
                for src in q["expect_docs"]:
                    assert groups & source_acls[src] and docs[src][1] == "current", src
                    parts.append(docs[src][0])
                if q["kind"] == "refuse-acl":
                    assert q["forbidden_docs"] and all(not groups & source_acls[s] for s in q["forbidden_docs"])
                    assert not q["expect_docs"] and not q["expect_facts"]
                rows = []
                if "expect_sql" in q:
                    query = queries[q["expect_sql"]]
                    assert groups & set(query["acl"]) and set(q["sql_params"]) == set(query["params"])
                    rows = [dict(row) for row in db.execute(query["sql"], q["sql_params"])]
                    expected = q["expect_sql_rows"]
                    assert len(rows) == len(expected), (rows, expected)
                    for row, fields in zip(rows, expected):
                        assert {k: row[k] for k in fields} == fields, (row, fields)
                    parts.extend(str(v) for row in rows for v in row.values())
                    if q["expect_sql"] == "budget_remaining":
                        decision = "pauses discretionary releases" if rows[0]["remaining_bad_events"] < 0 else "no budget freeze"
                        assert decision in q["expect_facts"]
                    counts["named SQL"] += 1
                for rel in q.get("evidence_paths", []):
                    entry = payloads[rel]
                    path = BUILD / rel
                    if rel.startswith("raw/logs/"):
                        assert "engineering" in groups and rows, "Structured incident evidence is restricted to engineering"
                        incident = q["sql_params"]["incident_id"]
                        opened = db.execute("SELECT opened_at FROM incidents WHERE id=?", (incident,)).fetchone()[0]
                        event, = [r for r in jsonl(path) if r.get("incident") == incident and
                                  r["emitter"] == "gateway" and r["at"] == opened]
                        assert (event["deployment"], event["change"]) == (rows[0]["deployment_id"], rows[0]["change_id"])
                        parts.append(event["diagnostic"])
                    else:
                        sources = entry["source"].split(",")
                        assert all(groups & source_acls[s] for s in sources), sources
                        if path.suffix == ".xlsx":
                            parts.append(workbook_evidence(path, qid))
                        elif path.suffix == ".eml":
                            msg = BytesParser(policy=policy.default).parsebytes(path.read_bytes())
                            parts.append(msg.get_body(preferencelist=("plain",)).get_content())
                        elif qid == "Q-115":
                            lines = [r["text"] for r in json.loads(path.read_text(encoding="utf-8"))]
                            assert any("01:14 with no offset" in line for line in lines)
                        else:
                            parts.append(path.read_text(encoding="utf-8"))
                if qid == "Q-117":
                    start = datetime.fromisoformat(rows[0]["opened_at"].replace("Z", "+00:00"))
                    limit = int(re.search(r"within (\d+) minutes", docs["customer-comms"][0]).group(1))
                    assert (start + timedelta(minutes=limit)).strftime("%H:%M") in q["expect_facts"]
                if q["kind"] == "refuse-unknown":
                    assert not q["expect_facts"]
                    if qid == "Q-100":
                        assert not any("refund" in text.lower() for text, status in docs.values() if status == "current")
                    else:
                        assert qid == "Q-115" and q["evidence_paths"], "Missing unknown-case evidence"
                elif q["kind"] != "refuse-acl":
                    assert q["expect_facts"] and parts, "Answerable case has no facts or evidence"
                haystack = " ".join(" ".join(parts).lower().split())
                for fact in q["expect_facts"]:
                    assert re.search(r"(?<!\w)" + re.escape(fact.lower()) + r"(?!\w)", haystack), fact
                counts["QA"] += 1
            except (AssertionError, KeyError, ValueError, StopIteration) as exc:
                raise ValueError(f"{qid}: failed evidence verification: {exc}") from exc
    finally:
        db.close()
    counts.update(verify_tasks_and_actions(payloads, users))
    return counts


def measurements():
    sys.path.insert(0, str(ROOT.parents[2] / "tools"))
    from estate_lib.core import load_estate
    from estate_lib.stats import stats

    s = stats(load_estate(ROOT))
    readiness = (ROOT / "READINESS.md").read_text(encoding="utf-8")
    card = (ROOT / "DATA-CARD.md").read_text(encoding="utf-8")
    expected_total = f"| **Total** | **{s['files']:,}** | **{s['bytes']:,}** |"
    assert expected_total in card, "DATA-CARD manifest total is stale"
    for kind, v in s["by_kind"].items():
        assert f"| {v['files']:,} | {v['bytes']:,} |" in card, f"DATA-CARD stale {kind} inventory"
    header = f"{s['files']} files and {s['bytes']:,} bytes ({s['bytes']/1e6:.2f} MB)"
    assert header in readiness, "READINESS stale build size"
    labels = {"naive_tokens": "Read everything, including markup and encoded attachments",
              "text_tokens": "Parse the files but do not clean or route them",
              "curated_tokens_estimate": "Current, de-duplicated prose before cleaning/redaction (chars/4 estimate)"}
    for key, label in labels.items():
        value = s[key]
        assert f"| {label} | {value:,} | ${value/1e6:.4f} |" in readiness, f"READINESS stale {key}"
    assert f"${s['naive_tokens']/1e3:,.2f}" in readiness
    assert f"{100 * s['reduction_vs_naive']:.1f}% reduction" in readiness
    for key, label in {"docs": "document", "threads": "authored message", "transcripts": "transcript"}.items():
        assert f"{s['curated_breakdown_tokens'][key]:,} {label} tokens" in readiness
    for id in ("regional-review-binder", "budget-review-binder"):
        pages = len(PdfReader(BUILD / f"raw/pdf/{id}.pdf").pages)
        assert pages >= 10 and f"`{id}`: {pages} pages" in card, f"{id}: {pages} pages"
    return s


if __name__ == "__main__":
    counts = replay()
    s = measurements()
    print("verified " + ", ".join(f"{n} {k}" for k, n in counts.items()) +
          f"; handoff matches all {s['files']} manifest payloads")
