"""Render an estate's sources into <estate>/build/ and write build/MANIFEST.json."""
from __future__ import annotations

import json
import os
import re
import shutil
import stat
import sys
import time
import traceback
from pathlib import Path

from . import ENGINE_VERSION, helpers
from .core import Ctx, EstateError, rng_for
from .det import sha256
from .r_comms import render_chat, render_doc_email, render_email_thread, render_transcript
from .r_docs import doc_text, render_docx, render_md, render_pdf, render_wiki, render_wiki_index, WIKI_CSS, wiki_name
from .r_images import render_form, render_scan
from .r_tabular import jsonl, render_csv, render_db, render_xlsx, split_logs

FULL = {"pdf_docs": None, "scan_docs": None, "scan_pages": None, "form_instances": None, "gen_threads": None,
        "table_rows": None, "log_lines": None, "record_rows": None, "sheet_rows": None, "image_scale": 1.0,
        "chat_threads": None, "email_threads": None, "transcripts": None, "docx_docs": None}
SMALL = {"pdf_docs": 6, "scan_docs": 2, "scan_pages": 2, "form_instances": 2, "gen_threads": 8,
         "table_rows": 150, "log_lines": 800, "record_rows": 80, "sheet_rows": 40, "image_scale": 0.5,
         "chat_threads": 6, "email_threads": 8, "transcripts": 3, "docx_docs": 6}

TEXT_SUFFIXES = {".html", ".css", ".md", ".eml", ".json", ".jsonl", ".csv", ".sql", ".vtt", ".txt"}


class Output:
    def __init__(self):
        self.files = {}

    def add(self, rel: str, data: bytes, kind: str, source="", defects=(), text_chars=None, **extra):
        rel = rel.replace("\\", "/")
        if rel in self.files:
            raise EstateError("two sources render to the same file %s (ids must be unique)" % rel)
        entry = {"path": rel, "bytes": len(data), "sha256": sha256(data), "kind": kind,
                 "source": source if isinstance(source, str) else ",".join(sorted(source)),
                 "defects": sorted(set(str(d) for d in defects or ())),
                 "text_chars": int(text_chars if text_chars is not None else len(data))}
        entry.update(extra)
        self.files[rel] = (data, entry)


def _rmtree(path: Path, tries: int = 6) -> None:
    """shutil.rmtree that survives Windows races (indexer, antivirus or Explorer holding a handle: WinError 5/32/145)."""
    def onerror(func, p, _exc):
        try:
            os.chmod(p, stat.S_IWRITE)
            func(p)
        except OSError:
            pass
    for i in range(tries):
        shutil.rmtree(path, **({"onexc": onerror} if sys.version_info >= (3, 12) else {"onerror": onerror}))
        if not path.exists():
            return
        time.sleep(0.1 * (2 ** i))
    shutil.rmtree(path)       # last try: let the real error surface


def make_ctx(est, small: bool) -> Ctx:
    return Ctx(estate=est.meta, as_of=est.as_of, seed=est.seed, helpers=helpers, small=small, name=est.name,
               personas=est.personas, docs=[dict(d.fm) for d in est.docs], root=est.root)


def call_gen(est, fn_name: str, ctx: Ctx):
    gen = est.gen_module()
    fn = getattr(gen, fn_name, None) if gen else None
    if fn is None:
        return None
    try:
        return fn(rng_for(est.seed, "gen", fn_name), ctx)
    except Exception as e:  # noqa: BLE001 - surface the author's line
        tb = traceback.extract_tb(e.__traceback__)
        gen_path = est.root / "gen.py"
        line = next((f.lineno for f in reversed(tb) if Path(f.filename) == gen_path), 0)
        raise EstateError("%s:%d: gen.%s() failed: %s: %s" % (gen_path, line, fn_name, type(e).__name__, e)) from e


def _pdf_pages(data: bytes) -> int:
    return max(1, data.count(b"/Type /Page") - data.count(b"/Type /Pages"))


