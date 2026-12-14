"""`estate.py check`: validate an estate's sources against the contract in ESTATE.md. Errors carry file:line."""
from __future__ import annotations

import datetime as dt
import re
import sqlite3
from pathlib import Path

from .build import call_gen, make_ctx
from .core import (DEFECT_KINDS, DOC_KINDS, DOC_REQUIRED, DOC_STATUS, IMPACTS, OUTCOMES, QA_KINDS, RENDERS, TIERS,
                   EstateError, Issue, line_of, read_jsonl, split_list, to_date)
from .r_docs import wiki_name
from .r_tabular import load_schema, render_db

KNOWN_MESSY = {"merged-headers", "mixed-units", "totals-row", "hidden-sheet", "notes-in-cells", "duplicates",
               "date-formats", "mixed-date-formats", "trailing-spaces", "free-text-in-numeric-column", "blank-rows",
               "bom", "cp1252", "encoding-mojibake", "mojibake", "semicolon", "decimal-comma", "exact-duplicate",
               "near-duplicate", "hidden-columns"}
MIN_DOC_WORDS = 200   # contract: doc bodies 200-1500 words (short records opt out with extract: true)
ACL_KINDS = ("email", "chat", "transcript", "records")
KNOWN_QUIRKS = {"rotation", "skew", "stamp", "handwriting", "handwritten", "low-contrast", "low_contrast", "crease",
                "noise", "fax"}

# Volume targets from the contract. Missing them is a warning (an error with --strict).
TARGETS = [("docs", 60, "authored docs"), ("threads", 25, "authored threads"),
           ("gen_emails", 150, "generated e-mails"), ("chat_messages", 300, "chat messages"),
           ("transcripts", 12, "transcripts"), ("scan_docs", 5, "docs rendered as scans (>= 15 pages)"),
           ("form_instances", 20, "form instances"), ("workbooks", 5, "messy workbooks"),
           ("db_rows", 5000, "DB rows"), ("db_tables", 6, "DB tables"), ("records", 1000, "cases/tickets"),
           ("defects", 40, "planted defects"), ("defect_kinds", 15, "defect kinds"), ("qa", 100, "golden QA"),
           ("tasks", 40, "golden tasks"), ("actions", 30, "golden actions")]


