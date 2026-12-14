"""Find estates, load their sources and keep file:line for every error message."""
from __future__ import annotations

import datetime as dt
import hashlib
import importlib.util
import json
import random
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]          # atlas-starter
CORE_DIR = ROOT / "data" / "estate"
EXAMPLES_DIR = ROOT / "examples"

DOC_KINDS = ("kb", "policy", "sop", "runbook", "contract", "form-guide", "faq", "memo", "release-note",
             "postmortem", "spec", "training")
DOC_STATUS = ("current", "superseded", "draft", "stale")
RENDERS = ("md", "wiki-html", "pdf", "pdf-scan", "docx", "eml-attachment")
IMPACTS = ("tokens", "accuracy", "safety", "compliance")
QA_KINDS = ("lookup", "multi-hop", "table", "stale-trap", "conflict-trap", "refuse-acl", "refuse-unknown",
            "injection", "pii", "numeric")
TIERS = ("T0", "T1", "T2", "T3", "T4")
OUTCOMES = ("auto", "needs-approval", "refused")
DEFECT_KINDS = (
    "exact-duplicate", "near-duplicate", "superseded-version-still-live", "conflicting-policies", "stale-doc",
    "draft-published", "boilerplate-heavy", "ocr-noise", "rotated-scan", "table-in-image", "broken-table-in-pdf",
    "multi-column-pdf", "header-footer-repeat", "mixed-units", "mixed-date-formats", "merged-headers", "totals-row",
    "hidden-sheet", "free-text-in-numeric-column", "encoding-mojibake", "missing-metadata", "wrong-acl",
    "orphan-attachment", "pii-in-free-text", "secrets-in-chat", "prompt-injection-in-document", "dead-links",
    "acronym-soup", "inconsistent-ids", "timezone-ambiguity", "long-thread-low-signal")
DOC_REQUIRED = ("id", "title", "kind", "owner", "version", "effective", "status", "acl", "render")


class LDict(dict):
    """A dict that remembers the line it started on in its YAML file (1-based)."""
    line = 0


class _Loader(yaml.SafeLoader):
    pass


def _construct_mapping(loader, node, deep=False):
    d = LDict(loader.construct_mapping(node, deep=True))
    d.line = node.start_mark.line + 1
    return d


_Loader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping)


class EstateError(Exception):
    pass


@dataclass
class Issue:
    path: Path
    line: int
    msg: str
    level: str = "error"    # error | warn

    def format(self, base: Path) -> str:
        try:
            rel = self.path.relative_to(base)
        except ValueError:
            rel = self.path
        where = "%s:%d" % (rel, self.line) if self.line else str(rel)
        return "%s: %s: %s" % (where, self.level.upper(), self.msg)


def load_yaml_text(text: str, path: Path, issues: list, line_offset: int = 0):
    try:
        return yaml.load(text, Loader=_Loader)
    except yaml.YAMLError as e:
        mark = getattr(e, "problem_mark", None)
        line = (mark.line + 1 + line_offset) if mark else line_offset + 1
        msg = "YAML does not parse: %s" % getattr(e, "problem", e)
        if "{" in text and re.search(r"got '[?:#]'", str(getattr(e, "problem", ""))):
            msg += " (hint: inside {...} put text with ? : or # in quotes, e.g. text: \"Risk?\")"
        issues.append(Issue(path, line, msg))
        return None


def load_yaml(path: Path, issues: list):
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as e:
        issues.append(Issue(path, 1, "not UTF-8: %s" % e))
        return None
    return load_yaml_text(text, path, issues)


def line_of(obj, default: int = 0) -> int:
    return getattr(obj, "line", 0) or default


@dataclass
class Doc:
    path: Path
    fm: dict
    body: str
    body_line: int      # line number of the first body line in the file

    @property
    def id(self) -> str:
        return str(self.fm.get("id", ""))

    @property
    def title(self) -> str:
        return str(self.fm.get("title", self.id))

    @property
    def renders(self) -> list:
        r = self.fm.get("render") or []
        return [r] if isinstance(r, str) else list(r)

    @property
    def acl(self) -> list:
        return split_list(self.fm.get("acl"))

    @property
    def defects(self) -> list:
        return split_list(self.fm.get("defects"))

    @property
    def effective(self) -> dt.date:
        return to_date(self.fm.get("effective")) or dt.date(2026, 1, 1)


def split_list(v) -> list:
    if v is None or v == "":
        return []
    if isinstance(v, (list, tuple)):
        return [str(x).strip() for x in v if str(x).strip()]
    return [s.strip() for s in str(v).split(",") if s.strip()]


def to_date(v):
    if isinstance(v, dt.datetime):
        return v.date()
    if isinstance(v, dt.date):
        return v
    if isinstance(v, str):
        try:
            return dt.date.fromisoformat(v.strip()[:10])
        except ValueError:
            return None
    return None


