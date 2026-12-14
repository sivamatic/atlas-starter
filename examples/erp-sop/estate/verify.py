"""Reconcile a full built ERP estate to its workbooks and frozen invoice labels."""
import json
import re
import sqlite3
import subprocess
import sys
from pathlib import Path

from openpyxl import load_workbook
from pypdf import PdfReader
import yaml


ROOT = Path(__file__).resolve().parent


def fail_if(test, message):
    if test:
        raise ValueError(message)


def normalized(value):
    return " ".join(str(value).casefold().split())


def verify_qa(db, build, manifest):
    meta = yaml.safe_load((ROOT / "estate.yaml").read_text(encoding="utf-8"))
    grants = {p["id"]: set(p["groups"]) for p in meta["personas"]}
    queries = {q["name"]: q for q in yaml.safe_load((ROOT / "queries.yaml").read_text(encoding="utf-8"))}
    sources = {}
    for path in (ROOT / "sources" / "docs").glob("*.md"):
        _, front, _ = path.read_text(encoding="utf-8").split("---", 2)
        m = yaml.safe_load(front)
        sources[m["id"]] = m
    qa = [json.loads(s) for s in (ROOT / "golden" / "qa.jsonl").read_text(encoding="utf-8").splitlines()]
    sql_count = empty = 0
    texts = {}
    for q in qa:
        key, groups = q["id"], grants[q["user"]]
        evidence = []
        if q["kind"] == "refuse-acl":
            fail_if(not q.get("expect_refusal") or not q.get("forbidden_docs"), f"{key}: incomplete ACL negative")
            for sid in q["forbidden_docs"]:
                fail_if(groups & {g.strip() for g in sources[sid]["acl"].split(",")}, f"{key}: source is accessible")
        if q.get("expect_refusal"):
            fail_if(q["expect_docs"] or q["expect_facts"] or q.get("expect_sql"), f"{key}: refusal exposes evidence")
        for sid in q["expect_docs"]:
            m = sources[sid]
            fail_if(m["status"] != "current" or not groups & {g.strip() for g in m["acl"].split(",")},
                    f"{key}: cited source {sid} is not current and accessible")
            if sid not in texts:
                files = [f for f in manifest["files"] if f["source"] == sid]
                prose = next((f for f in files if f["kind"] == "md"), None)
                if prose:
                    texts[sid] = (build / prose["path"]).read_text(encoding="utf-8").split("\n---\n", 1)[-1]
                else:
                    replay = next((f for f in files if f["kind"] == "ocr-replay"), None)
                    if replay:
                        texts[sid] = (build / replay["path"]).read_text(encoding="utf-8")
                    else:
                        pdf = next(f for f in files if f["kind"] == "pdf")
                        texts[sid] = " ".join(p.extract_text() for p in PdfReader(build / pdf["path"]).pages)
            evidence.append(texts[sid])
        if "expect_sql" in q:
            query = queries[q["expect_sql"]]
            fail_if(not groups & set(query["acl"]), f"{key}: query would be denied")
            result = [dict(row) for row in db.execute(query["sql"], q["params"])]
            fail_if(result != q["expect_rows"], f"{key}: bound query differs from expected ordered rows")
            fail_if(not result and q["expect_facts"], f"{key}: empty result has invented facts")
            empty += int(not result)
            sql_count += 1
            evidence.extend(str(v) for row in result for v in row.values() if v is not None)
        corpus = normalized(" ".join(evidence))
        for fact in q["expect_facts"]:
            # A count of 18 must not pass merely because a date contains 2018.
            f = normalized(fact)
            present = re.search(r"(?<!\d)" + re.escape(f) + r"(?!\d)", corpus) if f.isdigit() else f in corpus
            fail_if(not present, f"{key}: unsupported fact {fact!r} in permitted cited evidence")
    print(f"OK: {len(qa)} QA cases; {sql_count} named SQL results matched exactly ({empty} empty).")