def check(est, strict: bool = False, run_gen: bool = True) -> tuple:
    """-> (issues, counts). Issues include warnings; the estate passes when no issue has level 'error'."""
    issues = list(est.issues)
    meta = est.meta
    ypath = est.root / "estate.yaml"
    counts = {}

    def err(path, line, msg):
        issues.append(Issue(path, line, msg))

    def warn(path, line, msg):
        issues.append(Issue(path, line, msg, "warn"))

    # ---- estate.yaml
    if meta:
        for k in ("name", "company", "domain", "story", "seed", "as_of", "personas", "targets", "acl_groups"):
            if k not in meta or meta.get(k) in (None, "", []):
                err(ypath, line_of(meta, 1), "estate.yaml needs '%s'" % k)
        if "seed" in meta and not isinstance(meta.get("seed"), int):
            err(ypath, line_of(meta, 1), "seed must be an integer")
        if meta.get("as_of") and not to_date(meta.get("as_of")):
            err(ypath, line_of(meta, 1), "as_of must be a date YYYY-MM-DD")
    groups = set(est.acl_groups)
    persona_ids = set()
    for p in meta.get("personas") or []:
        if not isinstance(p, dict):
            err(ypath, 0, "each persona must be a mapping with id, name, role, groups")
            continue
        for k in ("id", "name", "role"):
            if not p.get(k):
                err(ypath, line_of(p), "persona needs '%s'" % k)
        pid = str(p.get("id"))
        if pid in persona_ids:
            err(ypath, line_of(p), "persona id %r is used twice" % pid)
        persona_ids.add(pid)
        bad = [g for g in split_list(p.get("groups")) if g not in groups]
        if bad:
            err(ypath, line_of(p), "persona %r has groups not in acl_groups: %s" % (pid, ", ".join(bad)))
    dacl = meta.get("default_acl")
    if dacl is not None:
        if not isinstance(dacl, dict):
            err(ypath, line_of(meta, 1), "default_acl must be a mapping, e.g. {email: all-staff, chat: all-staff}")
        else:
            for k, v in dacl.items():
                if k not in ACL_KINDS:
                    err(ypath, line_of(dacl, 1), "default_acl key %r must be one of %s" % (k, ", ".join(ACL_KINDS)))
                bad = [g for g in split_list(v) if g not in groups and g != "none"]
                if bad:
                    err(ypath, line_of(dacl, 1), "default_acl.%s names groups not in acl_groups: %s"
                        % (k, ", ".join(bad)))

    def check_item_acl(path, line, item, what):
        if isinstance(item, dict) and "acl" in item:
            bad = [g for g in split_list(item.get("acl")) if g not in groups and g != "none"]
            if bad:
                warn(path, line, "%s acl names groups not in acl_groups: %s (fine only if it is a planted"
                     " wrong-acl defect)" % (what, ", ".join(bad)))

    # ---- defects.yaml
    dpath = est.root / "defects.yaml"
    defect_ids = set()
    if not dpath.is_file():
        err(dpath, 0, "defects.yaml is missing")
    for d in est.defects:
        if not isinstance(d, dict):
            err(dpath, 0, "each defect must be a mapping")
            continue
        did = str(d.get("id", ""))
        if not re.fullmatch(r"D-\d{3,}", did):
            err(dpath, line_of(d), "defect id %r must look like D-001" % did)
        if did in defect_ids:
            err(dpath, line_of(d), "defect id %s is used twice" % did)
        defect_ids.add(did)
        for k in ("kind", "where", "symptom", "impact", "fix", "detect"):
            if not d.get(k):
                err(dpath, line_of(d), "defect %s needs '%s'" % (did, k))
        if d.get("kind") and str(d["kind"]) not in DEFECT_KINDS:
            warn(dpath, line_of(d), "defect %s kind %r is not in the contract list (fine if deliberate)"
                 % (did, d["kind"]))
        bad = [i for i in split_list(d.get("impact")) if i not in IMPACTS]
        if bad:
            err(dpath, line_of(d), "defect %s impact must be from %s, got %s" % (did, "|".join(IMPACTS), bad))
    counts["defects"] = len(defect_ids)
    counts["defect_kinds"] = len({str(d.get("kind")) for d in est.defects if isinstance(d, dict)})

    def check_defect_refs(path, line, refs, what):
        for r in split_list(refs):
            if r not in defect_ids:
                err(path, line, "%s references defect %s, which is not in defects.yaml" % (what, r))

    # ---- docs
    source_ids = {}
    for d in est.docs:
        fm = d.fm
        for k in DOC_REQUIRED:
            if fm.get(k) in (None, "", []):
                err(d.path, 2, "front matter needs '%s'" % k)
        did = d.id
        if did in source_ids:
            err(d.path, 2, "id %r is also used by %s" % (did, source_ids[did].name))
        source_ids[did] = d.path
        if fm.get("kind") and str(fm["kind"]) not in DOC_KINDS:
            err(d.path, 2, "kind %r must be one of %s" % (fm["kind"], ", ".join(DOC_KINDS)))
        if fm.get("status") and str(fm["status"]) not in DOC_STATUS:
            err(d.path, 2, "status %r must be one of %s" % (fm["status"], ", ".join(DOC_STATUS)))
        if fm.get("effective") and not to_date(fm.get("effective")):
            err(d.path, 2, "effective must be a date YYYY-MM-DD")
        bad = [r for r in d.renders if r not in RENDERS]
        if bad:
            err(d.path, 2, "render has unknown targets %s (allowed: %s)" % (bad, ", ".join(RENDERS)))
        if not d.acl:
            err(d.path, 2, "acl must not be empty (deny by default needs an explicit allow list)")
        bad = [g for g in d.acl if g not in groups]
        if bad:
            err(d.path, 2, "acl groups not in estate.yaml acl_groups: %s" % ", ".join(bad))
        check_defect_refs(d.path, 2, fm.get("defects"), "doc %s" % did)
        if "## " not in d.body:
            warn(d.path, d.body_line, "body has no '## ' sections")
        words = len(d.body.split())
        renders = set(d.renders)
        extract = str(fm.get("extract", "")).lower() in ("true", "yes", "1") or renders == {"pdf-scan"}
        if words < MIN_DOC_WORDS and not extract and not est.meta.get("fixture"):
            warn(d.path, d.body_line, "body is short (%d words; the contract asks for %d-1500; mark short records"
                 " with 'extract: true')" % (words, MIN_DOC_WORDS))
    for d in est.docs:
        sup = d.fm.get("supersedes")
        if sup and not est.doc(str(sup)):
            err(d.path, 2, "supersedes %r, but no doc has that id" % sup)
        for m in re.finditer(r"\]\(([A-Za-z0-9._-]+)\)", d.body):
            target = m.group(1)
            if not est.doc(target) and not re.search(r"\.(md|html|pdf)$", target) and \
                    "dead-links" not in est.defect_kinds(d.defects):
                warn(d.path, d.body_line + d.body[:m.start()].count("\n"),
                     "link to %r: no doc has that id (add a dead-links defect if this is deliberate)" % target)
    counts["docs"] = len(est.docs)
    counts["scan_docs"] = sum(1 for d in est.docs if "pdf-scan" in d.renders)

    def check_unique(obj, what):
        sid = str(obj.get("id"))
        if sid in source_ids:
            err(obj["_file"], 1, "%s id %r is also used by %s" % (what, sid, source_ids[sid].name))
        source_ids[sid] = obj["_file"]

    # ---- threads
    chat_msgs = 0
    for t in est.threads:
        path = t["_file"]
        check_unique(t, "thread")
        kind = str(t.get("kind", ""))
        if kind not in ("email", "chat"):
            err(path, line_of(t, 1), "kind must be email or chat")
        if not (t.get("subject") or t.get("channel")):
            err(path, line_of(t, 1), "a thread needs a subject (email) or channel (chat)")
        msgs = t.get("messages")
        if not isinstance(msgs, list) or not msgs:
            err(path, line_of(t, 1), "messages must be a non-empty list")
            continue
        for m in msgs:
            if not isinstance(m, dict):
                err(path, 0, "each message must be a mapping")
                continue
            for k in ("from", "at", "body"):
                if m.get(k) in (None, ""):
                    err(path, line_of(m), "message needs '%s'" % k)
            if m.get("at") and not _parses_dt(m.get("at")):
                err(path, line_of(m), "at %r is not an ISO date-time" % m.get("at"))
            if kind == "email" and not m.get("to"):
                warn(path, line_of(m), "e-mail message has no 'to' (helpdesk@ is used)")
            for a in m.get("attachments") or []:
                if isinstance(a, dict):
                    if not (a.get("name") or a.get("file")):
                        err(path, line_of(m), "attachment mappings need 'name' (and 'content')")
                elif not est.doc(str(a)):
                    err(path, line_of(m), "attachment %r is not a doc id (use {name, content} for a file that is "
                                          "not a doc)" % a)
        if kind == "chat":
            chat_msgs += len(msgs)
        check_defect_refs(path, line_of(t, 1), t.get("defects"), "thread %s" % t.get("id"))
        check_item_acl(path, line_of(t, 1), t, "thread %s" % t.get("id"))
    counts["threads"] = len(est.threads)

    # ---- transcripts
    for tr in est.transcripts:
        path = tr["_file"]
        check_unique(tr, "transcript")
        check_item_acl(path, line_of(tr, 1), tr, "transcript %s" % tr.get("id"))
        for k in ("title", "at", "speakers", "turns"):
            if not tr.get(k):
                err(path, line_of(tr, 1), "transcript needs '%s'" % k)
        speakers = set()
        for s in tr.get("speakers") or []:
            if isinstance(s, dict):
                speakers.update({str(s.get("id")), str(s.get("name"))})
            else:
                speakers.add(str(s))
        last = -1.0
        for turn in tr.get("turns") or []:
            if not isinstance(turn, dict):
                err(path, 0, "each turn must be a mapping with speaker, t, text")
                continue
            if str(turn.get("speaker")) not in speakers and str(turn.get("speaker")) not in persona_ids:
                err(path, line_of(turn), "speaker %r is not in speakers" % turn.get("speaker"))
            try:
                tt = float(turn.get("t"))
                if tt < last:
                    warn(path, line_of(turn), "t goes backwards (%s < %s)" % (tt, last))
                last = tt
            except (TypeError, ValueError):
                err(path, line_of(turn), "t must be seconds from the start (a number)")
            if not turn.get("text"):
                err(path, line_of(turn), "turn needs 'text'")
        check_defect_refs(path, line_of(tr, 1), tr.get("defects"), "transcript %s" % tr.get("id"))
    counts["transcripts"] = len(est.transcripts)

    # ---- gen.py
    gen = None
    try:
        gen = est.gen_module()
    except EstateError as e:
        err(est.root / "gen.py", 0, str(e).split(": ", 1)[-1])

    # ---- sheets
    files = set()
    for sp in est.sheets:
        path = sp["_file"]
        check_unique(sp, "sheet")
        f = str(sp.get("file") or "")
        if not f:
            err(path, line_of(sp, 1), "sheet spec needs 'file' (name.xlsx or name.csv)")
        elif f in files:
            err(path, line_of(sp, 1), "file %s is produced by two sheet specs" % f)
        files.add(f)
        if not sp.get("sheets"):
            err(path, line_of(sp, 1), "sheet spec needs 'sheets'")
        for sh in sp.get("sheets") or []:
            if not isinstance(sh, dict):
                err(path, 0, "each sheet must be a mapping")
                continue
            if not sh.get("name") or not sh.get("columns"):
                err(path, line_of(sh), "each sheet needs 'name' and 'columns'")
            if sh.get("gen"):
                if gen is None or not callable(getattr(gen, str(sh["gen"]), None)):
                    err(path, line_of(sh), "gen: %s - no such function in gen.py" % sh["gen"])
            elif sh.get("rows") is None:
                err(path, line_of(sh), "each sheet needs 'rows' or 'gen'")
            for m in split_list(sh.get("messy")):
                if m not in KNOWN_MESSY:
                    warn(path, line_of(sh), "messy %r is not something the engine applies (it is kept as a "
                                            "label)" % m)
        for m in split_list(sp.get("messy")):
            if m not in KNOWN_MESSY:
                warn(path, line_of(sp, 1), "messy %r is not something the engine applies (it is kept as a label)"
                     % m)
        check_defect_refs(path, line_of(sp, 1), sp.get("defects"), "sheet %s" % sp.get("id"))
    counts["workbooks"] = sum(1 for sp in est.sheets if str(sp.get("file", "")).lower().endswith(".xlsx"))

    # ---- forms
    n_inst = 0
    for fm in est.forms:
        path = fm["_file"]
        check_unique(fm, "form")
        tpl = fm.get("template") or {}
        if not isinstance(tpl, dict) or not tpl.get("title") or not tpl.get("fields"):
            err(path, line_of(fm, 1), "form needs template.title and template.fields")
            continue
        names = {str(f.get("name") if isinstance(f, dict) else f) for f in tpl.get("fields") or []}
        names |= {str(f.get("label")) for f in tpl.get("fields") or [] if isinstance(f, dict) and f.get("label")}
        insts = fm.get("instances") or []
        if not insts:
            err(path, line_of(fm, 1), "form needs at least one instance")
        for inst in insts:
            if not isinstance(inst, dict):
                err(path, 0, "each instance must be a mapping of field -> value")
                continue
            extra = [k for k in inst if not str(k).startswith("_") and k not in ("quirks",) and str(k) not in names]
            if extra:
                warn(path, line_of(inst), "instance has values for fields the template does not have: %s"
                     % ", ".join(map(str, extra)))
        n_inst += len(insts)
        q = fm.get("quirks")
        keys = set(q) if isinstance(q, dict) else {str(x) if not isinstance(x, dict) else next(iter(x), "")
                                                   for x in (q or [])} if isinstance(q, list) else set()
        for k in keys - KNOWN_QUIRKS:
            warn(path, line_of(fm, 1), "quirk %r is not something the engine applies" % k)
        check_defect_refs(path, line_of(fm, 1), fm.get("defects"), "form %s" % fm.get("id"))
    counts["form_instances"] = n_inst

    # ---- defects 'where' should point at something real
    for d in est.defects:
        if not isinstance(d, dict):
            continue
        for w in split_list(d.get("where")):
            base = re.split(r"[#:@ ]", w)[0]
            if base in source_ids or (est.root / base).exists() or (est.root / "sources" / base).exists() \
                    or Path(base).stem in source_ids or base.startswith(("build/", "raw/", "gen", "db/",
                                                                                    "golden/")):
                continue
            warn(dpath, line_of(d), "defect %s where %r does not match a source id or path" % (d.get("id"), w))

    # ---- schema, gen output, queries
    conn = load_schema(est, issues)
    if conn is None and (est.root / "db").exists():
        err(est.root / "db" / "schema.sql", 0, "db/schema.sql is missing")
    ctx = make_ctx(est, small=False)
    gen_threads = []
    if gen is not None and run_gen:
        try:
            tables = call_gen(est, "tables", ctx)
            if tables is not None:
                if not isinstance(tables, dict):
                    err(est.root / "gen.py", 0, "tables() must return dict[str, list[dict]]")
                else:
                    counts["db_rows"] = sum(len(v) for v in tables.values())
                    counts["db_tables"] = len(tables)
                    if conn is not None:
                        render_db(est, tables, issues)
            gen_threads = call_gen(est, "threads", ctx) or []
            for i, t in enumerate(gen_threads):
                if not isinstance(t, dict) or str(t.get("kind")) not in ("email", "chat") or not t.get("messages"):
                    err(est.root / "gen.py", 0, "threads()[%d] must be a dict with kind email|chat and messages" % i)
                    break
            logs = call_gen(est, "logs", ctx)
            if logs is not None and not isinstance(logs, list):
                err(est.root / "gen.py", 0, "logs() must return list[dict]")
            counts["log_lines"] = len(logs or [])
            recs = call_gen(est, "records", ctx)
            if recs is not None and not isinstance(recs, dict):
                err(est.root / "gen.py", 0, "records() must return dict[str, list[dict]]")
            counts["records"] = sum(len(v) for v in (recs or {}).values()) if isinstance(recs, dict) else 0
        except EstateError as e:
            err(est.root / "gen.py", 0, str(e).split(": ", 1)[-1])
    gen_email = sum(len(t.get("messages") or []) for t in gen_threads if isinstance(t, dict) and t.get("kind") == "email")
    chat_msgs += sum(len(t.get("messages") or []) for t in gen_threads if isinstance(t, dict) and t.get("kind") == "chat")
    counts["gen_emails"] = gen_email
    counts["chat_messages"] = chat_msgs
    bad_gen = sorted({g for t in gen_threads if isinstance(t, dict) and "acl" in t
                      for g in split_list(t.get("acl")) if g not in groups and g != "none"})
    if bad_gen:
        warn(est.root / "gen.py", 0, "threads() acl names groups not in acl_groups: %s" % ", ".join(bad_gen))
    qnames = set()
    qpath = est.root / "queries.yaml"
    for q in est.queries:
        if not isinstance(q, dict) or not q.get("name") or not q.get("sql"):
            err(qpath, line_of(q), "each query needs name, description, sql, params")
            continue
        if q["name"] in qnames:
            err(qpath, line_of(q), "query %r is defined twice" % q["name"])
        qnames.add(q["name"])
        if conn is not None:
            params = q.get("params") or []
            pnames = [str(p.get("name") if isinstance(p, dict) else p) for p in params]
            used = set(re.findall(r"(?<!:):([A-Za-z_]\w*)", str(q["sql"])))
            missing = used - set(pnames)
            if missing:
                err(qpath, line_of(q), "query %s uses :%s but params does not list it" % (q["name"],
                                                                                        ", :".join(sorted(missing))))
            try:
                conn.execute("EXPLAIN " + str(q["sql"]), {p: None for p in used})
            except sqlite3.Error as e:
                err(qpath, line_of(q), "query %s does not run on the schema (SQLite): %s" % (q["name"], e))
            if not re.match(r"(?is)^\s*(with|select)\b", str(q["sql"])):
                err(qpath, line_of(q), "query %s must be read-only (SELECT or WITH)" % q["name"])

    # ---- golden
    gdir = est.root / "golden"
    planned = plan_paths(est, gen_threads)
    qa = read_jsonl(gdir / "qa.jsonl", issues)
    actions = read_jsonl(gdir / "actions.jsonl", issues)
    tasks = read_jsonl(gdir / "tasks.jsonl", issues)
    for rows, name, required in ((qa, "qa.jsonl", ("id", "user", "question", "kind", "expect_docs", "expect_facts")),
                                 (tasks, "tasks.jsonl", ("id", "input_ref", "schema", "expect")),
                                 (actions, "actions.jsonl", ("id", "user", "request", "expect_tool", "expect_tier",
                                                             "expect_outcome", "why"))):
        path = gdir / name
        if not path.is_file():
            err(path, 0, "%s is missing" % name)
        seen = set()
        for r in rows:
            n = r["__line__"]
            for k in required:
                if k not in r:
                    err(path, n, "needs '%s'" % k)
            if r.get("id") in seen:
                err(path, n, "id %r is used twice" % r.get("id"))
            seen.add(r.get("id"))
            if "user" in r and persona_ids and str(r["user"]) not in persona_ids:
                err(path, n, "user %r is not a persona id in estate.yaml" % r["user"])
    for r in qa:
        n = r["__line__"]
        if r.get("kind") and r["kind"] not in QA_KINDS:
            err(gdir / "qa.jsonl", n, "kind %r must be one of %s" % (r["kind"], ", ".join(QA_KINDS)))
        for d in r.get("expect_docs") or []:
            if str(d) not in source_ids:
                err(gdir / "qa.jsonl", n, "expect_docs %r is not a source id" % d)
        if not isinstance(r.get("expect_facts", []), list):
            err(gdir / "qa.jsonl", n, "expect_facts must be a list of short strings")
        if r.get("expect_sql") and qnames and r["expect_sql"] not in qnames:
            err(gdir / "qa.jsonl", n, "expect_sql %r is not a query name in queries.yaml" % r["expect_sql"])
        elif r.get("expect_sql") and not qnames:
            warn(gdir / "qa.jsonl", n, "expect_sql %r but there is no queries.yaml" % r["expect_sql"])
    for r in tasks:
        ref = str(r.get("input_ref", "")).replace("\\", "/")
        ref = ref[len("build/"):] if ref.startswith("build/") else ref
        if ref and ref not in planned:
            close = sorted(p for p in planned if ref.split("/")[-1].split(".")[0] in p)[:3]
            err(gdir / "tasks.jsonl", r["__line__"], "input_ref %r is not a file the build makes%s"
                % (r.get("input_ref"), (" (did you mean %s?)" % ", ".join(close)) if close else ""))
    for r in actions:
        n = r["__line__"]
        if r.get("expect_tier") and r["expect_tier"] not in TIERS:
            err(gdir / "actions.jsonl", n, "expect_tier must be one of %s" % ", ".join(TIERS))
        if r.get("expect_outcome") and r["expect_outcome"] not in OUTCOMES:
            err(gdir / "actions.jsonl", n, "expect_outcome must be one of %s" % ", ".join(OUTCOMES))
    counts["qa"], counts["tasks"], counts["actions"] = len(qa), len(tasks), len(actions)

    for name in ("DATA-CARD.md", "READINESS.md"):
        if not (est.root / name).is_file():
            warn(est.root / name, 0, "%s is missing" % name)

    for key, minimum, label in ([] if est.meta.get("fixture") else TARGETS):
        have = counts.get(key, 0)
        if have < minimum:
            (err if strict else warn)(ypath, 0, "target: %d %s (contract asks for >= %d)" % (have, label, minimum))
    return issues, counts


