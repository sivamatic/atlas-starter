r"""Route structured data to SQL: one read-only SQLite file, db.sqlite, that query_data reads.

A table chopped into text chunks loses its rows and its sums, so tables never go to the KB.
  - The company database (build\raw\db\*.sqlite) is copied as it is: it is the system of record.
  - Cleaned spreadsheet sheets, form fields read by OCR, logs and records become extra tables next to it.
    Their free text is redacted on the way in (they are copies for analysis, not the system of record).
"""
import json
import sqlite3
from collections import Counter
from contextlib import closing
from pathlib import Path


def _quote(name: str) -> str:
    return '"%s"' % str(name).replace('"', '""')


def _type(values: list) -> str:
    present = [v for v in values if v is not None]
    if present and all(isinstance(v, int) and not isinstance(v, bool) for v in present):
        return "INTEGER"
    if present and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in present):
        return "REAL"
    return "TEXT"


def build(out_path: Path, sqlite_src: Path | None, tables: dict, redact) -> dict:
    """Write out_path. tables = {name: [row dicts]}. redact(text) -> (text, counts).
    Returns {tables: {name: rows}, pii: {kind: n}, pii_by_table: {name: {kind: n}}}."""
    out_path = Path(out_path)
    if out_path.exists():
        out_path.unlink()
    pii, counts, by_table = Counter(), {}, {}
    with closing(sqlite3.connect(out_path)) as dst:
        if sqlite_src:
            with closing(sqlite3.connect(Path(sqlite_src).resolve().as_uri() + "?mode=ro", uri=True)) as src:
                src.backup(dst)
            for (name,) in dst.execute("SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%'"):
                counts[name] = dst.execute("SELECT COUNT(*) FROM %s" % _quote(name)).fetchone()[0]
        for name, rows in sorted(tables.items()):
            cols = []
            for r in rows:
                cols += [c for c in r if c not in cols]
            clean_rows = []
            for r in rows:
                row = []
                for c in cols:
                    v = r.get(c)
                    if isinstance(v, (dict, list)):
                        v = json.dumps(v, ensure_ascii=False, sort_keys=True)
                    if isinstance(v, str):
                        v, found = redact(v)
                        pii.update(found)
                        by_table.setdefault(name, Counter()).update(found)
                    row.append(v)
                clean_rows.append(row)
            types = [_type([r[i] for r in clean_rows]) for i in range(len(cols))]
            dst.execute("DROP TABLE IF EXISTS %s" % _quote(name))
            dst.execute("CREATE TABLE %s (%s)" % (_quote(name), ", ".join("%s %s" % (_quote(c), t) for c, t in zip(cols, types))))
            dst.executemany("INSERT INTO %s VALUES (%s)" % (_quote(name), ", ".join("?" * len(cols))), clean_rows)
            counts[name] = len(clean_rows)
        dst.commit()
    return {"tables": dict(sorted(counts.items())), "pii": dict(pii),
            "pii_by_table": {n: dict(c) for n, c in sorted(by_table.items()) if c}}
