# The estate engine

A **data estate** is all the messy files a company really has: wiki pages, PDFs, scans, e-mail, chat,
meeting transcripts, spreadsheets, forms, a database and logs. Atlas has to answer questions from it.

You do not commit these files. You write short, readable **sources** (Markdown and YAML), and the engine,
`tools/estate.py`, **renders** them into realistic raw files under `<estate>/build/`. The output is
deterministic: the same sources always give the same bytes, so every learner sees the same estate.

```
sources (you write)              engine                 build/ (generated, git-ignored)
-------------------          ---------------           --------------------------------
estate.yaml, sources/*  -->  check  -> build  -->      raw/wiki, raw/pdf, raw/scans, raw/email,
gen.py, defects.yaml                                   raw/chat, raw/sheets, raw/forms, raw/db ...
golden/*.jsonl                                         ocr-replay/, MANIFEST.json
```

The smallest complete example of every source type is in
[`tests/fixtures/estate-sample/`](tests/fixtures/estate-sample/) (Tailwind Outfitters, IT helpdesk).
Copy its shapes. A short quick reference is in `tools/estate_lib/READY`.

## 1. Commands

Run these from `atlas-starter`, with the venv Python.

```powershell
.venv\Scripts\python tools\estate.py list                                    # estates and whether they are built
.venv\Scripts\python tools\estate.py check <name|path|all> [--strict] [-v]   # validate sources
.venv\Scripts\python tools\estate.py build <name|path|all> [--small] [--out DIR]
.venv\Scripts\python tools\estate.py stats <name|path|all> [--json]          # sizes and token estimates
```

- `<name>` is `core` (the estate in `data/estate`) or an example folder name: `bank`, `devops`, `erp-sop`,
  `healthcare`, `mortgage-docs`. You can also pass a path to any estate folder.
- `check` prints errors as `file:line: message`, so your editor can jump to the line. Missing volume
  targets are warnings. With `--strict` they are errors.
- `build` writes to `<estate>/build/` (or `--out DIR`). It deletes and rewrites only the folders it owns.
- `--small` makes a quick build for tests and CI: generated data is cut to about 1/50 (at least 3 items),
  and only a few PDFs, scans and DOCX files are rendered. Authored threads, docs and golden files stay.

## 2. Estate layout

```
<estate>/
  estate.yaml          name, company, story, seed, as_of, personas, targets, acl_groups
  sources/docs/        one Markdown file per document, YAML front matter on top
  sources/threads/     e-mail and chat threads (YAML)
  sources/transcripts/ meeting transcripts (YAML)
  sources/sheets/      spreadsheet and CSV specs (YAML)
  sources/forms/       form templates and filled-in instances (YAML)
  gen.py               optional: generated tables, threads, logs, records, sheet rows
  db/schema.sql        tables and views for the SQLite database
  queries.yaml         named, read-only SQL queries (Atlas never writes free SQL)
  defects.yaml         planted problems, each with symptom, impact, fix and how to detect it
  golden/qa.jsonl, tasks.jsonl, actions.jsonl   the answer key for evaluation
  DATA-CARD.md, READINESS.md
```

Useful `estate.yaml` keys besides the required ones: `email_domain` (default `<company>.example`),
`wiki_space` (the wiki space name), `default_acl` (section below), and `fixture: true` (skip volume targets; only for test fixtures).

### Documents

```yaml
---
id: KB-101
title: VPN troubleshooting for staff
kind: kb            # kb policy sop runbook contract form-guide faq memo release-note postmortem spec training
owner: IT Service Desk
version: "2.1"
effective: 2026-01-15
status: current     # current superseded draft stale
supersedes: KB-100
acl: all-staff
render: [wiki-html, pdf]   # any of: md wiki-html pdf pdf-scan docx eml-attachment
defects: [D-001]
---
## Body in Markdown ...
```

**Length.** A doc body should be 200 to 1,500 words. `check` warns under 200 words, except for **short
records**: a scanned record, invoice, W-2, pay stub or field list, where a short body is the realistic shape.
These are exempt in two ways:

