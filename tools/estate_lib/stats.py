"""`estate.py stats`: what is in a built estate and roughly how many tokens it costs.

Token counts are estimates: characters / 4 (a common rule of thumb for English with GPT-style tokenizers).
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from . import md
from .build import TEXT_SUFFIXES

CHARS_PER_TOKEN = 4


def tokens(chars: int) -> int:
    return (int(chars) + CHARS_PER_TOKEN - 1) // CHARS_PER_TOKEN


def curated_chars(est) -> dict:
    """Authored prose a good pipeline would keep: current docs (deduplicated), message bodies without
    quotes/signatures/disclaimers, transcript text. Tables and DB rows go to SQL, so they add 0 here."""
    seen = set()
    docs = 0
    for d in est.docs:
        if str(d.fm.get("status", "current")) != "current":
            continue
        text = md.blocks_to_text(md.parse(d.body), d.title)
        key = hashlib.sha256(re.sub(r"\s+", " ", text.lower()).encode()).hexdigest()
        if key in seen:
            continue
        seen.add(key)
        docs += len(text)
    threads = sum(len(str(m.get("body") or "")) for t in est.threads for m in (t.get("messages") or [])
                  if isinstance(m, dict))
    trans = sum(len(str(u.get("text") or "")) for t in est.transcripts for u in (t.get("turns") or [])
                if isinstance(u, dict))
    return {"docs": docs, "threads": threads, "transcripts": trans}


def stats(est, build_dir: Path | None = None) -> dict:
    target = Path(build_dir) if build_dir else est.build_dir
    mpath = target / "MANIFEST.json"
    if not mpath.is_file():
        return {"estate": est.name, "built": False, "hint": "run: python tools/estate.py build %s" % est.name}
    man = json.loads(mpath.read_text(encoding="utf-8"))
    kinds = {}
    for f in man["files"]:
        k = kinds.setdefault(f["kind"], {"files": 0, "bytes": 0, "naive_tokens": 0, "text_tokens": 0})
        k["files"] += 1
        k["bytes"] += f["bytes"]
        suffix = Path(f["path"]).suffix.lower()
        naive_chars = f["bytes"] if suffix in TEXT_SUFFIXES else f.get("text_chars", 0)
        k["naive_tokens"] += tokens(naive_chars)
        k["text_tokens"] += tokens(f.get("text_chars", 0))
    cur = curated_chars(est)
    out = {
        "estate": est.name, "built": True, "small": man.get("small", False),
        "sources": {"docs": len(est.docs), "threads": len(est.threads), "transcripts": len(est.transcripts),
                    "sheets": len(est.sheets), "forms": len(est.forms),
                    "form_instances": sum(len(f.get("instances") or []) for f in est.forms),
                    "defects": len(est.defects)},
        "files": man["totals"]["files"], "bytes": man["totals"]["bytes"],
        "megabytes": round(man["totals"]["bytes"] / 1e6, 2), "by_kind": kinds,
        "naive_tokens": sum(k["naive_tokens"] for k in kinds.values()),
        "text_tokens": sum(k["text_tokens"] for k in kinds.values()),
        "curated_tokens_estimate": tokens(sum(cur.values())),
        "curated_breakdown_tokens": {k: tokens(v) for k, v in cur.items()},
        "token_rule": "characters / %d" % CHARS_PER_TOKEN,
    }
    out["reduction_vs_naive"] = round(1 - out["curated_tokens_estimate"] / out["naive_tokens"], 3) \
        if out["naive_tokens"] else 0.0
    return out


def format_stats(s: dict) -> str:
    if not s.get("built"):
        return "%s: not built yet (%s)" % (s["estate"], s["hint"])
    lines = ["%s%s: %d files, %.2f MB" % (s["estate"], " (small build)" if s["small"] else "", s["files"],
                                          s["bytes"] / 1e6),
             "  sources: " + ", ".join("%s %d" % kv for kv in s["sources"].items()),
             "  %-11s %6s %11s %13s %12s" % ("kind", "files", "bytes", "naive tokens", "text tokens")]
    for k, v in sorted(s["by_kind"].items()):
        lines.append("  %-11s %6d %11d %13d %12d" % (k, v["files"], v["bytes"], v["naive_tokens"], v["text_tokens"]))
    cb = s["curated_breakdown_tokens"]
    lines += [
        "  %-11s %6d %11d %13d %12d" % ("TOTAL", s["files"], s["bytes"], s["naive_tokens"], s["text_tokens"]),
        "  built size : %d files, %d bytes (%.2f MB)" % (s["files"], s["bytes"], s["bytes"] / 1e6),
        "  token estimates (method: %s, rounded up per file; not a real tokenizer):" % s["token_rule"],
        "    1. naive dump     : %10d  text files read as-is (markup, headers, base64), binaries as their text"
        % s["naive_tokens"],
        "    2. parsed text    : %10d  text a parser extracts from every file, before any cleaning"
        % s["text_tokens"],
        "    3. curated prose  : %10d  current de-duplicated doc bodies %d + authored message bodies %d + transcripts %d"
        % (s["curated_tokens_estimate"], cb["docs"], cb["threads"], cb["transcripts"]),
        "                                  measured BEFORE cleaning and redaction; tables, DB rows, logs, records,",
        "                                  form fields and generated threads are not counted",
        "    reduction 3 vs 1  : %9.1f%%" % (100 * s["reduction_vs_naive"]),
    ]
    return "\n".join(lines)
