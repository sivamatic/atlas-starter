# Data card: sample estate (test fixture)

A tiny estate that shows every source type the engine understands. It is the worked example in `ESTATE.md`
and the fixture for `tests/test_estate.py`. It is not a course estate.

| Source | Files | Renders to | Planted defects |
|---|---|---|---|
| Docs | 5 | md, wiki-html, pdf, pdf-scan, docx, eml-attachment | D-001 to D-006 |
| E-mail thread | 1 + 6 generated | raw/email/*/NN.eml | D-007, D-013 |
| Chat | 1 channel | raw/chat/it-help/*.json (Slack export) | D-008 |
| Transcript | 1 | raw/transcripts/*.vtt and *.txt | D-014 |
| Sheets | 1 xlsx, 1 csv | raw/sheets/ | D-009, D-010 |
| Forms | 2 paper forms | raw/forms/FM-701/*.png + OCR replay | D-011 |
| Database | 2 tables, 1 view | raw/db/ (SQLite, CSV, pg_dump) | - |
| Logs, records | vpn-gateway log, vpn_cases | raw/logs/, raw/records/ | D-012, D-014 |

Build: `python tools/estate.py build tests/fixtures/estate-sample --small`, then
`python tools/estate.py stats tests/fixtures/estate-sample` for file counts, bytes and token estimates.
