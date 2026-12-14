"""Renderers for structured data: messy spreadsheets (.xlsx/.csv), the database (SQLite + CSV + Postgres dump),
JSON-lines logs and records."""
from __future__ import annotations

import csv
import datetime as dt
import decimal
import io
import json
import re
import sqlite3

from .core import Issue, rng_for
from .det import mojibake, normalize_zip

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


# ---------------------------------------------------------------- spreadsheets

def column_specs(sheet: dict) -> list:
    out = []
    for c in sheet.get("columns") or []:
        if isinstance(c, dict):
            out.append({"name": str(c.get("name")), "group": c.get("group"), "type": c.get("type"),
                        "unit": c.get("unit"), "alt_unit": c.get("alt_unit"), "width": c.get("width")})
        else:
            out.append({"name": str(c), "group": None, "type": None, "unit": None, "alt_unit": None, "width": None})
    return out


def sheet_rows(sheet: dict, cols: list, gen, rng, ctx, cap: int | None) -> list:
    rows = sheet.get("rows")
    if sheet.get("gen"):
        fn = getattr(gen, str(sheet["gen"]), None) if gen else None
        if fn is None:
            raise ValueError("gen function %r not found in gen.py" % sheet["gen"])
        rows = fn(rng, ctx)
    rows = list(rows or [])
    if cap is not None:
        rows = rows[:cap]
    names = [c["name"] for c in cols]
    out = []
    for r in rows:
        if isinstance(r, dict):
            out.append([r.get(n, "") for n in names])
        else:
            r = list(r)
            out.append(r + [""] * (len(names) - len(r)) if len(r) < len(names) else r)
    return out


def _messy(sheet_spec: dict, file_spec: dict) -> set:
    m = set()
    for src in (file_spec.get("messy"), sheet_spec.get("messy")):
        if isinstance(src, str):
            m.update(x.strip() for x in src.split(","))
        elif isinstance(src, (list, tuple)):
            m.update(str(x).strip() for x in src)
    if "mixed-date-formats" in m:
        m.add("date-formats")
    if "free-text-in-numeric-column" in m:
        m.add("notes-in-cells")
    return m


def _as_date(v):
    if isinstance(v, dt.datetime):
        return v.date()
    if isinstance(v, dt.date):
        return v
    if isinstance(v, str) and DATE_RE.match(v.strip()):
        try:
            return dt.date.fromisoformat(v.strip())
        except ValueError:
            return None
    return None


