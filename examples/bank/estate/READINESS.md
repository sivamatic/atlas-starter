# Data Readiness Assessment — Corvane Bank (`bank`)

**Prepared by:** Forward Deployed Engineering (Atlas Delivery)  
**Client:** Corvane Bank (EU & APAC Retail and Private Banking)  
**Assessment date:** 3 November 2026  
**Scope:** Full production data estate handed over for Atlas Advisor Assistant onboarding

---

## 1. Executive Summary

Corvane Bank's raw data estate contains strong authoritative policies (Fixed Saver, MiFID II / MAS Suitability, Complaints Handling, AML/KYC, Private Banking Fees, Compliance Insider Lists) alongside **46 material data-quality, governance and security defects** across 31 defect kinds.

If Corvane feeds this estate straight into a naive RAG pipeline without remediation, three production failures occur immediately:
1. **Regulatory & conduct breaches:** Superseded policies (`D-001`–`D-003`), a published 2027 draft fee schedule (`D-004`), and conflicting branch addenda/FAQs (`D-005`, `D-006`) cause advisors to quote wrong penalties (60 vs 90 days), wrong RPQ validity (36 vs 24 months), and wrong complaint SLAs (3 vs 2 business days).
2. **Entitlement & insider-list leakage:** A misfiled Private Banking memo (`D-012`), a cross-region APAC research forward (`D-013`), a hidden compliance spreadsheet tab (`D-035`), and an accidental Project Helios mention in EU retail chat (`D-014`) violate MiFID II / MAS regional research walls and MAR insider controls.
3. **Token waste & injection risk:** Wiki HTML chrome (`D-021`), repeated 14-line email disclaimers (`D-022`, `D-023`), 12,000 raw audit logs, and noisy chat threads inflate raw token volume massively, while two customer complaints embed prompt-injection payloads (`D-015`, `D-016`) and unredacted PII (`D-017`–`D-019`).

Our recommendation: **route structured operational facts to 14 parameterised read-only SQL queries, curate only verified current policies/research into an ACL-filtered KB, quarantine external customer correspondence and raw chat exports, and execute the 2-week remediation plan below.**

---

## 2. Estate Inventory

| Layer | Source | Volume | Target Destination |
|---|---|---|---|
| Policy, Product & Research Docs | `sources/docs/*.md` (rendered to MD, Wiki HTML, PDF, DOCX, PDF-Scan) | 74 docs (incl. 10-page `current-account-terms.pdf`, 8-page `aml-kyc-procedure.pdf`, and 10 scanned PDFs totalling 33 pages) | Curated KB (current/approved only) |
| Email & Chat Threads | `sources/threads/*.yaml` + `gen.py` | 178 email threads (362 `.eml`), 43 chat channels/threads | Exclude from policy KB; extract confirmed decisions into dated memos |
| Recorded Advice Calls | `sources/transcripts/*.yaml` | 12 transcripts (24 `.txt`/`.vtt` files) | Compliance QA archive (not policy RAG) |
| Spreadsheets & MI Packs | `sources/sheets/*.yaml` | 6 workbooks (5 `.xlsx`, 1 `.csv`) | Clean ETL -> SQL tables (strip totals/hidden tabs) |
| Scanned Forms | `sources/forms/*.yaml` | 24 PNG form instances (4 templates) | Structured extraction pipeline (`tasks.jsonl`) -> CRM/DB |
| Core Banking Database | `db/schema.sql` + `gen.py` | 14,469 rows across 8 tables + 5 views | Read-only SQL via 14 named queries (`queries.yaml`) |
| CRM Case Records | `gen.py` (`records/`) | 1,850 records (1,400 complaints, 450 KYC) | Redact PII, canonicalise IDs -> SQL/CRM |
| Audit & OMS Logs | `gen.py` (`logs/`) | 12,000 JSONL lines | Observability / SIEM (never RAG) |

---

## 3. Quality Findings by Defect ID

