r"""Ingest: turn a company's messy data estate into an AI-ready Atlas data dir (live week 2, milestone `ingest`).

  python -m atlas.ingest core --out var\curated\core
  python -m atlas.ingest bank --out var\curated\bank --max-tokens 300
  set ATLAS_DATA_DIR=var\curated\core   (PowerShell: $env:ATLAS_DATA_DIR = "var\curated\core")

Modules, in the order the data flows:
  source.py    find the estate, read MANIFEST.json and the document catalogue
  loaders.py   one loader per file format; ocr.py for pictures of text
  clean.py     what is fit for the KB, and why the rest is not      <- TODO(ingest): dedupe, resolve_versions, redact
  chunk.py     sections within a token budget                        <- TODO(ingest): chunk
  store.py     tables -> a read-only SQLite file for query_data
  report.py    ingest-report.json and .md
  pipeline.py  runs it all
"""
from .pipeline import run  # noqa: F401
