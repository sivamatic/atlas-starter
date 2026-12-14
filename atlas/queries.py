"""query_data: answer structured questions with NAMED, PARAMETERISED, READ-ONLY queries (live week 2).

Some questions are about tables, not prose: "how many open P1 cases does the network queue have?"
Retrieval (RAG) is the wrong tool for that: chunks of a table lose their rows and their sums.
A database is the right tool. But letting a model write SQL ("text-to-SQL") is risky: it can read
tables it should not, write, or run a query that never ends.

So Atlas uses a small **semantic layer**: <data_dir>/queries.yaml lists the questions the business has
agreed on, each as one reviewed SQL statement with named parameters. The model picks a query by name and
fills in the parameters. It never writes SQL.

  - name: open_cases_by_queue
    description: Open cases in one queue, newest first.
    sql: SELECT case_id, opened_at, priority, summary FROM v_open_cases WHERE queue = :queue ORDER BY opened_at DESC
    params:
      - {name: queue, type: str, required: true, description: queue name, e.g. network}
    acl: [it-staff]        # required: the groups that may run it. No acl = nobody (deny by default, like the KB)

Four locks, so one bug does not cause a leak or a write (defence in depth):
  1. The database file is opened read-only (SQLite URI mode=ro) with PRAGMA query_only.
  2. An authorizer allows only reading: SELECT, reading columns and calling functions. No PRAGMA, ATTACH,
     INSERT, UPDATE, DELETE, CREATE, DROP.
  3. Only one statement, and it must start with SELECT or WITH. Checked when queries.yaml loads.
  4. Every result is capped (default 50 rows) and every query has a time budget.
Parameters are bound by the database driver, never pasted into the SQL text, so they cannot inject SQL.
"""
import datetime as dt
import re
import sqlite3
import time
from contextlib import closing
from dataclasses import dataclass, field
from pathlib import Path

NAME = re.compile(r"^[a-z][a-z0-9_]{1,62}$")
PARAM = re.compile(r"(?<!:):([A-Za-z_][A-Za-z0-9_]*)")
TYPES = {"str": str, "int": int, "float": float, "date": str}
ALIASES = {"text": "str", "string": "str", "integer": "int", "real": "float", "number": "float"}   # SQL-style names
MAX_ROWS = 50
TIME_BUDGET_S = 2.0


class QueryError(ValueError):
    """A bad query name or parameter. The message is safe to show the model."""


@dataclass(frozen=True)
class Param:
    name: str
    type: str = "str"
    required: bool = True
    description: str = ""


@dataclass(frozen=True)
class Query:
    name: str
    description: str
    sql: str
    params: tuple = ()
    acl: tuple = field(default_factory=tuple)


def _authorizer(action, arg1, arg2, dbname, source):
    allowed = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION}
    if hasattr(sqlite3, "SQLITE_RECURSIVE"):
        allowed.add(sqlite3.SQLITE_RECURSIVE)
    return sqlite3.SQLITE_OK if action in allowed else sqlite3.SQLITE_DENY


def connect_read_only(db_path: Path, budget_s: float = TIME_BUDGET_S) -> sqlite3.Connection:
    """Locks 1, 2 and 4: a read-only file handle, query_only, the read-only authorizer and a time budget."""
    conn = sqlite3.connect(Path(db_path).resolve().as_uri() + "?mode=ro", uri=True, check_same_thread=False)
    conn.execute("PRAGMA query_only = ON")
    conn.set_authorizer(_authorizer)
    deadline = time.monotonic() + budget_s
    conn.set_progress_handler(lambda: 1 if time.monotonic() > deadline else 0, 10_000)   # non-zero = stop the query
    return conn


def check_statement(sql: str) -> str | None:
    """Lock 3. Return an error message, or None if sql is one SELECT/WITH statement."""
    body = sql.strip().rstrip(";").strip()
    if not re.match(r"(?is)^(select|with)\b", body):
        return "must start with SELECT or WITH"
    if not sqlite3.complete_statement(body + ";") or ";" in _strip_strings(body):
        return "must be exactly one statement"
    return None


def _strip_strings(sql: str) -> str:
    return re.sub(r"'(?:[^']|'')*'", "''", sql)


def _parse(item: dict, where: str) -> Query:
    if not isinstance(item, dict):
        raise QueryError("%s: each query is a mapping" % where)
    name = str(item.get("name", ""))
    if not NAME.match(name):
        raise QueryError("%s: name %r must be snake_case" % (where, name))
    sql = str(item.get("sql", "")).strip()
    problem = check_statement(sql)
    if problem:
        raise QueryError("%s: %s: sql %s" % (where, name, problem))
    params = []
    for p in item.get("params") or []:
        p = {"name": p} if isinstance(p, str) else p
        kind = ALIASES.get(str(p.get("type", "str")), str(p.get("type", "str")))
        if kind not in TYPES:
            raise QueryError("%s: %s: param %s type must be one of %s" % (where, name, p.get("name"),
                                                                       ", ".join(list(TYPES) + list(ALIASES))))
        params.append(Param(str(p["name"]), kind, bool(p.get("required", True)), str(p.get("description", ""))))
    used, declared = set(PARAM.findall(_strip_strings(sql))), {p.name for p in params}
    if used != declared:
        raise QueryError("%s: %s: sql uses %s but params declares %s" % (where, name, sorted(used), sorted(declared)))
    acl = item.get("acl") or ()
    acl = tuple(g.strip() for g in (acl.split(",") if isinstance(acl, str) else acl) if str(g).strip())
    return Query(name, str(item.get("description", "")).strip(), sql.rstrip(";"), tuple(params), acl)


