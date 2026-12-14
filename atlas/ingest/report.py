"""The ingest report: what came in, what went out, what was dropped and why, and what it saves.

It is written twice: ingest-report.json for tools and tests, ingest-report.md for people (the customer's
data owner reads this one). It has no timestamps, so the same estate always gives the same report.
Token counts are estimates: characters / 4. Say so whenever you quote them.
"""
import json
from collections import Counter
from pathlib import Path

PROMPT_OVERHEAD = 300        # system prompt + question + answer instructions, per question (tokens)
NAIVE_CHUNK = 512            # a fixed-size chunk cut from the uncleaned text


def _norm(where: str) -> str:
    w = str(where).replace("\\", "/").strip()
    return w.rsplit("/", 1)[-1].rsplit(".", 1)[0] if ("/" in w or "." in w) else w


def _generated(place: str, where: str) -> bool:
    """'gen.records' in defects.yaml means 'the rows gen.py made': raw/records/*, raw/logs/*, raw/db/*, GEN-TH-*."""
    if not place.startswith("gen."):
        return False
    what, where = place[4:], str(where).replace("\\", "/").lower()
    folder = {"tables": "db", "threads": "email"}.get(what, what)
    return where.startswith("raw/%s/" % folder) or (what == "threads" and where.startswith("gen-th"))


def landed(entries: list, docs: list = ()) -> dict:
    """defect id -> the source ids, files and doc ids the engine says it landed in (MANIFEST.json "defects")."""
    places, by_rel = {}, {}
    for e in entries:
        for d in getattr(e, "defects", None) or []:
            places.setdefault(d, set()).update([e.rel] + [s.strip() for s in e.source.split(",") if s.strip()])
            by_rel.setdefault(e.rel, set()).add(d)
    for doc in docs:                                   # a chat channel's doc path is the folder of its day files
        for rel, ids in by_rel.items():
            if doc.path and (rel == doc.path or rel.startswith(doc.path.rstrip("/") + "/")):
                for d in ids:
                    places[d].add(doc.id)
    return places


def score_defects(defects: list, findings: list, landed: dict = None) -> dict:
    """Which planted defects (defects.yaml) the pipeline found. A defect counts as found when a finding has
    the same kind and points at one of the defect's places: a source id or file from defects.yaml, or one of
    the files and source ids the manifest says it landed in. The pipeline never reads this to decide what to
    do; it is only the answer key."""
    by_kind = {}
    for f in findings:
        by_kind.setdefault(f.kind, []).append(f)
    found, missed, kinds = [], [], Counter()
    for d in defects:
        places = d.get("where") or []
        places = [places] if isinstance(places, str) else places
        raw_places = [str(p) for p in places]
        extra = sorted((landed or {}).get(str(d.get("id")), ()))
        places = {_norm(p) for p in raw_places if not p.startswith("gen.")}
        ids = places | {_norm(p) for p in extra}
        hits = [f for f in by_kind.get(d.get("kind"), []) if _norm(f.where) in ids
                or any(p and p in f.detail for p in places) or any(_generated(p, f.where) for p in raw_places)]
        kinds[d.get("kind")] += 1
        row = {"id": d.get("id"), "kind": d.get("kind"), "where": sorted(raw_places)}
        (found if hits else missed).append(row)
    return {"planted": len(defects), "detected": len(found), "found": found, "missed": missed,
            "planted_kinds": dict(sorted(kinds.items()))}


def economics(raw_tokens: int, raw_prose_tokens: int, curated_tokens: int, chunks: int, top_k: int,
              price_in_per_m: float) -> dict:
    """Input tokens per question, and dollars per 1,000 questions, for three ways to answer."""
    avg = round(curated_tokens / chunks) if chunks else 0
    per_q = {"dump_everything": raw_tokens + PROMPT_OVERHEAD,
             "naive_rag": top_k * NAIVE_CHUNK + PROMPT_OVERHEAD,
             "curated_rag": top_k * avg + PROMPT_OVERHEAD}
    return {"estimate": "tokens = characters / 4", "price_in_per_million_usd": price_in_per_m, "top_k": top_k,
            "tokens_raw_all": raw_tokens, "tokens_raw_prose": raw_prose_tokens, "tokens_curated_kb": curated_tokens,
            "curated_chunks": chunks, "avg_chunk_tokens": avg,
            "reduction_prose_pct": round(100 * (1 - curated_tokens / raw_prose_tokens), 1) if raw_prose_tokens else 0.0,
            "input_tokens_per_question": per_q,
            "usd_per_1000_questions": {k: round(v * price_in_per_m / 1e6 * 1000, 2) for k, v in per_q.items()}}


