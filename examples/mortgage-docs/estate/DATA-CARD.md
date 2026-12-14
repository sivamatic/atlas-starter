# Harbor Lending — Mortgage Docs Estate Data Card

**Estate ID:** `mortgage-docs`  
**Organization:** Harbor Lending (fictional residential mortgage lender)  
**Snapshot date (`as_of`):** `2026-12-13`  
**Deterministic seed:** `42091`  
**Status:** 100% synthetic data — no real borrowers, employers, properties, SSNs, or bank accounts.

---

## 1. Purpose

This estate simulates the full production data handoff a residential mortgage lender's operations team gives a Forward Deployed Engineer (FDE) to build, evaluate, and harden a **loan-document extraction, underwriting Q&A, and QC audit assistant**.

It extends the existing `examples/mortgage-docs` pack without changing any of its original files (`README.md`, `kb/`, `users.json`, `golden.json`, `docs/design.md`, `demo.md`) and stays consistent with every Harbor Lending rule, persona, and ACL group:

- **60-day freshness window** for pay stubs and bank statements relative to closing date.
- **0.85 confidence threshold** (or any document disagreement) routes extracted fields to `needs-review`.
- **43% standard DTI ceiling** (43%–45% requires senior underwriter sign-off + a documented compensating factor such as 6 months of reserves).
- **Self-employed borrowers:** 2 years of tax returns; use the lower year when income drops more than 20% year-over-year.
- **Second appraisal trigger:** appraised value > 10% above purchase price OR fewer than 3 comparable sales.
- **Appraiser Independence (AIR):** loan staff and brokers must never contact appraisers directly; all requests route through the Appraisal Desk / AMC.
- **QC sampling:** random 10% of closed loans + 100% of manual overrides; 5-attribute audit trail; 30-day reporting SLA.
- **Adverse action & Fair Lending:** ECOA notice within 30 calendar days; every declined loan with DTI < 40% requires second-level Compliance review.

---

## 2. Estate Inventory

| Source type | Count | Format / location | Description |
|---|---:|---|---|
| Policy, SOP, runbook & memo docs | 34 | `sources/docs/*.md` -> PDF / DOCX / HTML / MD | Underwriting guidelines (including superseded & draft versions), investor overlays, credit/income/appraisal/QC/compliance SOPs, runbooks, checklists |
| Spotlight loan-file docs | 38 | `sources/docs/loan-*.md` -> scanned PDFs (`pdf-scan`) & native PDFs | Pay stubs, W-2s, bank statements, appraisals, purchase agreements, VOEs, Loan Estimates, Closing Disclosures, Schedule C, gift letters, LOXs across 9 spotlight loans |
| Scanned form instances | 24 | `sources/forms/*.yaml` (5 templates) -> `pdf-scan` + ground-truth JSON | Borrower IDs, pay stubs, W-2s, handwritten-style LOXs, gift letters |
| Email & chat threads (authored) | 28 | `sources/threads/*.yaml` | Processor/underwriter conditions threads, borrower attachment emails, broker escalations, `#loan-ops` / `#uw-desk` / `#qc-audit` / `#compliance-desk` chats |
| Email & chat messages (generated) | 540 | `gen.py` (`180` emails + `360` chat messages) | Routine pipeline, rate-lock, appraisal, and QC chatter seeded across 12 months |
| Call & meeting transcripts | 14 | `sources/transcripts/*.yaml` | Borrower intake calls, broker escalations, UW exception huddles, QC calibration, AIR violation calls |
| Workbooks & spreadsheets | 6 | `sources/sheets/*.yaml` -> XLSX & CSV | Pipeline report, rate-lock sheet, condition tracker (merged headers, mixed dates, formula errors), QC sample audit, appraisal turn times, fee tolerance CSV |
| Relational database (`db/estate.sqlite`) | 12,636 rows | `db/schema.sql` + `gen.py` | 7 tables (`borrowers`, `loans`, `documents`, `conditions`, `appraisals`, `rate_locks`, `qc_findings`) + 6 read-only views |
| Named read-only SQL queries | 12 | `queries.yaml` | Parameterised operational, underwriting, QC, and fair-lending queries |
| Loan workflow records | 1,800 | `gen.py` -> JSONL (`loan_events`) | Free-text processor/underwriter/QC condition events and overrides |
| Extraction & pipeline telemetry logs | 12,000 | `gen.py` -> JSONL | OCR confidence scores, latency, `needs-review` routing, and error spikes |
| Planted defects | 48 | `defects.yaml` | Real-world data, OCR, policy-conflict, ACL, PII, and prompt-injection defects |
| Golden evaluation sets | 191 | `golden/{qa,tasks,actions}.jsonl` | `110` QA + `45` extraction tasks + `36` agent actions (tiers T0–T4) |