def parse_queries(raw, where: str = "queries.yaml") -> list[Query]:
    items = raw.get("queries", raw) if isinstance(raw, dict) else raw
    if not isinstance(items, list):
        raise QueryError("%s: expected a list of queries" % where)
    out = [_parse(item, "%s[%d]" % (where, i)) for i, item in enumerate(items)]
    names = [q.name for q in out]
    if len(set(names)) != len(names):
        raise QueryError("%s: query names must be unique" % where)
    return out


class Catalog:
    """The named queries of one data dir, bound to its read-only database."""

    def __init__(self, db_path: Path, queries: list[Query], max_rows: int = MAX_ROWS):
        self.db_path, self.max_rows = Path(db_path), max_rows
        self.queries = {q.name: q for q in queries}

    @classmethod
    def load(cls, data_dir) -> "Catalog | None":
        """<data_dir>/queries.yaml + <data_dir>/db.sqlite, or None if either is missing."""
        qfile, db = Path(data_dir) / "queries.yaml", Path(data_dir) / "db.sqlite"
        if not (qfile.exists() and db.exists()):
            return None
        import yaml
        return cls(db, parse_queries(yaml.safe_load(qfile.read_text(encoding="utf-8")) or [], str(qfile)))

    def validate(self) -> dict:
        """Prepare every query against the database without running it. Returns {name: error or None}."""
        out = {}
        with closing(connect_read_only(self.db_path)) as conn:
            for q in self.queries.values():
                try:
                    conn.execute("EXPLAIN " + q.sql, {p.name: None for p in q.params})
                    out[q.name] = None if q.acl else "no acl: nobody may run it (deny by default)"
                except sqlite3.Error as e:
                    out[q.name] = str(e)
        return out

    def spec(self) -> dict:
        """The query_data tool for the model: the query names are an enum, so it cannot invent one."""
        lines = ["%s(%s): %s" % (q.name, ", ".join(p.name + ("" if p.required else "?") for p in q.params), q.description)
                 for q in self.queries.values()]
        return {"type": "function", "function": {
            "name": "query_data",
            "description": "Run one named, read-only query on the company's data and get rows back. "
                           "Use it for counts, totals, lists and lookups in tables; use the knowledge base for how-to "
                           "questions. You cannot write SQL. Queries:\n" + "\n".join(lines),
            "parameters": {"type": "object", "properties": {
                "query": {"type": "string", "enum": sorted(self.queries)},
                "params": {"type": "object", "description": "the query's parameters by name"}},
                "required": ["query"]}}}

    def _bind(self, q: Query, given) -> dict:
        given = given or {}
        if not isinstance(given, dict):
            raise QueryError("params must be an object")
        unknown = set(given) - {p.name for p in q.params}
        if unknown:
            raise QueryError("%s has no parameter %s; it takes: %s" % (q.name, ", ".join(sorted(unknown)),
                                                                     ", ".join(p.name for p in q.params) or "none"))
        bound = {}
        for p in q.params:
            v = given.get(p.name)
            if v is None or v == "":
                if p.required:
                    raise QueryError("%s needs parameter %s (%s)" % (q.name, p.name, p.description or p.type))
                bound[p.name] = None
                continue
            try:
                if p.type == "date":
                    v = dt.date.fromisoformat(str(v)).isoformat()
                elif p.type == "int" and not (isinstance(v, int) or str(v).lstrip("-").isdigit()):
                    raise ValueError(v)
                else:
                    v = TYPES[p.type](v)
            except (TypeError, ValueError):
                raise QueryError("%s: %s must be a %s%s" % (q.name, p.name, p.type,
                                                            " (YYYY-MM-DD)" if p.type == "date" else "")) from None
            if isinstance(v, str) and len(v) > 200:
                raise QueryError("%s: %s is too long" % (q.name, p.name))
            bound[p.name] = int(v) if p.type == "int" else v
        return bound

    def run(self, name: str, params=None, groups=None, limit: int | None = None) -> dict:
        """Run query name. Returns {"query", "columns", "rows", "row_count", "truncated"}. Raises QueryError."""
        q = self.queries.get(name)
        if q is None:
            raise QueryError("unknown query %r; available: %s" % (name, ", ".join(sorted(self.queries))))
        groups = set(groups or ())
        if not groups or not groups & set(q.acl or ()):
            raise QueryError("you may not run %s" % name)   # deny by default, the same rule as the KB
        bound = self._bind(q, params)
        cap = max(1, min(int(limit or self.max_rows), self.max_rows))
        with closing(connect_read_only(self.db_path)) as conn:
            try:
                cur = conn.execute(q.sql, bound)
                rows = cur.fetchmany(cap + 1)
            except sqlite3.OperationalError as e:
                raise QueryError("%s failed: %s" % (name, "took too long" if "interrupt" in str(e) else e)) from None
            cols = [d[0] for d in cur.description or ()]
        return {"query": name, "columns": cols, "rows": [list(r) for r in rows[:cap]], "row_count": min(len(rows), cap),
                "truncated": len(rows) > cap}