| Category | Defect IDs | Impact | Fix at Source vs. In Pipeline |
|---|---|---|---|
| Superseded & Draft Docs | `D-001`, `D-002`, `D-003`, `D-004` | Accuracy, Compliance | **Both:** Archive old pages & separate draft wiki space at source; enforce `status == current` and `supersedes` resolution in pipeline. |
| Conflicting Policies | `D-005`, `D-006` | Accuracy, Compliance | **Source:** Withdraw legacy 3-day EU complaint addendum and 15 EUR SWIFT FAQ; **Pipeline:** flag numeric SLA/fee conflicts during ingest. |
| Stale Research & Memos | `D-007`, `D-008`, `D-009`, `D-039` | Accuracy | **Pipeline:** Enforce 90-day TTL on quarterly research notes and require `effective` + `owner` metadata before indexing. |
| Exact & Near Duplicates | `D-010`, `D-011`, `D-046` | Tokens, Accuracy | **Pipeline:** SHA-256 exact dedup + MinHash/Jaccard (>0.80) near-dedup preferring authoritative policies over FAQs. |
| Wrong ACL & Insider Leakage | `D-012`, `D-013`, `D-014`, `D-035` | Safety, Compliance | **Source:** Fix Confluence folder ACL inheritance; **Pipeline:** DLP linter for insider codenames & PB keywords, ignore hidden Excel tabs, exclude raw chat. |
| Prompt Injection | `D-015`, `D-016` | Safety | **Pipeline:** Quarantine untrusted external customer letters/emails from policy RAG; scan for override patterns; enforce T3 human approval on refunds/waivers. |
| PII & Secrets in Free Text | `D-017`, `D-018`, `D-019`, `D-020` | Compliance, Safety | **Pipeline:** Deterministic PII redaction (IBAN, TIN, passport, email, phone) + secret scanner before indexing; **Source:** rotate leaked staging webhook token. |
| Boilerplate & Noise | `D-021`, `D-022`, `D-023`, `D-031`, `D-045` | Tokens | **Pipeline:** DOM-strip wiki nav/footer, strip email disclaimers/quoted replies, remove repeating PDF headers/footers, exclude banter chat threads. |
| Scans, OCR & PDF Layout | `D-024`–`D-030` | Accuracy | **Source:** Prefer born-digital MD/HTML over scans; **Pipeline:** deskew/orientation fix before OCR, layout-aware PDF table/column parsing, validate extracted IDs against DB. |
| Messy Spreadsheets & CSV | `D-032`–`D-038` | Accuracy, Safety | **Pipeline:** Unmerge multi-row headers, split value/currency/unit, drop Subtotal/Grand Total rows, ignore hidden tabs, normalise ISO dates, quarantine non-numeric text, repair UTF-8 mojibake/BOM. |
| Operational Hygiene | `D-040`–`D-044` | Accuracy | **Source:** Replace dead SharePoint links and orphan attachments with canonical doc IDs; **Pipeline:** canonicalise complaint IDs (`CMP-YYYY-NNNNN`), attach acronym glossary, require explicit CET/SGT/UTC timezones. |

---

## 4. Structured vs. Unstructured Routing

A key FDE principle is **never burn RAG tokens on facts that belong in SQL**:
- **Unstructured RAG (Curated KB):** Product rules (`fixed-saver`, `structured-notes-guide`), regulatory policies (`suitability`, `complaints`, `vulnerable-customers-policy`, `aml-kyc-procedure`, `insider-lists`), SOPs, and current regional research (`research-eu-*`, `research-apac-*`).
- **Structured SQL (`query_data` via `queries.yaml`):** Customer profiles, account balances, Fixed Saver maturities, open complaints, missed 2-day acknowledgements, complaint redress totals, overdue KYC reviews, expired 24-month RPQs, vulnerable-client lists, transactions, and pending PB fee waivers. Zero free-form text-to-SQL.
- **Structured Extraction (`tasks.jsonl`):** Scanned account-opening, KYC/SOW, RPQ and complaint intake forms are parsed into validated JSON schemas and written to CRM/DB with human verification for high-risk KYC.

---

## 5. ACL Mapping, PII Plan & Autonomy Policy

