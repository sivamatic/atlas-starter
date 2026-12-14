r"""python -m atlas.ingest <estate> --out var\curated\<name>   (see atlas/ingest/__init__.py)"""
import argparse
import sys

from . import ocr
from .pipeline import run
from .source import EstateError


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="python -m atlas.ingest", description="Turn a built estate into an Atlas data dir.")
    p.add_argument("estate", help="core, an examples folder name (bank, ...), or a path to an estate folder")
    p.add_argument("--out", help="output data dir (default: var\\curated\\<estate>)")
    p.add_argument("--ocr", choices=ocr.MODES, default="replay", help="replay (default, offline), tesseract or vision")
    p.add_argument("--max-tokens", type=int, default=350, help="token budget per chunk (default 350)")
    p.add_argument("--price-in-per-m", type=float, default=3.0, help="USD per million input tokens, for the cost table")
    a = p.parse_args(argv)
    adapter, model = None, ""
    if a.ocr == "vision":          # uses LLM_MODE, LLM_BASE_URL and LLM_MODEL from .env, like the rest of Atlas
        from .. import adapter as adapter_mod
        from ..config import load
        settings = load()
        adapter, model = adapter_mod.from_settings(settings), settings.model
    try:
        r = run(a.estate, a.out or "var/curated/" + a.estate.replace("\\", "/").rstrip("/").split("/")[-1],
                ocr_mode=a.ocr, max_tokens=a.max_tokens, price_in_per_m=a.price_in_per_m, adapter=adapter, model=model)
    except (EstateError, ocr.OCRMissing) as e:
        print("ingest: " + str(e), file=sys.stderr)
        return 2
    e, d = r["economics"], r["defects"]
    print("ingest %s -> %s" % (r["estate"], r["out"]))
    print("  docs: %d copies in, %d in the KB (%d chunks), %d dropped, %d quarantined"
          % (r["docs"]["in"], r["docs"]["out"], e["curated_chunks"], sum(r["docs"]["dropped"].values()),
             sum(r["docs"]["quarantined"].values())))
    print("  tables: %d in db.sqlite; queries: %d" % (len(r["tables"]), r["queries"]["count"]))
    print("  defects detected: %d of %d planted" % (d["detected"], d["planted"]))
    print("  tokens (chars/4): prose %s -> curated %s (%s%% less); everything raw %s"
          % (f"{e['tokens_raw_prose']:,}", f"{e['tokens_curated_kb']:,}", e["reduction_prose_pct"], f"{e['tokens_raw_all']:,}"))
    print("  report: %s\\ingest-report.md" % r["out"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