def build(est, out_dir: Path | None = None, small: bool = False, log=print) -> tuple:
    """-> (manifest dict, issues list). Raises EstateError on author errors that stop the build."""
    t0 = time.time()
    caps = SMALL if small else FULL
    issues: list = []
    out = Output()
    ctx = make_ctx(est, small)
    scale = caps["image_scale"]
    docs = sorted(est.docs, key=lambda d: d.id)
    names = {d.id: wiki_name(d) for d in docs}
    att_cache = {}

    def kinds(ids):
        return est.defect_kinds(ids)

    # ---- documents
    pdf_left = caps["pdf_docs"]
    scan_left = caps["scan_docs"]
    docx_left = caps["docx_docs"]
    wiki_docs = []
    for d in docs:
        rend = d.renders
        text = doc_text(d, est)
        if "md" in rend:
            out.add("raw/md/%s.md" % d.id, render_md(d, est), "md", d.id, d.defects, len(text))
        if "wiki-html" in rend:
            wiki_docs.append(d)
        if "pdf" in rend and (pdf_left is None or pdf_left > 0):
            data = render_pdf(d, est)
            att_cache[d.id] = ("%s.pdf" % _att_name(d), "application/pdf", data)
            pages = _pdf_pages(data)
            out.add("raw/pdf/%s.pdf" % d.id, data, "pdf", d.id, d.defects, len(text) + pages * 140, pages=pages)
            pdf_left = None if pdf_left is None else pdf_left - 1
        if "pdf-scan" in rend and (scan_left is None or scan_left > 0):
            data, replay, pages = render_scan(d, est, rng_for(est.seed, "scan", d.id), scale, caps["scan_pages"])
            att_cache.setdefault(d.id, ("%s_scan.pdf" % _att_name(d), "application/pdf", data))
            out.add("raw/scans/%s.pdf" % d.id, data, "scan", d.id, d.defects, len(replay), pages=pages)
            out.add("ocr-replay/scans/%s.txt" % d.id, replay.encode("utf-8"), "ocr-replay", d.id, d.defects,
                    len(replay), of="raw/scans/%s.pdf" % d.id)
            scan_left = None if scan_left is None else scan_left - 1
        if "docx" in rend and (docx_left is None or docx_left > 0):
            data = render_docx(d, est)
            att_cache.setdefault(d.id, ("%s.docx" % _att_name(d),
                                        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                                        data))
            out.add("raw/docx/%s.docx" % d.id, data, "docx", d.id, d.defects, len(text))
            docx_left = None if docx_left is None else docx_left - 1

    def get_attachment(ref):
        if isinstance(ref, dict):
            name = str(ref.get("name") or ref.get("file") or "attachment.txt")
            content = ref.get("content") or ref.get("text") or ""
            mime = str(ref.get("type") or ("text/csv" if name.endswith(".csv") else "text/plain"))
            return name, mime, str(content).encode("utf-8")
        ref = str(ref)
        if ref in att_cache:
            return att_cache[ref]
        doc = est.doc(ref)
        if doc is None:
            return None
        data = render_pdf(doc, est)
        att_cache[ref] = ("%s.pdf" % _att_name(doc), "application/pdf", data)
        return att_cache[ref]

    for d in docs:
        if "eml-attachment" in d.renders:
            data = render_doc_email(d, est, get_attachment)
            out.add("raw/email/%s/01.eml" % d.id, data, "email", d.id, d.defects, len(doc_text(d, est)) + 600,
                    **_acl(d.acl))

    if wiki_docs:
        for d in wiki_docs:
            atts = [att_cache[d.id][0]] if d.id in att_cache else []
            out.add("raw/wiki/%s" % names[d.id], render_wiki(d, est, names, atts, wiki_docs), "wiki", d.id,
                    d.defects, len(doc_text(d, est)) + 120)
        out.add("raw/wiki/index.html", render_wiki_index(est, wiki_docs, names), "wiki", "", (), 0)
        out.add("raw/wiki/styles/site.css", WIKI_CSS.encode("utf-8"), "wiki", "", (), 0)

    # ---- threads (authored + generated)
    threads = [dict(t) for t in est.threads]
    gen_threads = call_gen(est, "threads", ctx) or []
    if caps["gen_threads"] is not None:
        gen_threads = gen_threads[:caps["gen_threads"]]
    for i, t in enumerate(gen_threads):
        t = dict(t)
        t.setdefault("id", "gen-thread-%04d" % (i + 1))
        t["_generated"] = True
        threads.append(t)
    for t in threads:
        t["_acl"] = est.acl_for(t, "chat" if str(t.get("kind")) == "chat" else "email", bool(t.get("_generated")))
    email_threads = [t for t in threads if str(t.get("kind", "email")) == "email"]
    chat_threads = [t for t in threads if str(t.get("kind")) == "chat"]
    if caps["email_threads"] is not None:
        email_threads = [t for t in email_threads if not t.get("_generated")][:caps["email_threads"]] + \
                        [t for t in email_threads if t.get("_generated")]
    if caps["chat_threads"] is not None:
        chat_threads = chat_threads[:caps["chat_threads"]]
    seen = set()
    for t in email_threads:
        tid = str(t["id"])
        if tid in seen:
            raise EstateError("thread id %r is used twice" % tid)
        seen.add(tid)
        defects = [str(x) for x in (t.get("defects") or [])]
        for fname, data, chars in render_email_thread(t, est, kinds(defects), get_attachment):
            out.add("raw/email/%s/%s" % (_safe(tid), fname), data, "email", tid, defects, chars, **_acl(t["_acl"]))
    if chat_threads:
        for rel, (data, sources, defects, chars, acl) in render_chat(chat_threads, est, kinds).items():
            out.add("raw/chat/%s" % rel, data, "chat", sources, defects, chars or len(data), **_acl(acl))

    # ---- transcripts
    trs = est.transcripts if caps["transcripts"] is None else est.transcripts[:caps["transcripts"]]
    for tr in trs:
        tr = dict(tr, _acl=est.acl_for(tr, "transcript"))
        vtt, txt, chars = render_transcript(tr, est)
        tid = _safe(str(tr["id"]))
        defects = [str(x) for x in (tr.get("defects") or [])]
        out.add("raw/transcripts/%s.vtt" % tid, vtt, "transcript", str(tr["id"]), defects, chars, **_acl(tr["_acl"]))
        out.add("raw/transcripts/%s.txt" % tid, txt, "transcript", str(tr["id"]), defects, chars, **_acl(tr["_acl"]))

    # ---- sheets
    gen = est.gen_module()
    for sp in est.sheets:
        fname = _safe(str(sp.get("file") or "%s.xlsx" % sp["id"]))
        defects = [str(x) for x in (sp.get("defects") or [])]
        try:
            if fname.lower().endswith(".csv"):
                data, chars = render_csv(sp, est, gen, ctx, caps["sheet_rows"])
            else:
                if not fname.lower().endswith(".xlsx"):
                    fname += ".xlsx"
                data, chars = render_xlsx(sp, est, gen, ctx, caps["sheet_rows"])
        except EstateError:
            raise
        except Exception as e:  # noqa: BLE001
            raise EstateError("%s: sheet render failed: %s: %s" % (sp["_file"], type(e).__name__, e)) from e
        out.add("raw/sheets/%s" % fname, data, "sheet", str(sp["id"]), defects, chars)

    # ---- forms
    for fm in est.forms:
        fid = _safe(str(fm["id"]))
        defects = [str(x) for x in (fm.get("defects") or [])]
        insts = [i for i in (fm.get("instances") or []) if isinstance(i, dict)]
        if caps["form_instances"] is not None:
            insts = insts[:caps["form_instances"]]
        for n, inst in enumerate(insts, 1):
            png, replay = render_form(fm, inst, est, rng_for(est.seed, "form", fid, n), scale, n)
            rel = "raw/forms/%s/%s-%03d.png" % (fid, fid, n)
            out.add(rel, png, "form", str(fm["id"]), defects, len(replay))
            out.add("ocr-replay/forms/%s/%s-%03d.txt" % (fid, fid, n), replay.encode("utf-8"), "ocr-replay",
                    str(fm["id"]), defects, len(replay), of=rel)

    # ---- database
    tables = call_gen(est, "tables", ctx) or {}
    if caps["table_rows"] is not None:
        tables = {k: list(v)[:caps["table_rows"]] for k, v in tables.items()}
    for rel, (data, src, chars) in render_db(est, tables, issues).items():
        out.add("raw/db/%s" % rel, data, "db", src, (), chars)

    # ---- logs and records
    logs = call_gen(est, "logs", ctx) or []
    if caps["log_lines"] is not None:
        logs = logs[:caps["log_lines"]]
    for svc, rows in sorted(split_logs(logs).items()):
        data = jsonl(rows)
        out.add("raw/logs/%s.jsonl" % svc, data, "logs", "gen.logs", (), len(data))
    records = call_gen(est, "records", ctx) or {}
    for name, rows in sorted(records.items()):
        rows = list(rows)
        if caps["record_rows"] is not None:
            rows = rows[:caps["record_rows"]]
        data = jsonl(rows)
        out.add("raw/records/%s.jsonl" % _safe(name), data, "records", "gen.records", (), len(data),
                **_acl(est.acl_for({}, "records", generated=True)))

    # ---- write
    target = Path(out_dir) if out_dir else est.build_dir
    for sub in ("raw", "ocr-replay"):
        if (target / sub).exists():
            _rmtree(target / sub)
    target.mkdir(parents=True, exist_ok=True)
    for rel, (data, _entry) in out.files.items():
        p = target / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    entries = [out.files[k][1] for k in sorted(out.files)]
    by_kind = {}
    for e in entries:
        k = by_kind.setdefault(e["kind"], {"files": 0, "bytes": 0})
        k["files"] += 1
        k["bytes"] += e["bytes"]
    manifest = {"estate": est.name, "company": est.company, "seed": est.seed, "as_of": est.as_of.isoformat(),
                "small": bool(small), "engine": ENGINE_VERSION,
                "totals": {"files": len(entries), "bytes": sum(e["bytes"] for e in entries), "by_kind": by_kind},
                "files": entries}
    (target / "MANIFEST.json").write_text(json.dumps(manifest, indent=1, ensure_ascii=False) + "\n",
                                          encoding="utf-8", newline="\n")
    log("built %s: %d files, %.1f MB in %.1fs -> %s" % (est.name, len(entries),
                                                         manifest["totals"]["bytes"] / 1e6, time.time() - t0, target))
    return manifest, issues


def _acl(groups) -> dict:
    """Manifest extra: {"acl": [...]} when the file has an ACL, else nothing (keeps old manifests unchanged)."""
    return {"acl": list(groups)} if groups else {}


def _safe(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "-", name).strip("-") or "unnamed"


def _att_name(doc) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "_", doc.title).strip("_")[:60] or doc.id