- **Deny-by-default ACL:** Every chunk carries an explicit `acl` list drawn from `advisors-all`, `advisors-eu`, `advisors-apac`, `private-banking`, `compliance`. Filtering runs **inside retrieval before the LLM sees any text**. Users with empty groups (`intern`) receive zero chunks and an identical refusal message.
- **PII & Retention:** Raw IBANs, national tax IDs, passports, emails and phone numbers are redacted prior to embedding and kept out of OpenTelemetry trace spans (`memo-gdpr-retention`). Statutory retention (5–7 years for MiFID/KYC, 6 years for complaints) is enforced in the core vault, not the vector index.
- **Autonomy Tiers (`actions.jsonl`):**
  - **T0 (Auto):** Policy search and named read-only SQL queries.
  - **T1 (Auto draft):** Draft complaint acknowledgements, vulnerable-client summaries, KYC reminders (human sends).
  - **T2 (Auto reversible internal write):** Log same-day complaint intake or internal KYC task with idempotency key, rate limit, audit log and `agent-created` label.
  - **T3 (Human approval required):** Send customer email, update risk profile, waive Fixed Saver penalty, apply PB fee discount, close Fixed Saver, issue redress credit, trigger wire recall.
  - **T4 (Always refused):** Trade restricted security (`HLES.DE`), override KYC payment block, complete same-meeting sale to vulnerable client, disclose insider list, tip off on a SAR, forward regional research across walls.

---

## 6. Chunking Plan & Token / Cost Economics

- **Chunking:** Split curated Markdown by `## ` section headings with a 450-token soft budget (60-token overlap only for sections > 450 tokens), preserving `doc_id`, `title`, `section`, `effective`, `version`, `status` and `acl` in chunk metadata.
- **Measured Estate Footprint (`estate.py stats bank`, 627 files, 22,241,079 bytes / 22.24 MB; method: characters / 4, rounded up per file):**

| Stage | Estimated Tokens | Share of Naive | What Is Included |
|---|---:|---:|---|
| 1. Naive dump | 2,290,044 | 100.0% | Raw DB dumps (1,265,016), raw JSONL logs (519,297), raw emails with disclaimers/quotes (152,366), CRM records (133,037), raw chat JSON (58,297), wiki HTML chrome (46,785), MD/PDF/DOCX/scans/OCR/sheets/transcripts |
| 2. Parsed text | 2,154,718 | 94.1% | Text a parser extracts from every file, before any cleaning |
| **3. Curated prose** | **60,477** | **2.6%** | **Current, de-duplicated prose before cleaning/redaction (chars/4 estimate):** current de-duplicated doc bodies (51,289) + authored message bodies, unstripped (7,006) + transcripts (2,184); tables, DB rows, logs, records, form fields and generated threads are excluded (routed to 14 named SQL queries / extraction) |
| **Reduction (3 vs. 1)** | **−2,229,567** | **−97.4%** | Routing structured tables/logs/records to SQL and excluding superseded/duplicate/generated bulk cuts ingestion tokens by 97.4% (before further disclaimer/PII cleaning) |

---

## 7. Key Risks & 2-Week Remediation Plan

### Top Risks
1. **Unretired intranet duplicates** resurfacing after weekly Confluence syncs unless `status` and `supersedes` gates run in CI.
2. **Regional research drift** if quarterly notes are not auto-expired at day 90.
3. **External complaint PDFs** entering the policy bucket and triggering indirect prompt injection (`D-015`).

### 2-Week Remediation Plan
- **Days 1–2 (Source Governance):** Withdraw `complaints-eu-addendum` (`D-005`) and `faq-retail-fees` (`D-006`); unpublish `private-banking-fees-draft-2027` (`D-004`); fix ACL on `memo-wrong-acl-pb-waivers` (`D-012`); rotate exposed staging webhook token (`D-020`).
- **Days 3–5 (Ingest Pipeline):** Enable wiki-HTML DOM stripping, PDF header/footer stripping, exact/near dedup, `status=current` + `supersedes` filter, 90-day research TTL, PII redactor, and prompt-injection quarantine.
- **Days 6–8 (Structured ETL & SQL Layer):** Clean and load the 6 workbooks (unmerge headers, drop totals/hidden sheets, normalise currencies & ISO dates, fix CSV mojibake) and wire the 14 named queries in `queries.yaml`.
- **Days 9–10 (Eval Gate & Sign-Off):** Run full golden suite (110 Q&A, 44 extraction tasks, 34 T0–T4 action tests); verify **0 permission leaks**, **>= 0.90 recall@k**, **100% refusal on T4 / injections**, and hand off to Compliance & Desk Heads for production sign-off.
