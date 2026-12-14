"""Load the knowledge base and split it into chunks (provided, not a TODO).

Each article in data/kb/*.md has two parts:
  - **Front matter**: a header block with title, acl, owner and updated.
  - Sections that start with "## ".
The **acl** (access control list) names the groups that may read the article.

A **chunk** is one piece of an article that search can return on its own.
We make one chunk per section, as in Unit 3 lesson 1, because a section is one idea.
The section heading stays with its chunk, so the chunk still makes sense alone.

Every chunk keeps its article's acl. Retrieval filters on it.
So a user only gets chunks from articles they may read (Unit 3 lesson 4).
"""
import hashlib
import re
from pathlib import Path

from .config import ROOT

KB_DIR = ROOT / "data" / "kb"


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def parse(doc_id: str, raw: str) -> dict:
    raw = raw.replace("\r\n", "\n")
    m = re.match(r"---\n(.*?)\n---\n", raw, re.S)
    if not m:
        raise ValueError(doc_id + ": missing front matter")
    meta = dict(line.split(":", 1) for line in m.group(1).splitlines() if ":" in line)
    meta = {k.strip(): v.strip() for k, v in meta.items()}
    acl = [g.strip() for g in meta.get("acl", "").split(",") if g.strip()]
    if not acl:
        raise ValueError(doc_id + ": every article needs an acl; there is no public-by-default")
    return {"doc_id": doc_id, "title": meta["title"], "acl": acl, "updated": meta.get("updated", ""),
            "body": raw[m.end():]}


def chunk(doc: dict) -> list[dict]:
    """One chunk per "## " section. Text before the first heading becomes an "Overview" chunk."""
    parts = re.split(r"^## +(.+)$", doc["body"], flags=re.M)
    sections = [("Overview", parts[0])] + list(zip(parts[1::2], parts[2::2]))
    out = []
    for section, text in sections:
        text = " ".join(text.split())
        if not text:
            continue
        cid = doc["doc_id"] + "#" + slug(section)
        out.append({"id": cid, "doc_id": doc["doc_id"], "title": doc["title"], "section": section.strip(),
                    "text": text, "acl": doc["acl"], "url": "kb/" + doc["doc_id"] + ".md#" + slug(section),
                    "hash": hashlib.sha256((doc["title"] + "|" + section + "|" + text + "|" + ",".join(doc["acl"])).encode("utf-8")).hexdigest()[:16]})
    return out


def load(kb_dir: Path = KB_DIR) -> list[dict]:
    chunks = []
    for p in sorted(Path(kb_dir).glob("*.md")):
        chunks += chunk(parse(p.stem, p.read_text(encoding="utf-8")))
    return chunks