def write(out: Path, report: dict) -> None:
    out = Path(out)
    (out / "ingest-report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (out / "ingest-report.md").write_text(markdown(report), encoding="utf-8")


def markdown(r: dict) -> str:
    e, d, k = r["economics"], r["defects"], r["docs"]
    lines = ["# Ingest report: %s" % r["estate"], "",
             "Estate `%s` (as of %s) -> curated data dir `%s`. OCR mode: %s. Chunk budget: %d tokens."
             % (r["estate"], r["as_of"], r["out"], r["ocr_mode"], r["max_tokens"]), "",
             "## Summary", "",
             "| | |", "|---|---|",
             "| Raw files | %d |" % r["inputs"]["files"],
             "| Prose copies loaded | %d (%d distinct sources) |" % (k["in"], k["sources"]),
             "| Documents in the curated KB | %d (%d chunks) |" % (k["out"], e["curated_chunks"]),
             "| Dropped | %d |" % sum(k["dropped"].values()),
             "| Quarantined (not indexed) | %d |" % sum(k["quarantined"].values()),
             "| Tables in db.sqlite | %d (%d rows) |" % (len(r["tables"]), sum(r["tables"].values())),
             "| Planted defects detected | %d of %d |" % (d["detected"], d["planted"]),
             "| Tokens, prose before -> after | %s -> %s (%s%% less) |" % (f"{e['tokens_raw_prose']:,}", f"{e['tokens_curated_kb']:,}", e["reduction_prose_pct"]),
             "", "Token counts are estimates (characters / 4).", "",
             "## Cost per question", "",
             "| Approach | Input tokens per question | USD per 1,000 questions at $%s per million |" % e["price_in_per_million_usd"],
             "|---|---|---|"]
    for name in ("dump_everything", "naive_rag", "curated_rag"):
        lines.append("| %s | %s | %s |" % (name.replace("_", " "), f"{e['input_tokens_per_question'][name]:,}",
                                         f"{e['usd_per_1000_questions'][name]:,.2f}"))
    lines += ["", "## Inputs by kind", "", "| Kind | Files |", "|---|---|"]
    lines += ["| %s | %d |" % (kind, n) for kind, n in r["inputs"]["by_kind"].items()]
    lines += ["", "## Dropped and quarantined", "", "| Reason | Docs |", "|---|---|"]
    lines += ["| %s | %d |" % (why, n) for why, n in list(k["dropped"].items()) + list(k["quarantined"].items())]
    lines += ["", "## Findings", "", "| Kind | Count | What the pipeline did |", "|---|---|---|"]
    for kind, row in r["findings_by_kind"].items():
        lines.append("| %s | %d | %s |" % (kind, row["count"], ", ".join(row["actions"])))
    lines += ["", "## Planted defects (defects.yaml)", "",
              "Detected %d of %d. A defect counts when a finding has the same kind and points at the same place." % (d["detected"], d["planted"]),
              "", "Missed (fix at source, or add a detector):", ""]
    lines += ["- %s %s: %s" % (m["id"], m["kind"], ", ".join(m["where"])) for m in d["missed"]] or ["- none"]
    lines += ["", "## Personal data and secrets redacted", ""]
    lines += ["- %s: %d" % (kind, n) for kind, n in sorted(r["pii_redacted"].items())] or ["- none"]
    lines += ["", "## Golden set", "", "%d cases written to golden.json, %d to golden-sql.json, %d skipped."
              % (r["golden"]["cases"], r["golden"]["sql_cases"], len(r["golden"]["skipped"]))]
    lines += ["- %s: %s" % (s["id"], s["why"]) for s in r["golden"]["skipped"][:20]]
    if r.get("policy_gaps"):
        lines += ["", "## Autonomy policy gaps", "", "These tools in golden\\actions.jsonl have no tier, so they are T4 (refused):", ""]
        lines += ["- %s" % t for t in r["policy_gaps"]]
    if r.get("skipped_files"):
        lines += ["", "## Files not loaded", ""]
        lines += ["- %s: %s" % (s["path"], s["why"]) for s in r["skipped_files"][:30]]
        if len(r["skipped_files"]) > 30:
            lines.append("- ... and %d more (see ingest-report.json)" % (len(r["skipped_files"]) - 30))
    return "\n".join(lines) + "\n"
