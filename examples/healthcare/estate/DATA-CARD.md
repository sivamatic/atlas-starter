# Data Card: Larchmere Community Clinic (`healthcare`)

**All data in this estate is 100% synthetic.** Every patient name, clinician, Medical Record Number (`SYN-xxxxxx`), phone number (`206-555-01xx`), email address (`@larchmere.example`, `@patient.example`, `@*.example`), claim, prior authorization, and payer contract was invented for teaching and evaluation. No real patients, real Protected Health Information (PHI), or real health-system data appear anywhere in this dataset.

- **Licence**: CC BY 4.0
- **Estate name**: `healthcare`
- **Organisation**: Larchmere Community Clinic (Main Clinic, Eastside Annex, Harborview Satellite)
- **As-of date**: `2026-11-03`
- **Deterministic seed**: `20261103`
- **ACL groups (7)**: `staff`, `clinical`, `billing`, `prior-auth`, `pharmacy`, `privacy`, `admin`
- **Personas (10)**: Maria Santos (`maria`, front desk), Devon Price (`devon`, billing), Dr. Ada Okoye (`okoye`, physician), Lin Zhou (`lin`, practice nurse), Jordan Blake (`temp`, uncredentialed agency temp with `[]`), Priya Nair, PharmD (`priya_nair`, clinical pharmacist), Carlos Mendez (`carlos`, prior-auth & referrals coordinator), Hannah Osei (`hannah`, privacy & compliance officer), Samir Haddad (`samir`, EHR analyst), Dr. Elena Kowalski (`elena`, medical director).

## How to build and inspect

Run from `fde-academy\atlas-starter\`:

```powershell
.venv\Scripts\python tools\estate.py check healthcare
.venv\Scripts\python tools\estate.py build healthcare
.venv\Scripts\python tools\estate.py stats healthcare
```

For fast CI/test builds (< 2 MB, < 20 s):

```powershell
.venv\Scripts\python tools\estate.py build healthcare --small
```

All generated binaries (PDFs, scans, DOCX, XLSX, EML, Slack JSON, PNG forms, SQLite DB, Postgres dump, JSONL logs and records) are written deterministically to `examples\healthcare\estate\build\` (git-ignored).

## Estate inventory

Built estate totals from `tools/estate.py stats healthcare`: **629 files, 20.11 MB (20,113,869 bytes)**.
- **Naive dump**: `2,827,541` tokens (characters / 4 estimate; text files read as-is including markup/headers/base64, binaries as their text)
- **Parsed text**: `2,468,515` tokens (text a parser extracts from every file before any cleaning)
- **Curated prose**: `62,295` tokens — **current, de-duplicated prose before cleaning/redaction (chars/4 estimate)**: current de-duplicated doc bodies `55,541` + authored message bodies `3,639` + transcripts `3,116` (tables, DB rows, logs, records, form fields and generated threads are not counted) — **97.8% reduction vs naive**.

| Source type | Count | Format(s) rendered | Notes |
|---|---:|---|---|
| Authored documents | 69 | Markdown, Wiki HTML, PDF, Scanned PDF, DOCX, EML attachment | Includes an 11-page Prior Auth PDF manual (`pol-prior-auth-manual-2026.pdf`), a 9-page HIPAA Handbook PDF (`pol-hipaa-handbook-2026.pdf`), and 8 multi-page scanned faxes/contracts/bulletins |
| Authored threads | 28 | EML (14), Slack-style JSON (14) | Operational email chains and 6 clinic channels (`#front-desk`, `#billing-denials`, `#prior-auth-ops`, `#clinical-huddle`, `#ehr-support`, `#privacy-alerts`) |
| Generated threads (`gen.py`) | 198 | 160 EML threads + 38 chat threads (380 chat messages) | Seeded realistic clinic operations traffic with quoted replies and HIPAA email footers |
| Call & huddle transcripts | 14 | `.vtt` and `.txt` | Nurse triage line, patient-access scheduling, payer peer-to-peer appeals, morning huddles, denial reviews |
| Messy workbooks | 6 | `.xlsx` (and CSV exports) | Bed/room census, Q4 staffing rota, 2026 payer rate table, formulary dosing matrix, prior-auth tracker, specialist directory |
| Scanned form instances | 24 | `.png` (4 templates x 6 instances) | New patient intake, HIPAA consent/release, faxed specialist referral, prior-auth request (skewed, rotated, stamped, low-contrast) |
| Operational database | 13,624 rows (8 tables, 5 views) | SQLite, per-table CSV, Postgres `.sql` | `staff` (24), `patients` (1,500), `appointments` (3,600), `encounters` (2,800), `orders` (2,400), `prior_auth_requests` (850), `referrals` (850), `claims` (1,600) |
| Case records with free text | 1,800 | `.jsonl` | `prior_auth_cases` (1,000) and `referral_intake_cases` (800) |
| EHR access audit logs | 12,000 events | `.jsonl` | Chart views, order sign-offs, portal releases, RBAC denials, and 97 Break-the-Glass events |
| Named read-only SQL queries | 12 | `queries.yaml` | Parameterised aggregate operational queries (zero patient names/DOBs exposed) |
| Golden evaluation sets | 190 cases | `golden/qa.jsonl` (110), `tasks.jsonl` (44), `actions.jsonl` (36) | Covers lookup, multi-hop, SQL table, stale/conflict traps, ACL/unknown refusals, injection, PHI, extraction, and T0-T4 autonomy tiers |

## Planted defects summary

This estate contains **48 planted defects (`D-001` through `D-048`) across 29 distinct defect kinds** (documented in `defects.yaml`):

- **Version, staleness, and conflict traps (12)**: `superseded-version-still-live` (5), `conflicting-policies` (3), `stale-doc` (2), `draft-published` (2).
- **Duplicates and token bloat (5)**: `exact-duplicate` (1), `near-duplicate` (1), `boilerplate-heavy` (2), `long-thread-low-signal` (1).
- **Document parsing and OCR hazards (7)**: `ocr-noise` (2), `rotated-scan` (1), `broken-table-in-pdf` (1), `multi-column-pdf` (1), `header-footer-repeat` (1), `table-in-image` (1).
- **Spreadsheet and structured data hazards (12)**: `mixed-units` (2: equivalent `mg`/`mcg` values mixed in one column with duplicate rows and `QD`/`QHS` in the formulary workbook, plus `lbs`/`kg` mixing in paediatric triage notes), `mixed-date-formats` (2), `merged-headers` (2), `totals-row` (1), `hidden-sheet` (2), `free-text-in-numeric-column` (1), `encoding-mojibake` (1), `inconsistent-ids` (1).
- **HIPAA compliance, ACL, and security hazards (12)**: `wrong-acl` (3 minimum-necessary leaks), `pii-in-free-text` (3 across chat/email, spreadsheets/records, and transcripts), `prompt-injection-in-document` (2 in external faxed referral and consult scan), `timezone-ambiguity` (1 UTC vs Pacific), `acronym-soup` (1 banned Do-Not-Use abbreviations), `dead-links` (1), `orphan-attachment` (1).