- docs whose only render target is `pdf-scan` are exempt automatically;
- any other short record can opt out with `extract: true` in its front matter (for example a mortgage `loan-*`
  document rendered as `pdf` or `docx`).

Do not use `extract: true` to hide a thin policy, SOP or KB article. Those need real content.

Each `render` value gives one raw file: `raw/md/<id>.md`, `raw/wiki/<Title-Slug>_<pageid>.html`,
`raw/pdf/<id>.pdf`, `raw/scans/<id>.pdf` (plus `ocr-replay/scans/<id>.txt`), `raw/docx/<id>.docx`, or
`raw/email/<id>/01.eml` with the PDF attached (the attachment is named after the title, for example
`Remote_access_and_VPN_policy.pdf`).

### Threads, transcripts, sheets, forms

- **E-mail thread**: `kind: email`, `subject`, `messages` with `from`, `to`, `at`, `body`, optional
  `attachments`. Output: `raw/email/<thread-id>/NN.eml` (NN = 01, 02 ... in message order). Replies quote the
  earlier message; senders get signatures and a legal disclaimer.
- **Chat thread**: `kind: chat`, `channel`, `messages` with `from`, `at`, `body`, optional `reply_to`
  (index of the parent message), `reactions`, `edited`. Output is a Slack export:
  `raw/chat/<channel>/<YYYY-MM-DD>.json`, `raw/chat/users.json`, `raw/chat/channels.json`.
- **Transcript**: `speakers` and `turns` (`speaker`, `t` in seconds, `text`). Output:
  `raw/transcripts/<id>.vtt` and `<id>.txt`.
- **Sheet**: `file` ends in `.xlsx` or `.csv`; each sheet has `columns` and either `rows` or `gen: <function>`.
  Columns can have `group` (merged header above), `type` (`date`, `money`) and `unit`. `messy` turns on
  real-world problems (see section 4).
- **Form**: a `template` with `fields` (types: text, `checkbox`, `multiline`, `table`, `signature`) and
  `instances`. An instance is either a plain mapping of values, or `{id, values: {...}, quirks}`. Values can
  be keyed by field name or label. `_quirks` / `quirks` on an instance adds to the form-level `quirks`.
  Output: `raw/forms/<form-id>/<form-id>-NNN.png` plus `ocr-replay/forms/<form-id>/<form-id>-NNN.txt`.

### Who may read a conversation (`acl` and `default_acl`)

Docs carry `acl` in front matter. Threads, transcripts and records can carry one too. The ingest pipeline
uses deny by default, so an item with no ACL is quarantined.

- **Own `acl`:** put `acl: [group, ...]` (or `acl: group`) at the top of a thread or transcript YAML, or as an
  `acl` key on a thread dict that `gen.py threads()` returns. Groups must be in `acl_groups`.
- **`default_acl` in estate.yaml:** groups for items that **gen.py generates** and that have no `acl` of their
  own. Keys: `email`, `chat`, `records`, and `transcript` (accepted, but gen.py cannot make transcripts yet, so authored transcripts need their own `acl`). Use the broadest group that should really read routine
  traffic.

  ```yaml
  default_acl: {email: it-staff, chat: all-staff, records: it-staff}
  ```

- Authored sources **never** get the default. An authored thread with no `acl` is left unlabelled on purpose,
  and the ingest has to derive an ACL or quarantine it. To leave a generated item unlabelled, give it
  `acl: []` (or `acl: none`).
- Records (`gen.py records()`) get the ACL for the whole file. If a record dict has its own `acl` key, it is
  written into that JSON line as-is.

Where the ACL is written in the build (only when there is one, so sizes barely change):

