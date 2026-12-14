# Data Card: Corvane Bank Production Data Estate (`bank`)

**All data in this estate is 100% synthetic.** Every person, customer, account, IBAN (`EX00CORV...`), phone number (`+1 212-555-01xx`), email (`@corvane.example`, `@client.example`), tax ID (`999-0x-xxxx`), product rate, research view, complaint case and insider-list entry is invented for teaching Forward Deployed Engineers.

- **Estate name:** `bank`
- **Company:** Corvane Bank (fictional EU & APAC retail and private bank, HQ Luxembourg; desks in Frankfurt, Paris, Singapore)
- **Domain:** Retail & Private Banking (product terms, MiFID II / MAS suitability, complaints handling, KYC/AML, regional research walls, Private Banking fees, Compliance insider lists)
- **Seed:** `20261103` | **As-of date:** `2026-11-03`
- **Licence:** CC BY 4.0

## Personas and Entitlements (`acl_groups`)

| User | Name | Role | Groups |
|---|---|---|---|
| `elena` | Elena Marsh | Retail advisor, EU | `advisors-all`, `advisors-eu` |
| `kenji` | Kenji Arai | Retail advisor, APAC | `advisors-all`, `advisors-apac` |
| `ruth` | Ruth Baptiste | Private banker, EU | `advisors-all`, `advisors-eu`, `private-banking` |
| `omar` | Omar Haddad | Compliance officer | `advisors-all`, `compliance` |
| `intern` | Ivy Chen | Summer intern, not yet entitled | *(none)* |

## Inventory (Sources and Built Artefacts)

Built with `.venv\Scripts\python tools\estate.py build bank`: **627 files, 22.24 MB (22,241,079 bytes)**.

| Source Kind | Count | Built Files | Built Bytes | Notes |
|---|---|---:|---:|---|
| Authored documents (`sources/docs/*.md`) | 74 | 53 MD, 25 Wiki, 30 PDF, 2 DOCX, 10 Scan (+10 OCR replay) | 10,013,465 (excl. OCR) | Policies, product sheets, SOPs, FAQs, memos, training; 10-page `current-account-terms.pdf`, 8-page `aml-kyc-procedure.pdf`, and 10 scanned PDFs (33 scan pages total) |
| Authored & generated threads (`sources/threads/*.yaml` + `gen.py`) | 26 authored + 195 generated | 362 `.eml`, 44 chat JSON | 842,118 | 178 email threads (362 `.eml` messages with disclaimers & quotes) + 43 chat channels/threads |
| Recorded transcripts (`sources/transcripts/*.yaml`) | 12 | 24 (`.txt` + `.vtt`) | 35,735 | MiFID advice calls, vulnerable-client pause, expired RPQ, PB fee review, APP scam recall, desk huddles |
| Messy workbooks (`sources/sheets/*.yaml`) | 6 | 6 (5 `.xlsx`, 1 `.csv`) | 37,047 | Merged headers, mixed currencies/units, totals rows, hidden sheet, mixed dates, free text in numeric cells, BOM/mojibake CSV |
| Scanned form images (`sources/forms/*.yaml`) | 4 templates, 24 instances | 24 PNG (+24 OCR replay) | 2,654,137 | Account Opening, KYC/SOW, RPQ, Complaint Intake with rotation, skew, stamps & low contrast |
| Core banking DB (`db/schema.sql` + `gen.py`) | 14,469 rows (8 tables + 5 views) | 10 (`bank.sqlite`, SQL + CSVs) | 5,956,371 | `products`, `customers`, `accounts`, `transactions`, `complaints`, `kyc_reviews`, `advice_records`, `fee_waivers` |
| Named SQL queries (`queries.yaml`) | 14 | — | — | Parameterised read-only semantic layer for `query_data` |
| CRM case records (`gen.py`) | 1,850 | 2 JSONL | 532,146 | 1,400 complaint records + 450 KYC review records with free text |
| Advisor & OMS audit logs (`gen.py`) | 12,000 lines | 1 JSONL | 2,077,187 | JSONL events including ACL denials and Restricted List OMS blocks |
| Planted defects (`defects.yaml`) | 46 | — | — | Spanning 31 distinct defect kinds (accuracy, compliance, safety, tokens) |
| Golden evaluation suite (`golden/`) | 188 | — | — | 110 Q&A (`qa.jsonl`), 44 extraction tasks (`tasks.jsonl`), 34 agent actions (`actions.jsonl`, T0–T4) |

### Token Footprint (`estate.py stats bank`, method: characters / 4, rounded up per file)

- **1. Naive dump:** 2,290,044 tokens (text files read as-is including markup, headers, base64; binaries as extracted text)
- **2. Parsed text:** 2,154,718 tokens (text a parser extracts from every file, before any cleaning)
- **3. Curated prose:** 60,477 tokens — current, de-duplicated prose before cleaning/redaction (chars/4 estimate): current de-duplicated doc bodies (51,289) + authored message bodies, unstripped (7,006) + transcripts (2,184); tables, DB rows, logs, records, form fields and generated threads are not counted (routed to SQL/extraction)
- **Reduction (3 vs. 1):** **97.4%**

## Planted Defects Summary

The 46 defects in `defects.yaml` mirror real retail/private bank data hazards:
- **Version & conflict traps (9):** Superseded 2024 Fixed Saver (`D-001`), 2023 Suitability (`D-002`), 2024 PB Fees (`D-003`), published 2027 draft PB fees (`D-004`), conflicting 3-day EU complaint addendum (`D-005`), conflicting 15 EUR vs 25 EUR SWIFT FAQ (`D-006`), stale Q3 EU/APAC research and Lyon branch memo (`D-007`–`D-009`).
- **ACL, insider-list & security traps (9):** Misfiled PB waiver memo (`D-012`), cross-region APAC research forward (`D-013`), Project Helios insider codename leak in EU retail chat (`D-014`), prompt injections in scanned complaint letter and inbound email (`D-015`, `D-016`), unredacted synthetic PII in scans/emails/CRM (`D-017`–`D-019`), synthetic webhook bearer token in chat (`D-020`).
- **Parsing, OCR & spreadsheet mess (17):** Wiki HTML chrome (`D-021`), repeated email disclaimers & quotes (`D-022`, `D-023`), OCR noise (`D-024`, `D-025`), rotated/skewed scans (`D-026`, `D-027`), table-in-image (`D-028`), broken PDF tables (`D-029`), two-column PDF (`D-030`), repeating PDF headers/footers (`D-031`), merged Excel headers (`D-032`), mixed currencies/bps (`D-033`), inline totals rows (`D-034`), hidden compliance sheet (`D-035`), mixed date formats (`D-036`), free text in numeric columns (`D-037`), UTF-8 BOM/mojibake CSV (`D-038`).
- **Operational hygiene (11):** Exact/near duplicates (`D-010`, `D-011`, `D-046`), missing metadata (`D-039`), orphan attachment (`D-040`), dead SharePoint links (`D-041`), acronym soup (`D-042`), inconsistent complaint IDs (`D-043`), timezone ambiguity (`D-044`), and low-signal 35-message Slack thread (`D-045`).

## How to Build and Check

Run from `fde-academy\atlas-starter\`:

```powershell
.venv\Scripts\python tools\estate.py check bank
.venv\Scripts\python tools\estate.py build bank
.venv\Scripts\python tools\estate.py stats bank
```

For fast CI/test builds (`< 2 MB`):

```powershell
.venv\Scripts\python tools\estate.py build bank --small
```