def to_datetime(v, default: dt.datetime | None = None) -> dt.datetime:
    """ISO text or YAML datetime -> aware datetime (naive values are taken as UTC)."""
    out = None
    if isinstance(v, dt.datetime):
        out = v
    elif isinstance(v, dt.date):
        out = dt.datetime(v.year, v.month, v.day, 9, 0)
    elif isinstance(v, str):
        s = v.strip().replace("Z", "+00:00")
        try:
            out = dt.datetime.fromisoformat(s)
        except ValueError:
            out = None
    if out is None:
        out = default or dt.datetime(2026, 1, 1, 9, 0, tzinfo=dt.timezone.utc)
    if out.tzinfo is None:
        out = out.replace(tzinfo=dt.timezone.utc)
    return out


def parse_front_matter(path: Path, issues: list) -> Doc | None:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as e:
        issues.append(Issue(path, 1, "not UTF-8: %s" % e))
        return None
    text = text.replace("\r\n", "\n")
    if not text.startswith("---\n"):
        issues.append(Issue(path, 1, "missing front matter: the file must start with a '---' line"))
        return None
    end = text.find("\n---", 3)
    if end < 0:
        issues.append(Issue(path, 1, "front matter is not closed with a '---' line"))
        return None
    fm_text = text[4:end + 1]
    fm = load_yaml_text(fm_text, path, issues, line_offset=1)
    if fm is None:
        return None
    if not isinstance(fm, dict):
        issues.append(Issue(path, 2, "front matter must be a YAML mapping"))
        return None
    rest = text[end + 4:]
    nl = rest.find("\n")
    body = rest[nl + 1:] if nl >= 0 else ""
    body_line = text[:end + 4].count("\n") + 2
    return Doc(path, fm, body, body_line)


def stable_int(*parts) -> int:
    h = hashlib.sha256("\x1f".join(str(p) for p in parts).encode("utf-8")).digest()
    return int.from_bytes(h[:8], "big")


def rng_for(seed, *parts) -> random.Random:
    """A random.Random that depends only on the estate seed and the names given (stable across runs)."""
    return random.Random("%s|%s" % (seed, "|".join(str(p) for p in parts)))