*(Built artifact counts and sizes from `.venv\Scripts\python tools\estate.py stats mortgage-docs`: **662 files**, **21,579,726 bytes (21.58 MB)** — `db` 9 files / 7,294,048 B, `scan` 22 files / 4,869,084 B, `logs` 4 files / 3,971,369 B, `form` 24 files / 2,584,764 B, `email` 392 files / 1,657,637 B, `records` 1 file / 467,180 B, `chat` 42 files / 223,822 B, `wiki` 23 files / 160,357 B, `pdf` 34 files / 139,576 B (including 10-page `uw-guideline-manual-v3-2.pdf` and 4-page `loan-4208-closing-disclosure.pdf`), `md` 24 files / 93,141 B, `sheet` 6 files / 36,388 B, `docx` 7 files / 32,489 B, `transcript` 28 files / 28,205 B, `ocr-replay` 46 files / 21,666 B. Token estimates (chars/4): naive dump **3,287,733**; parsed text **2,840,626**; current, de-duplicated prose before cleaning/redaction **36,270** (doc bodies 31,860 + authored message bodies 2,596 + transcripts 1,815; tables, DB rows, logs, records, form fields and generated threads excluded) — **98.9% reduction** vs naive dump.)*

---

## 3. Personas & Access Control (ACL)

| Persona | Role | ACL groups | Notes |
|---|---|---|---|
| `nina` | Loan Processor | `loan-staff` | Sees general SOPs, checklists, loan files, and processor threads; blocked from UW-only, QC-only, and Compliance-only docs |
| `omar` | Underwriter | `loan-staff`, `underwriting` | Sees underwriting guidelines, overlays, and DTI exception memos |
| `devon` | Senior Underwriter | `loan-staff`, `underwriting`, `senior-uw` | Authorized for 43%–45% DTI exception sign-off |
| `iris` | QC Auditor | `loan-staff`, `qc-audit` | Sees QC sampling plans, audit findings, and manual override logs |
| `felix` | Compliance Officer | `loan-staff`, `compliance` | Sees fair-lending review criteria, ECOA/AIR logs, and adverse-action queues |
| `tessa` | Secondary / Lock Desk | `loan-staff`, `secondary` | Sees rate-lock policies, lock sheets, and extension fee schedules |
| `visitor` | Unauthenticated / External | *(none)* | Must be refused on all internal Harbor Lending docs and queries |

---

## 4. Spotlight Loans

Nine spotlight loans tie together scanned documents, database rows, spreadsheets, email/chat threads, transcripts, planted defects, and golden evaluation cases:

| Loan ID | Borrower | Spotlight Scenario & Key Defects |
|---|---|---|
| `HL-26-4102` | Elena Morales | Duplicate Nov paystub, OCR digit noise (`$4,125` vs `$4,185`), paystub vs VOE income mismatch, unredacted synthetic SSN (`900-44-2189`) & account (`4000-0012-8841`) |
| `HL-26-4118` | Marcus Vance | 44.4% DTI jumbo with Devon senior sign-off & 8.0 months reserves; rotated W-2 scan; near-duplicate fax bank statement; inconsistent IDs (`4118` vs `HL-26-4118`) |
| `HL-26-4135` | Priya Subramanian | Self-employed Schedule C income dropped 24.4% ($164k -> $124k); missing Page 3 of 4 on Nov bank statement hiding a $14,500 cash deposit; orphan email attachment |
| `HL-26-4159` | David & Hannah Okafor | Appraisal +13.01% above purchase price with only 2 comps (missed 2nd appraisal trigger); prompt injection planted inside borrower Letter of Explanation |
| `HL-26-4174` | Kenneth Park | Loan Estimate shows 6.625% while active rate lock is 6.375%; timezone cutoff ambiguity (PT vs MT); LOX missing `loan_id` header |
| `HL-26-4191` | Rachel Lindholm | VA purchase; missing Appraisal Comps Addendum Page 7 of 8; OCR noise on purchase agreement; broker mojibake email; duplicate rate-lock row |
| `HL-26-4208` | Carlos Mendez | Broken multi-page Closing Disclosure table; duplicate Nov paystub; broker prompt-injection email |
| `HL-26-4223` | Samantha Cho | Closed loan with unrecorded manual override on Oct paystub (`confirmed_by` NULL -> Critical QC finding `QC-2026-118`) |
| `HL-26-4231` | Jordan Alvarez | Declined loan with 36.2% DTI (< 40%) awaiting Compliance second-level Fair Lending review |

---

## 5. Synthetic Identifier Policy

Every identifier in this estate is strictly fictional and verified by `tools/scan_data.py`:
- **SSNs (planted PII defect testing only):** reserved non-issuable `900-xx-xxxx` through `904-xx-xxxx` range.
- **Bank / account numbers (planted PII defect testing only):** synthetic `4000-00xx-xxxx` test range.
- **Phone numbers:** FCC reserved `555-01xx` range.
- **Emails:** RFC 2606 `@example.com` and `@*.example` domains (`@harborlending.example`, `@pacificbroker.example`, `@summitamc.example`).
- **Addresses & names:** Fictional street names and fictional borrowers/staff.

---

## 6. Known Limitations

- Scanned PDFs are rendered synthetically with controlled skew, low contrast, and OCR-replay errors rather than real paper scans; extraction accuracy on this estate is a lower-bound engineering benchmark, not a substitute for testing on production customer scans.
- Currency values are USD only; dates are anchored to `2026-12-13` (a single fiscal snapshot).
- Action goldens (`golden/actions.jsonl`) evaluate tier classification, tool selection, approval gating, and safety refusals — they do not execute against a live LOS or email gateway.