def apply_mess(rows: list, cols: list, messy: set, rng) -> list:
    """Make tidy rows look like a real team-maintained sheet. Returns new rows (some cells become text)."""
    rows = [list(r) for r in rows]
    n = len(rows)
    if not n:
        return rows
    numeric = [i for i, c in enumerate(cols) if c["type"] in ("int", "float", "money", "pct", "number") or
               (c["type"] is None and all(isinstance(r[i], (int, float)) and not isinstance(r[i], bool)
                                          for r in rows[:20] if i < len(r) and r[i] not in ("", None)))]
    dates = [i for i, c in enumerate(cols) if c["type"] == "date" or
             (c["type"] is None and any(_as_date(r[i]) for r in rows[:20] if i < len(r)))]
    for r in rows:
        for i in dates:
            if i < len(r) and _as_date(r[i]):
                r[i] = _as_date(r[i])
    if "date-formats" in messy:
        fmts = ("%d/%m/%Y", "%m/%d/%Y", "%d-%b-%y", "%Y.%m.%d", "%B %d, %Y", "%d.%m.%Y")
        for r in rows:
            for i in dates:
                if isinstance(r[i], dt.date) and rng.random() < 0.35:
                    r[i] = r[i].strftime(rng.choice(fmts))
    if "mixed-units" in messy:
        for i, c in enumerate(cols):
            if not c.get("unit"):
                continue
            alt = c.get("alt_unit") or {}
            for r in rows:
                v = r[i]
                if not isinstance(v, (int, float)) or rng.random() > 0.22:
                    continue
                if alt and rng.random() < 0.6:
                    r[i] = "%s %s" % (_num(v * float(alt.get("factor", 1))), alt.get("unit", ""))
                else:
                    r[i] = "%s %s" % (_num(v), c["unit"])
    if "notes-in-cells" in messy and numeric:
        notes = ("TBC", "see email", "n/a", "pending", "?", "check w/ finance", "approx", "N/A - new")
        k = max(1, n // 25)
        for _ in range(k):
            r = rows[rng.randrange(n)]
            i = rng.choice(numeric)
            v = r[i]
            r[i] = rng.choice(notes) if rng.random() < 0.6 else "~%s" % _num(v) if isinstance(v, (int, float)) \
                else rng.choice(notes)
    if "trailing-spaces" in messy:
        for r in rows:
            for i, v in enumerate(r):
                if isinstance(v, str) and v and rng.random() < 0.15:
                    r[i] = v + rng.choice((" ", "  ", "\u00a0"))
    if "duplicates" in messy or "exact-duplicate" in messy or "near-duplicate" in messy:
        k = max(1, n // 30)
        for _ in range(k):
            j = rng.randrange(len(rows))
            dup = list(rows[j])
            if "near-duplicate" in messy and rng.random() < 0.5:
                for i, v in enumerate(dup):
                    if isinstance(v, str) and len(v) > 3:
                        dup[i] = v.upper() if rng.random() < 0.5 else v.replace(" ", "  ", 1)
                        break
            rows.insert(min(len(rows), j + 1 + rng.randrange(4)), dup)
    if "blank-rows" in messy:
        for _ in range(max(1, n // 40)):
            rows.insert(rng.randrange(1, len(rows)), [None] * len(cols))
    if "totals-row" in messy and numeric:
        total = [None] * len(cols)
        total[0] = "TOTAL"
        for i in numeric:
            vals = [r[i] for r in rows if isinstance(r[i], (int, float)) and not isinstance(r[i], bool)]
            if vals and cols[i]["type"] != "pct":
                total[i] = round(sum(vals), 2)
        rows.append([None] * len(cols))
        rows.append(total)
    return rows


def _num(v):
    return ("%d" % v) if float(v).is_integer() else ("%.2f" % v)


def render_xlsx(spec: dict, est, gen, ctx, cap) -> tuple:
    """-> (xlsx bytes, text chars, issues)."""
    from openpyxl import Workbook
    from openpyxl.comments import Comment
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter

    wb = Workbook()
    wb.remove(wb.active)
    chars = 0
    sheets = [s for s in (spec.get("sheets") or []) if isinstance(s, dict)]
    any_hidden = any(s.get("hidden") for s in sheets)
    file_messy = _messy({}, spec)
    for s_i, sh in enumerate(sheets):
        cols = column_specs(sh)
        messy = _messy(sh, spec)
        rng = rng_for(est.seed, "sheet", spec.get("file"), sh.get("name"))
        rows = apply_mess(sheet_rows(sh, cols, gen, rng, ctx, cap), cols, messy, rng)
        ws = wb.create_sheet(title=str(sh.get("name") or "Sheet%d" % (s_i + 1))[:31])
        hdr = sh.get("header_rows", 1)
        r = 1
        bold = Font(bold=True)
        fill = PatternFill("solid", fgColor="D9E1F2")
        merged = "merged-headers" in messy
        if isinstance(hdr, list):
            for row in hdr:
                row = list(row) if isinstance(row, (list, tuple)) else [row]
                for c, v in enumerate(row, 1):
                    if v not in (None, ""):
                        ws.cell(r, c, str(v)).font = bold
                if merged:
                    _merge_runs(ws, r, row)
                r += 1
        else:
            hdr = int(hdr or 1)
            if hdr >= 3:
                ws.cell(r, 1, str(sh.get("title") or spec.get("title") or ws.title)).font = Font(bold=True, size=14)
                if merged and len(cols) > 1:
                    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=len(cols))
                r += 1
            if hdr >= 2:
                groups = [c["group"] or "" for c in cols]
                last = None
                for c, g in enumerate(groups, 1):
                    if g and (g != last or not merged):
                        cell = ws.cell(r, c, str(g))
                        cell.font = bold
                        cell.alignment = Alignment(horizontal="center")
                    last = g
                if merged:
                    _merge_runs(ws, r, groups)
                r += 1
        for c, col in enumerate(cols, 1):
            cell = ws.cell(r, c, col["name"] + (" (%s)" % col["unit"] if col.get("unit") and "mixed-units" not in
                                                messy else ""))
            cell.font = bold
            cell.fill = fill
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            ws.column_dimensions[get_column_letter(c)].width = col.get("width") or max(10, min(40, len(col["name"]) + 4))
        if sh.get("freeze", True):
            ws.freeze_panes = ws.cell(r + 1, 1)
        r += 1
        note_rng = rng_for(est.seed, "notes", spec.get("file"), sh.get("name"))
        for row in rows:
            for c, v in enumerate(row, 1):
                if v is None or v == "":
                    continue
                if isinstance(v, (dict, list)):
                    v = json.dumps(v, ensure_ascii=False)
                cell = ws.cell(r, c, v)
                chars += len(str(v)) + 1
                if isinstance(v, dt.date):
                    cell.number_format = "yyyy-mm-dd" if s_i % 2 == 0 else "dd/mm/yyyy"
                elif isinstance(v, float) and c - 1 < len(cols) and cols[c - 1]["type"] == "money":
                    cell.number_format = "#,##0.00"
                elif isinstance(v, float) and c - 1 < len(cols) and cols[c - 1]["type"] == "pct":
                    cell.number_format = "0.0%"
            if row and row[0] == "TOTAL":
                for c in range(1, len(cols) + 1):
                    ws.cell(r, c).font = bold
            r += 1
        if "notes-in-cells" in messy and rows:
            for _ in range(max(1, len(rows) // 60)):
                rr = ws.cell(r - 1 - note_rng.randrange(max(1, len(rows) - 1)), 1 + note_rng.randrange(len(cols)))
                rr.comment = Comment(note_rng.choice(("Confirm with vendor", "Updated after call", "Old rate?",
                                                      "Double counted - check", "Per email from AP")), "Finance Ops")
        if sh.get("hidden") or ("hidden-sheet" in messy and not any_hidden and s_i == len(sheets) - 1
                                and len(sheets) > 1):
            ws.sheet_state = "hidden"
        for hc in sh.get("hidden_columns") or []:
            ws.column_dimensions[str(hc)].hidden = True
    if not sheets:
        wb.create_sheet("Sheet1")
    when = dt.datetime.combine(est.as_of, dt.time(8, 0))
    wb.properties.creator = str(spec.get("author") or "Finance Ops")
    wb.properties.lastModifiedBy = str(spec.get("author") or "Finance Ops")
    wb.properties.created = when
    wb.properties.modified = when
    buf = io.BytesIO()
    wb.save(buf)
    _ = file_messy
    return normalize_zip(buf.getvalue(), when), chars


def _merge_runs(ws, r, values):
    start = None
    for c in range(1, len(values) + 2):
        v = values[c - 1] if c - 1 < len(values) else object()
        if start is not None and (v not in (None, "") and v != values[start - 1] or c == len(values) + 1):
            end = c - 1
            if end > start:
                ws.merge_cells(start_row=r, start_column=start, end_row=r, end_column=end)
            start = None
        if start is None and c - 1 < len(values) and values[c - 1] not in (None, ""):
            start = c


def render_csv(spec: dict, est, gen, ctx, cap) -> tuple:
    sh = next((s for s in (spec.get("sheets") or []) if isinstance(s, dict)), {})
    cols = column_specs(sh)
    messy = _messy(sh, spec)
    rng = rng_for(est.seed, "sheet", spec.get("file"), sh.get("name"))
    rows = apply_mess(sheet_rows(sh, cols, gen, rng, ctx, cap), cols, messy, rng)
    euro = "semicolon" in messy or "decimal-comma" in messy
    buf = io.StringIO()
    w = csv.writer(buf, delimiter=";" if euro else ",", lineterminator="\r\n")
    hdr = sh.get("header_rows", 1)
    if isinstance(hdr, int) and hdr >= 2:
        buf.write("%s\r\n" % (sh.get("title") or spec.get("title") or "Report export"))
        buf.write("Generated: %s 06:00:12\r\n" % est.as_of.strftime("%d/%m/%Y"))
        if hdr >= 3:
            buf.write("\r\n")
    w.writerow([c["name"] for c in cols])
    for row in rows:
        out = []
        for v in row:
            if v is None:
                out.append("")
            elif isinstance(v, float) and euro:
                out.append(("%.2f" % v).replace(".", ","))
            elif isinstance(v, dt.date):
                out.append(v.isoformat())
            elif isinstance(v, (dict, list)):
                out.append(json.dumps(v, ensure_ascii=False))
            else:
                out.append(str(v))
        w.writerow(out)
    text = buf.getvalue()
    enc = str(spec.get("encoding") or "")
    if "encoding-mojibake" in messy or "mojibake" in messy:
        text = mojibake(text)
    if enc.lower() in ("cp1252", "windows-1252", "latin-1", "latin1", "iso-8859-1") or "cp1252" in messy:
        data = text.encode("cp1252", errors="replace")
    elif "bom" in messy or enc.lower() in ("utf-8-sig", "utf-8 bom"):
        data = text.encode("utf-8-sig")
    else:
        data = text.encode("utf-8")
    return data, len(text)


# ---------------------------------------------------------------- database

_PG_ONLY = [
    (re.compile(r"(?im)^[ \t]*CREATE\s+EXTENSION[^;]*;"), ""),
    (re.compile(r"(?im)^[ \t]*CREATE\s+SCHEMA[^;]*;"), ""),
    (re.compile(r"(?im)^[ \t]*COMMENT\s+ON[^;]*;"), ""),
    (re.compile(r"(?im)^[ \t]*ALTER\s+TABLE[^;]*OWNER\s+TO[^;]*;"), ""),
    (re.compile(r"(?im)^[ \t]*GRANT[^;]*;"), ""),
    (re.compile(r"(?im)^[ \t]*REVOKE[^;]*;"), ""),
    # only as a column type ("id SERIAL"), never a column named serial
    (re.compile(r"(?i)(?<=[\w\x22][ \t])[ \t]*(?:BIG|SMALL)?SERIAL\b(?=[ \t,\n\r)])"), " INTEGER"),
    (re.compile(r"(?i)\bGENERATED\s+(ALWAYS|BY\s+DEFAULT)\s+AS\s+IDENTITY\b"), ""),
    (re.compile(r"(?i)CREATE\s+OR\s+REPLACE\s+VIEW"), "CREATE VIEW"),
    (re.compile(r"(?i)\bnow\(\)"), "CURRENT_TIMESTAMP"),
    (re.compile(r"::\s*[A-Za-z_][A-Za-z_ ]*(\(\d+(,\s*\d+)?\))?(\[\])?"), ""),
    (re.compile(r"(?i)\bpublic\."), ""),
]


def sqlite_schema(sql: str) -> str:
    """Postgres DDL -> something SQLite accepts. Only common PG-isms are handled; say so in schema comments."""
    out = sql
    for pat, rep in _PG_ONLY:
        out = pat.sub(lambda m, rep=rep: rep + "\n" * m.group(0).count("\n"), out)
    return out


def load_schema(est, issues: list) -> sqlite3.Connection | None:
    path = est.root / "db" / "schema.sql"
    if not path.is_file():
        return None
    sql = path.read_text(encoding="utf-8")
    conn = sqlite3.connect(":memory:")
    translated = sqlite_schema(sql)
    # execute statement by statement so an error can point at a line
    pos = 0
    for stmt in _split_sql(translated):
        start_line = translated.count("\n", 0, translated.find(stmt, pos)) + 1
        pos = translated.find(stmt, pos) + len(stmt)
        if not stmt.strip() or stmt.strip().startswith("--") and "\n" not in stmt.strip():
            continue
        try:
            conn.execute(stmt)
        except sqlite3.Error as e:
            issues.append(Issue(path, start_line, "schema does not load in SQLite: %s (statement starts: %s)"
                                % (e, " ".join(stmt.split())[:80])))
    return conn


def _split_sql(sql: str) -> list:
    out, buf, in_str, i = [], [], False, 0
    begin_depth = 0
    while i < len(sql):
        ch = sql[i]
        if ch == "'" and not in_str:
            in_str = True
        elif ch == "'" and in_str:
            in_str = False
        elif not in_str and sql.startswith("--", i):
            j = sql.find("\n", i)
            j = len(sql) if j < 0 else j
            buf.append(sql[i:j])
            i = j
            continue
        if not in_str:
            word = re.match(r"\b(BEGIN|END)\b", sql[i:i + 6], re.I)
            if word and (i == 0 or not sql[i - 1].isalnum()):
                begin_depth += 1 if word.group(1).upper() == "BEGIN" else -1 if begin_depth else 0
        buf.append(ch)
        if ch == ";" and not in_str and begin_depth == 0:
            out.append("".join(buf))
            buf = []
        i += 1
    if "".join(buf).strip():
        out.append("".join(buf))
    return out


def table_order(conn) -> list:
    return [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE "
                                       "'sqlite_%' ORDER BY rowid")]


def table_columns(conn, table: str) -> list:
    return [r[1] for r in conn.execute('PRAGMA table_info("%s")' % table.replace('"', '""'))]


def _sql_value(v):
    if isinstance(v, bool):
        return int(v)
    if isinstance(v, dt.datetime):
        return v.isoformat()
    if isinstance(v, dt.date):
        return v.isoformat()
    if isinstance(v, decimal.Decimal):
        return float(v)
    if isinstance(v, (dict, list)):
        return json.dumps(v, ensure_ascii=False, sort_keys=True)
    return v


def render_db(est, tables: dict, issues: list) -> dict:
    """-> {relative path: (bytes, source, text chars)} for the SQLite file, per-table CSVs and a pg_dump-style file."""
    conn = load_schema(est, issues)
    if conn is None:
        return {}
    order = table_order(conn)
    names = order + sorted(t for t in tables if t not in order)
    schema_path = est.root / "db" / "schema.sql"
    for t in names:
        rows = tables.get(t) or []
        if t not in order:
            if rows:
                issues.append(Issue(schema_path, 0, "gen.tables() returned rows for %r but schema.sql has no such "
                                                    "table" % t))
            continue
        cols = table_columns(conn, t)
        for i, row in enumerate(rows):
            unknown = [k for k in row if k not in cols]
            if unknown:
                issues.append(Issue(schema_path, 0, "gen.tables()[%r] row %d has columns not in the schema: %s"
                                    % (t, i, ", ".join(unknown))))
                break
        if rows:
            keys = [c for c in cols if any(c in r for r in rows[:50])] or list(rows[0].keys())
            keys = [k for k in keys if k in cols]
            try:
                conn.executemany('INSERT INTO "%s" (%s) VALUES (%s)' % (t, ", ".join('"%s"' % k for k in keys),
                                                                       ", ".join("?" * len(keys))),
                                 [tuple(_sql_value(r.get(k)) for k in keys) for r in rows])
            except sqlite3.Error as e:
                issues.append(Issue(schema_path, 0, "inserting gen.tables()[%r] failed: %s" % (t, e)))
    conn.commit()
    out = {}
    dbname = re_name(est.name)
    out["%s.sqlite" % dbname] = (conn.serialize(), "db/schema.sql", 0)
    dump = ["--", "-- PostgreSQL database dump", "--", "", "-- Dumped from database version 16.4",
            "-- Dumped by pg_dump version 16.4", "", "SET statement_timeout = 0;", "SET lock_timeout = 0;",
            "SET client_encoding = 'UTF8';", "SET standard_conforming_strings = on;",
            "SELECT pg_catalog.set_config('search_path', '', false);", "SET check_function_bodies = false;",
            "SET client_min_messages = warning;", "", "--", "-- Schema (from db/schema.sql)", "--", "",
            schema_path.read_text(encoding="utf-8").strip(), ""]
    total_chars = 0
    for t in order:
        cols = table_columns(conn, t)
        cur = conn.execute('SELECT * FROM "%s" ORDER BY rowid' % t)
        rows = cur.fetchall()
        sbuf = io.StringIO()
        w = csv.writer(sbuf, lineterminator="\n")
        w.writerow(cols)
        for r in rows:
            w.writerow(["" if v is None else v for v in r])
        text = sbuf.getvalue()
        total_chars += len(text)
        out["csv/%s.csv" % t] = (text.encode("utf-8"), "db/schema.sql", len(text))
        dump += ["--", "-- Data for Name: %s; Type: TABLE DATA; Schema: public; Owner: app" % t, "--", "",
                 "COPY public.%s (%s) FROM stdin;" % (t, ", ".join(cols))]
        for r in rows:
            dump.append("\t".join(_copy_val(v) for v in r))
        dump += ["\\.", "", ""]
    dump += ["--", "-- PostgreSQL database dump complete", "--", ""]
    text = "\n".join(dump)
    out["%s-pg_dump.sql" % dbname] = (text.encode("utf-8"), "db/schema.sql", len(text))
    k = "%s.sqlite" % dbname
    out[k] = (out[k][0], out[k][1], total_chars)
    return out


def re_name(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9_-]", "-", name)


def _copy_val(v) -> str:
    if v is None:
        return "\\N"
    s = str(v)
    return s.replace("\\", "\\\\").replace("\t", "\\t").replace("\n", "\\n").replace("\r", "\\r")


# ---------------------------------------------------------------- logs and records

def jsonl(rows: list) -> bytes:
    return "".join(json.dumps(r, ensure_ascii=False, default=str, separators=(",", ":")) + "\n"
                   for r in rows).encode("utf-8")


def split_logs(rows: list) -> dict:
    out = {}
    for r in rows:
        key = str(r.get("service") or r.get("source") or r.get("app") or "events") if isinstance(r, dict) else "events"
        out.setdefault(re.sub(r"[^A-Za-z0-9_.-]", "-", key), []).append(r)
    return out