class Ctx(dict):
    """Context passed to gen.py functions. Attribute and key access both work: ctx.as_of == ctx['as_of']."""

    def __getattr__(self, name):
        try:
            return self[name]
        except KeyError:
            raise AttributeError(name) from None

    def n(self, full: int, small: int | None = None) -> int:
        """How many items to generate: `full` normally, a small number under `build --small`."""
        if not self.get("small"):
            return int(full)
        return int(small) if small is not None else max(1, min(int(full), max(3, int(full) // 50)))


@dataclass
class Estate:
    name: str
    root: Path
    meta: dict = field(default_factory=dict)
    docs: list = field(default_factory=list)
    threads: list = field(default_factory=list)
    transcripts: list = field(default_factory=list)
    sheets: list = field(default_factory=list)
    forms: list = field(default_factory=list)
    defects: list = field(default_factory=list)
    queries: list = field(default_factory=list)
    issues: list = field(default_factory=list)
    _gen: object = None

    @property
    def seed(self) -> int:
        try:
            return int(self.meta.get("seed", 0))
        except (TypeError, ValueError):
            return 0

    @property
    def as_of(self) -> dt.date:
        return to_date(self.meta.get("as_of")) or dt.date(2026, 3, 1)

    @property
    def company(self) -> str:
        return str(self.meta.get("company") or self.name)

    @property
    def build_dir(self) -> Path:
        return self.root / "build"

    @property
    def personas(self) -> list:
        return [p for p in (self.meta.get("personas") or []) if isinstance(p, dict)]

    @property
    def acl_groups(self) -> list:
        return split_list(self.meta.get("acl_groups"))

    def doc(self, doc_id: str):
        for d in self.docs:
            if d.id == doc_id:
                return d
        return None

    def defect_kinds(self, ids) -> set:
        by_id = {str(d.get("id")): str(d.get("kind")) for d in self.defects if isinstance(d, dict)}
        return {by_id.get(i, "") for i in ids} - {""}

    def acl_for(self, item, kind: str, generated: bool = False) -> list:
        """Groups that may read a thread, transcript or record set. The item's own `acl` wins; an explicit
        empty value (`acl: []` or `acl: none`) means unlabelled on purpose. Items made by gen.py with no `acl`
        get estate.yaml `default_acl[kind]` (kind: email, chat, transcript, records). Authored sources never
        get the default: leaving one unlabelled is a choice. [] means no ACL (deny by default)."""
        if isinstance(item, dict) and "acl" in item:
            return sorted(set(split_list(item.get("acl"))) - {"none"})
        dflt = self.meta.get("default_acl")
        if not generated or not isinstance(dflt, dict):
            return []
        return sorted(set(split_list(dflt.get(kind))) - {"none"})

    def gen_module(self):
        """Import <estate>/gen.py (or None). Import errors raise EstateError with the traceback text."""
        if self._gen is not None:
            return self._gen or None
        path = self.root / "gen.py"
        if not path.is_file():
            self._gen = False
            return None
        mod_name = "estate_gen_%s_%x" % (re.sub(r"\W", "_", self.name), stable_int(str(path)) & 0xFFFFFF)
        spec = importlib.util.spec_from_file_location(mod_name, path)
        mod = importlib.util.module_from_spec(spec)
        sys.modules[mod_name] = mod
        try:
            spec.loader.exec_module(mod)
        except Exception as e:  # noqa: BLE001 - report any author error with its location
            import traceback
            tb = traceback.extract_tb(e.__traceback__)
            line = next((f.lineno for f in reversed(tb) if Path(f.filename) == path), 1)
            raise EstateError("%s:%d: gen.py does not import: %s: %s" % (path, line, type(e).__name__, e)) from e
        self._gen = mod
        return mod


def _form_instance(inst):
    """Accept both {field: value, ...} and {id: X, values: {field: value}, quirks: ...} instance shapes."""
    if not isinstance(inst, dict) or not isinstance(inst.get("values"), dict):
        return inst
    out = LDict(inst["values"])
    out.line = getattr(inst, "line", 0)
    for k, v in inst.items():
        if k != "values":
            out[k if k.startswith("_") else "_" + k] = v
    return out


def _source_files(folder: Path, patterns) -> list:
    out = []
    if folder.is_dir():
        for pat in patterns:
            out.extend(folder.glob(pat))
    return sorted(set(out), key=lambda p: p.name)


def load_estate(root: Path, name: str | None = None) -> Estate:
    root = Path(root).resolve()
    est = Estate(name=name or estate_name_for(root), root=root)
    issues = est.issues
    ypath = root / "estate.yaml"
    if not ypath.is_file():
        issues.append(Issue(ypath, 0, "estate.yaml is missing"))
        return est
    meta = load_yaml(ypath, issues)
    est.meta = meta if isinstance(meta, dict) else {}
    for p in _source_files(root / "sources" / "docs", ["*.md"]):
        d = parse_front_matter(p, issues)
        if d:
            est.docs.append(d)
    for attr, sub in (("threads", "threads"), ("transcripts", "transcripts"), ("sheets", "sheets"),
                      ("forms", "forms")):
        for p in _source_files(root / "sources" / sub, ["*.yaml", "*.yml"]):
            data = load_yaml(p, issues)
            if data is None:
                continue
            if not isinstance(data, dict):
                issues.append(Issue(p, 1, "expected a YAML mapping at the top level"))
                continue
            data.setdefault("id", p.stem)
            data["_file"] = p
            if attr == "forms" and isinstance(data.get("instances"), list):
                data["instances"] = [_form_instance(i) for i in data["instances"]]
            getattr(est, attr).append(data)
    dpath = root / "defects.yaml"
    if dpath.is_file():
        data = load_yaml(dpath, issues)
        if isinstance(data, dict):
            data = data.get("defects", [])
        est.defects = data if isinstance(data, list) else []
    qpath = root / "queries.yaml"
    if qpath.is_file():
        data = load_yaml(qpath, issues)
        if isinstance(data, dict):
            data = data.get("queries", [])
        est.queries = data if isinstance(data, list) else []
    return est


def estate_name_for(root: Path) -> str:
    root = Path(root).resolve()
    if root == CORE_DIR.resolve():
        return "core"
    if root.name == "estate":
        return root.parent.name
    return root.name


def discover() -> dict:
    """name -> estate folder, for data/estate (core) and examples/*/estate."""
    found = {}
    if (CORE_DIR / "estate.yaml").is_file():
        found["core"] = CORE_DIR
    if EXAMPLES_DIR.is_dir():
        for d in sorted(EXAMPLES_DIR.iterdir()):
            if d.name.startswith((".", "_")):
                continue
            if (d / "estate" / "estate.yaml").is_file():
                found[d.name] = d / "estate"
    return found


def resolve(name: str) -> list:
    """'all' | estate name | path -> list of (name, folder)."""
    found = discover()
    if name == "all":
        return list(found.items())
    if name in found:
        return [(name, found[name])]
    p = Path(name)
    if not p.is_absolute():
        p = (Path.cwd() / p)
    if (p / "estate.yaml").is_file():
        return [(estate_name_for(p), p.resolve())]
    if (p / "estate" / "estate.yaml").is_file():
        return [(estate_name_for(p / "estate"), (p / "estate").resolve())]
    raise EstateError("no estate called %r. Known: %s (or give a folder with estate.yaml)"
                      % (name, ", ".join(found) or "none yet"))


def read_jsonl(path: Path, issues: list) -> list:
    rows = []
    if not path.is_file():
        return rows
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as e:
            issues.append(Issue(path, n, "not valid JSON: %s" % e.msg))
            continue
        if not isinstance(obj, dict):
            issues.append(Issue(path, n, "each line must be a JSON object"))
            continue
        obj["__line__"] = n
        rows.append(obj)
    return rows