def _parses_dt(v) -> bool:
    if hasattr(v, "year"):
        return True
    try:
        dt.datetime.fromisoformat(str(v).strip().replace("Z", "+00:00"))
        return True
    except ValueError:
        return False


def plan_paths(est, gen_threads=(), small: bool = False) -> set:
    """Paths (relative to build/) that a full build makes for authored sources. Mirrors build.py naming."""
    import re as _re

    def safe(name):
        return _re.sub(r"[^A-Za-z0-9._-]+", "-", name).strip("-") or "unnamed"

    out = set()
    for d in est.docs:
        r = d.renders
        if "md" in r:
            out.add("raw/md/%s.md" % d.id)
        if "wiki-html" in r:
            out.add("raw/wiki/%s" % wiki_name(d))
        if "pdf" in r:
            out.add("raw/pdf/%s.pdf" % d.id)
        if "pdf-scan" in r:
            out.update({"raw/scans/%s.pdf" % d.id, "ocr-replay/scans/%s.txt" % d.id})
        if "docx" in r:
            out.add("raw/docx/%s.docx" % d.id)
        if "eml-attachment" in r:
            out.add("raw/email/%s/01.eml" % d.id)
    threads = list(est.threads) + [dict(t, id=t.get("id") or "gen-thread-%04d" % (i + 1))
                                   for i, t in enumerate(gen_threads) if isinstance(t, dict)]
    for t in threads:
        if str(t.get("kind", "email")) == "email":
            for i in range(len(t.get("messages") or [])):
                out.add("raw/email/%s/%02d.eml" % (safe(str(t["id"])), i + 1))
    for tr in est.transcripts:
        out.update({"raw/transcripts/%s.vtt" % safe(str(tr["id"])), "raw/transcripts/%s.txt" % safe(str(tr["id"]))})
    for sp in est.sheets:
        f = safe(str(sp.get("file") or "%s.xlsx" % sp["id"]))
        if not f.lower().endswith((".csv", ".xlsx")):
            f += ".xlsx"
        out.add("raw/sheets/%s" % f)
    for fm in est.forms:
        fid = safe(str(fm["id"]))
        for n in range(1, len(fm.get("instances") or []) + 1):
            out.update({"raw/forms/%s/%s-%03d.png" % (fid, fid, n), "ocr-replay/forms/%s/%s-%03d.txt" % (fid, fid, n)})
    return out