def verify_notes(build, manifest):
    cli = ROOT.parents[2] / "tools" / "estate.py"
    stats = json.loads(subprocess.check_output([sys.executable, str(cli), "stats", "erp-sop", "--json"], text=True))
    line = (f"**Full build:** {stats['files']:,} files; {stats['bytes']:,} bytes "
            f"({stats['bytes']/1e6:.2f} MB).")
    for f in ("READINESS.md", "DATA-CARD.md"):
        fail_if(line not in (ROOT / f).read_text(encoding="utf-8"), f"{f}: stale measured size")
    note = (ROOT / "READINESS.md").read_text(encoding="utf-8")
    for field in ("naive_tokens", "text_tokens", "curated_tokens_estimate"):
        fail_if(f"| {stats[field]:,} |" not in note, f"READINESS.md: stale {field}")
    fail_if(f"{stats['reduction_vs_naive']*100:.1f}%" not in note, "READINESS.md: stale reduction estimate")
    card = (ROOT / "DATA-CARD.md").read_text(encoding="utf-8")
    for kind, values in stats["by_kind"].items():
        fail_if(f"| {values['files']} | {values['bytes']:,} |" not in card, f"DATA-CARD.md: stale {kind} inventory")
    for file in ("ap-fieldbook", "close-field-manual", "purchasing-fieldbook"):
        size = len(PdfReader(build / f"raw/pdf/{file}.pdf").pages)
        fail_if(size < 10 or f"`{file}.pdf`: {size}" not in card, f"DATA-CARD.md: {file} page count")
    print("OK: documented sizes, token estimates and fieldbook page counts match the full build.")


def verify():
    build = ROOT / "build"
    manifest = json.loads((build / "MANIFEST.json").read_text(encoding="utf-8"))
    fail_if(manifest["small"], "Use a full build, not --small.")
    db_file = build / "raw" / "db" / "erp-sop.sqlite"
    db = sqlite3.connect(db_file.as_uri() + "?mode=ro", uri=True)
    db.row_factory = sqlite3.Row
    try:
        fail_if(db.execute("PRAGMA foreign_key_check").fetchone(), "Broken ERP foreign key")
        fail_if(db.execute("SELECT journal_id FROM gl_entries GROUP BY journal_id "
                           "HAVING SUM(signed_minor)<>0 OR COUNT(DISTINCT currency)<>1").fetchone(),
                "Unbalanced or mixed-currency journal")
        fail_if(db.execute("SELECT i.invoice_id FROM invoices i LEFT JOIN payments p ON p.invoice_id=i.invoice_id "
                           "WHERE (i.status='paid')<>(p.payment_id IS NOT NULL) "
                           "OR p.amount_minor<>i.gross_minor OR p.currency<>i.currency").fetchone(),
                "Settlement does not match invoice status, amount or currency")
        labels = (ROOT / "golden" / "tasks.jsonl").read_text(encoding="utf-8").splitlines()
        for line in labels:
            case = json.loads(line)
            e = case["expect"]
            ref = e["invoice_id"]
            row = db.execute("SELECT * FROM invoices WHERE invoice_id=?", (ref,)).fetchone()
            fail_if(row is None, f"{ref}: no posted or parked document")
            for key in ("vendor_id", "po_id", "currency", "issued_on", "due_on", "net_minor", "tax_minor", "gross_minor"):
                fail_if(row[key] != e[key], f"{ref}: {key} differs from invoice register")
            items = e["line_items"]
            fail_if(any(x["line_minor"] != x["unit_minor"] * x["quantity"] for x in items),
                    f"{ref}: printed line extension disagrees")
            fail_if(sum(x["line_minor"] for x in items) != e["net_minor"] or
                    e["net_minor"] + e["tax_minor"] != e["gross_minor"], f"{ref}: invoice does not foot")
            fail_if(not (build / case["input_ref"]).is_file(), f"{ref}: missing scan")
        book = load_workbook(build / "raw" / "sheets" / "ap-aging.xlsx", data_only=True)
        try:
            sheet = book["AP open items"]
            fail_if(not list(sheet.merged_cells.ranges), "Aging worksheet lost its merged header")
            detail, printed = {}, {}
            for vendor, currency, *values in sheet.values:
                if vendor == "Grand total":
                    printed[currency] = values[-1]
                elif isinstance(vendor, str) and vendor.startswith("V-"):
                    fail_if(sum(values[:-1]) != values[-1], f"{vendor}: aging buckets do not foot")
                    detail[currency] = detail.get(currency, 0) + values[-1]
        finally:
            book.close()
        expected = dict(db.execute("SELECT currency,SUM(gross_minor) FROM invoices "
                                   "WHERE status IN ('hold','scheduled') GROUP BY currency"))
        fail_if(detail != expected or printed != expected, "Aging detail or currency totals disagree with ERP")
        print(f"OK: {len(labels)} labeled invoices, balanced journals, settled payments, "
              f"foreign keys and {len(expected)} aging control totals.")
        verify_qa(db, build, manifest)
        verify_notes(build, manifest)
    finally:
        db.close()


if __name__ == "__main__":
    verify()
