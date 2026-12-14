r"""Find an estate and read what the pipeline may trust about it: the manifest, the catalogue and the golden set.

An **estate** is a company's data as an FDE finds it (see ESTATE.md):
  <estate>\estate.yaml         who the company is, its people (personas) and their groups
  <estate>\sources\            what the authors wrote. The docs' front matter is the **document catalogue**:
                               in a real project this is the DMS or wiki export (owner, version, status, acl).
  <estate>\build\raw\...       the files as they sit in the company's systems: HTML, PDF, scans, mail, chat, ...
  <estate>\build\MANIFEST.json one row per raw file: path, kind, source id
The pipeline reads document BODIES only from build\raw. From sources\ it reads only metadata, as a real
pipeline reads a DMS export. defects.yaml is the answer key: it is used to SCORE the report, never to clean.
"""
import json
import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from ..config import ROOT


class EstateError(ValueError):
    """The estate is missing or not built."""


def resolve(name_or_path: str) -> Path:
    """core = data\\estate; another name = examples\\<name>\\estate; otherwise a path to an estate folder."""
    if name_or_path == "core":
        return ROOT / "data" / "estate"
    named = ROOT / "examples" / name_or_path / "estate"
    if (named / "estate.yaml").exists():
        return named
    path = Path(name_or_path)
    path = path if path.is_absolute() else (Path.cwd() / path)
    if (path / "estate.yaml").exists():
        return path.resolve()
    raise EstateError("no estate %r: use core, an examples folder name, or a folder with estate.yaml" % name_or_path)


def front_matter(text: str) -> dict:
    text = text.replace("\r\n", "\n")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    try:
        meta = yaml.safe_load(m.group(1))
    except yaml.YAMLError:
        return {}
    return meta if isinstance(meta, dict) else {}


def as_list(value) -> list:
    if value is None or value == "":
        return []
    if isinstance(value, (list, tuple)):
        return [str(v).strip() for v in value if str(v).strip()]
    return [s.strip() for s in str(value).split(",") if s.strip()]


def _yaml(path: Path, default):
    if not path.exists():
        return default
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return default if data is None else data


def _jsonl(path: Path) -> list:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


@dataclass
class Entry:
    """One raw file from MANIFEST.json."""
    path: Path          # absolute
    rel: str            # as written in the manifest, with forward slashes
    kind: str           # wiki, pdf, scans, docx, email, chat, transcripts, sheets, forms, db, logs, records
    source: str = ""    # the source id it was rendered from, if any (some files carry two, comma-separated)
    defects: list = field(default_factory=list)   # planted defect ids that landed in this file (for scoring only)
    acl: list = field(default_factory=list)       # who may read it, as the export labelled the file ([] = unlabelled)


@dataclass
class Estate:
    root: Path
    name: str
    info: dict
    build: Path
    entries: list
    catalogue: dict                       # source id -> metadata (docs, threads, transcripts, sheets, forms)
    defects: list = field(default_factory=list)
    qa: list = field(default_factory=list)
    actions: list = field(default_factory=list)

    @property
    def acl_groups(self) -> set:
        groups = set(as_list(self.info.get("acl_groups")))
        for p in self.info.get("personas") or []:
            groups |= set(as_list(p.get("groups")))
        return groups


def _kind_of(rel: str, declared: str) -> str:
    parts = rel.replace("\\", "/").split("/")
    if "raw" in parts and parts.index("raw") + 1 < len(parts) - 1:
        return parts[parts.index("raw") + 1]
    return declared or parts[0]


def _manifest(build: Path) -> list:
    path = build / "MANIFEST.json"
    if not path.exists():
        raise EstateError("%s is missing: build the estate first (python tools\\estate.py build <name>)" % path)
    raw = json.loads(path.read_text(encoding="utf-8"))
    rows = raw.get("files", raw.get("entries", [])) if isinstance(raw, dict) else raw
    entries = []
    for row in rows:
        rel = str(row["path"]).replace("\\", "/")
        full = build / rel if (build / rel).exists() else build.parent / rel
        source = row.get("source_id", row.get("source", "")) or ""
        entries.append(Entry(full, rel, _kind_of(rel, str(row.get("kind", ""))), str(source),
                             [str(d) for d in row.get("defects") or []], as_list(row.get("acl"))))
    return sorted(entries, key=lambda e: e.rel)


def _catalogue(root: Path) -> dict:
    """Metadata only: front matter of sources\\docs\\*.md, and the top-level keys of the other source YAML files."""
    cat = {}
    for p in sorted((root / "sources" / "docs").glob("*.md")):
        meta = front_matter(p.read_text(encoding="utf-8"))
        if meta.get("id"):
            cat[str(meta["id"])] = {**meta, "source_type": "doc"}
    for sub in ("threads", "transcripts", "sheets", "forms"):
        for p in sorted((root / "sources" / sub).glob("*.y*ml")):
            data = _yaml(p, {})
            if not isinstance(data, dict):
                continue
            sid = str(data.get("id") or p.stem)
            keep = {k: v for k, v in data.items() if not isinstance(v, (list, dict)) or k in ("acl", "defects")}
            cat[sid] = {**keep, "source_type": sub[:-1] if sub.endswith("s") else sub}
    return cat


def load(name_or_path: str) -> Estate:
    root = resolve(name_or_path)
    info = _yaml(root / "estate.yaml", {})
    build = root / "build"
    if not (build / "MANIFEST.json").exists() and (root / "prebuilt" / "MANIFEST.json").exists():
        build = root / "prebuilt"      # a small committed build (the test fixture uses this)
    defects = _yaml(root / "defects.yaml", [])
    if isinstance(defects, dict):
        defects = defects.get("defects", [])
    return Estate(root=root, name=str(info.get("name") or root.parent.name), info=info, build=build,
                  entries=_manifest(build), catalogue=_catalogue(root), defects=list(defects or []),
                  qa=_jsonl(root / "golden" / "qa.jsonl"), actions=_jsonl(root / "golden" / "actions.jsonl"))