| Output | Where the ACL is |
|---|---|
| every file | `"acl": [...]` on its entry in `MANIFEST.json` |
| `raw/email/**.eml` | an `X-Atlas-ACL: a, b` header (also on e-mails that carry a doc, from the doc's acl) |
| `raw/chat/channels.json` | an `"acl"` key on the channel: only the groups that **every** thread in that channel allows. If any thread in the channel has no ACL, the channel has none. |
| `raw/transcripts/<id>.vtt` | a `NOTE acl: a, b` line under `WEBVTT` (VTT readers skip NOTE lines) |

`check` reports a `default_acl` key or group that the estate does not have as an error. A thread or transcript
`acl` that names an unknown group is a warning, because a planted `wrong-acl` defect may do that on purpose.

### Golden files

Use build paths in `input_ref` (for example `raw/forms/FM-701/FM-701-001.png`); `check` verifies that the
path will exist. Defect `where` lists can use doc/thread ids, file stems, or paths relative to `sources/`.

## 3. gen.py

All functions are optional. Each is a pure function of `(rng, ctx)`: use only the `rng` you are given.
Never call `time.time()`, `datetime.now()`, `uuid4()` or the global `random` module.

| Function | Returns | Becomes |
|---|---|---|
| `tables(rng, ctx)` | `{table: [row dict]}` | `raw/db/<estate>.sqlite`, `raw/db/csv/<t>.csv`, `raw/db/<estate>-pg_dump.sql` |
| `threads(rng, ctx)` | `[thread dict]` (same shape as thread YAML) | e-mail or chat; ids default to `gen-thread-NNNN` |
| `logs(rng, ctx)` | `[event dict]` | `raw/logs/<service or source or app>.jsonl` |
| `records(rng, ctx)` | `{name: [record dict]}` | `raw/records/<name>.jsonl` |
| `<name>(rng, ctx)` | `[row list or dict]` | rows for a sheet with `gen: <name>` |

`ctx` fields: `estate` (estate.yaml dict), `as_of` (date), `seed`, `name`, `small` (bool), `personas`,
`docs` (front matter of every doc), `root` (estate path), `helpers` (below), and
`n(full, small=None)`, which gives the size for this build (small default: `full // 50`, at least 3).

### Helpers (`ctx.helpers`)

`rng` is always the first argument when there is one. Every value is fictional and passes `tools/scan_data.py`.

```
first_name(rng)  last_name(rng)  full_name(rng)  slug(text, sep=".")  company_name(rng, suffix=True)
address(rng, one_line=True)
person(rng, domain="example.com")            -> {name, first, last, email, phone}
email(name_or_rng, domain="example.com", style="first.last" | "flast" | "first_last" | "first")
phone(rng, style=None)                       US number in the fictional 555-0100..0199 range
ssn_like(rng)                                9xx-xx-xxxx, never issued
card_number(rng, valid_luhn=False, sep=" ")  4000 00xx test range
account_number(rng, prefix="ACC", digits=8)
make_id(prefix, n, width=5, sep="-")         make_id("INC", 2041, 4) -> "INC-2041"
id_variants(rng, canonical)                  "INC-2041" -> "INC2041", "inc-2041", "INC 2041" ...
date_between(rng, start, end)                -> date
datetime_between(rng, start, end, business_hours=False, tz=UTC)   -> aware datetime
ambiguous_timestamp(rng, when, style=None)   no offset, bare zone name, or unclear day/month order
date_text(rng, d, style=None)                mixed real-world date formats
weighted(rng, {"a": 70, "b": 30})  chance(rng, p)  money(rng, low, high, step=0.01)
typo(rng, text, rate=0.03)  abbreviate(rng, text, rate=0.5)  noisy(rng, text, level=0.3)
pick_persona(rng, ctx, group=None)           -> persona dict
```

## 4. How the mess is made

The engine adds realistic problems in three ways.

**Sheet `messy` flags:** `merged-headers`, `mixed-units`, `totals-row`, `hidden-sheet`, `hidden-columns`,
`notes-in-cells`, `duplicates` / `exact-duplicate` / `near-duplicate`, `date-formats` / `mixed-date-formats`,
`trailing-spaces`, `free-text-in-numeric-column`, `blank-rows`, and for CSV files `bom`, `cp1252`,
`encoding-mojibake` / `mojibake`, `semicolon`, `decimal-comma`.

**Form and scan `quirks`:** `handwriting`, `stamp: "TEXT"`, `crease`, `low-contrast`, `rotation: <deg>`,
`skew: <deg>`, `noise` (more speckle), `fax` (fax header line and 1-bit black and white). Form PNGs are saved
with a small grey/red/blue palette, so they look scanned but stay about 100-150 KB each.

**Defect kinds change rendering.** When a doc or thread lists a defect, its `kind` (from `defects.yaml`)
can change the output:

| Defect kind | Effect |
|---|---|
| `multi-column-pdf` | PDF body set in two columns |
| `header-footer-repeat` | running header and footer on every PDF page (also for policies, contracts, SOPs) |
| `broken-table-in-pdf` | tables split across pages without the header row repeated |
| `boilerplate-heavy` | wiki chrome, long signatures and disclaimers |
| `missing-metadata` | owner, version and dates left out of the rendered file |
| `ocr-noise` | heavier scan noise and more OCR errors in the replay text |
| `rotated-scan` | scan pages rotated (some sideways) |
| `timezone-ambiguity` | e-mail dates without a clear offset |
| `long-thread-low-signal` | every message gets the full signature, disclaimer and external-sender banner on top of the quoted history |

All scans also get skew, speckle and realistic OCR errors (`rn`/`m`, `l`/`1`, `O`/`0`, split words). The
`ocr-replay/` text is what an OCR service would return, so learners do not need an OCR engine.

## 5. Stats and token estimates

`stats` prints files and bytes per kind, the **built size** (files, bytes and MB; quote this in
DATA-CARD.md), and three token estimates. `--json` gives the same numbers (`bytes`, `megabytes`,
`naive_tokens`, `text_tokens`, `curated_tokens_estimate`, `curated_breakdown_tokens`, `reduction_vs_naive`).

**Method:** characters / 4, rounded up per file. This is a rule of thumb for English, not a real tokenizer.
Say "about" when you quote these numbers.

| # | Label | What it counts |
|---|---|---|
| 1 | naive dump | Every text file read as-is (HTML markup, e-mail headers, base64 attachments included). Binary files (PDF, DOCX, XLSX, PNG, SQLite) count as their extracted text. The "dump everything into the prompt" baseline. |
| 2 | parsed text | The text a parser gets out of every file, before any cleaning. |
| 3 | curated prose | Bodies of **current** docs (de-duplicated) + authored thread message bodies + transcript turns. Measured **before cleaning and redaction**. Tables, DB rows, logs, records, form fields and generated threads are not counted, because they go to SQL or to extraction. |

So "curated" is a target for what a good pipeline keeps, not the output of a real cleaning run: it does not
remove boilerplate that authors wrote into bodies, and it does not shorten text for redaction. The
**reduction** line is 1 − (3 ÷ 1).

For the core estate this is about 38 thousand curated tokens against 2.2 million naive, a 98% reduction.
That gap is what the course teaches you to close.

## 6. Determinism rules

The engine fixes every source of change: seeded random numbers per item, fixed dates inside ZIP files
(XLSX, DOCX), fixed PDF creation dates, no PNG metadata, sorted file order, and UTF-8 with `\n`.
`MANIFEST.json` records `bytes` and `sha256` for every file, so you can compare two builds:

```powershell
.venv\Scripts\python tools\estate.py build core --out _a
.venv\Scripts\python tools\estate.py build core --out _b
# MANIFEST.json in _a and _b must have the same sha256
```

## 7. Adding an estate

1. Copy `tests/fixtures/estate-sample/` to `examples/<name>/estate/` and remove `fixture: true`.
2. Write the story, personas and sources. Run `check` often; fix every error.
3. Run `build`, then open a few raw files to see that they look real.
4. Run `.venv\Scripts\python tools\scan_data.py` and the tests (`pytest -m tools`).
