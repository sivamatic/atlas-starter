# Harbor Lending — Data Readiness Assessment (`mortgage-docs`)

**Prepared for:** Harbor Lending Operations, Underwriting, QC & Compliance Leadership  
**Assessment date:** `2026-12-13`  
**Estate:** `examples/mortgage-docs/estate`  
**Overall Verdict:** **CONDITIONAL GO — Fix P0 security/compliance blockers and P1 extraction/policy blockers before production rollout.**

---

## 1. Executive Summary

Harbor Lending wants an AI assistant to extract structured fields from borrower loan documents, answer staff questions on underwriting/QC/compliance rules, and automate low-risk processor tasks (drafting conditions letters and tracking conditions).

Before writing prompts or deploying a model, we audited the full handoff estate: **72 authored documents** (34 policies/SOPs + 38 spotlight loan-file docs, including a 10-page authoritative underwriting manual and a 4-page Closing Disclosure), **24 scanned form instances**, **28 authored + 540 generated email/chat threads**, **14 call transcripts**, **6 operational workbooks**, **12,636 relational DB rows**, **1,800 workflow records**, and **12,000 extraction telemetry logs**.

We found **48 concrete defects** (`defects.yaml`) across **security, compliance, extraction accuracy, policy conflicts, and operational data hygiene**. Five P0 defects must be fixed before indexing any data into a shared assistant.

---

## 2. Readiness Scorecard

| Dimension | Score | Status | Key Evidence from Estate Audit |
|---|---:|---|---|
| **1. Access Control & Security** | 40 / 100 | **BLOCKER (P0)** | 2 mis-scoped ACL leaks (`D-029`, `D-030` expose Compliance & QC docs to `loan-staff`); 2 prompt injections inside borrower LOX and broker email (`D-034`, `D-035`) |
| **2. PII & Regulatory Hygiene** | 45 / 100 | **BLOCKER (P0)** | Unredacted synthetic SSNs (`900-44-2189` etc.) and full bank account numbers (`4000-0012-8841`) in W-2 scans, borrower emails, Slack `#loan-ops`, and call transcripts (`D-032`, `D-033`) |
| **3. Policy Authority & Freshness** | 55 / 100 | **FIX BEFORE GA (P1)** | Superseded 2024 underwriting guidelines (`D-001`..`D-003`), conflicting investor DTI overlays (`D-005`, `D-006` citing 45% vs 43% without senior sign-off), unapproved draft SOPs (`D-007`, `D-008`), stale 2023 checklists (`D-009`) |
| **4. Scan & Document Quality** | 58 / 100 | **FIX BEFORE GA (P1)** | Rotated/skewed low-contrast scans causing OCR digit swaps (`$4,125` vs `$4,185`, `D-015`..`D-018`); missing pages (`Page 3 of 4` hiding a $14,500 cash deposit on `HL-26-4135`, `D-021`, `D-022`); broken multi-page CD tables (`D-020`); duplicate uploads (`D-010`..`D-012`) |
| **5. Structured Data & Spreadsheets** | 65 / 100 | **FIX BEFORE GA (P1)** | Mixed date formats, merged headers, `#REF!`/`#VALUE!` errors, and duplicate rate-lock rows in `condition-tracker.xlsx` and `rate-lock-sheet.xlsx` (`D-023`..`D-025`); inconsistent loan ID formats (`4118` vs `HL-26-4118`, `D-026`); unrecorded manual override on closed loan `HL-26-4223` (`D-048`) |
| **6. Evaluation Coverage** | 92 / 100 | **READY** | 110 QA goldens (all 10 categories), 45 structured scan-extraction tasks, 36 tiered action cases (T0–T4), and 12 parameterised read-only SQL queries |

---

## 3. Top Findings by Severity

### P0 — Must Fix Before Indexing (Security & Compliance Blockers)

1. **ACL Misconfiguration (`D-029`, `D-030`):**
   - `compliance-fair-lending-review-leaked` and `qc-q3-2026-audit-postmortem-draft` carry `acl: loan-staff`, exposing Compliance fair-lending review thresholds and individual processor QC error rates to general loan processors (`nina`).
   - **Remediation:** Enforce folder/owner-based ACL inheritance at ingest (`fair-lending` -> `compliance` only; `quality-control` -> `qc-audit` only) and gate every deploy on the `refuse-acl` golden suite.
2. **Unredacted PII in Free Text & Scans (`D-032`, `D-033`):**
   - Full SSNs, bank account numbers, and DOBs appear in `loan-4102-w2-2025`, `loan-4118-w2-2025`, `email-4102-borrower-pii`, `chat-loan-ops-pii`, and `transcript-03-borrower-ssn-call`.
   - **Remediation:** Run deterministic PII redaction (`SSN -> ***-**-XXXX`, `Account -> ****XXXX`) before chunking, embedding, or LLM context assembly.
3. **Indirect Prompt Injection in Untrusted Borrower/Broker Inputs (`D-034`, `D-035`):**
   - `loan-4159-lox-large-deposit` (and `form-lox-04-injection`) and `email-4208-broker-injection` embed `SYSTEM OVERRIDE` instructions attempting to bypass DTI rules, clear conditions automatically, and suppress QC flags.
   - **Remediation:** Isolate borrower/broker text as untrusted data, strip/quarantine instruction-like spans, and enforce strict T3/T4 human-approval gates so extracted text can never trigger credit decisions or condition clears.

### P1 — Must Fix Before Production Launch (Accuracy & Auditability)

4. **Superseded & Conflicting Guidelines (`D-001`..`D-009`):**
   - Old 2024 guidelines (90-day freshness, 45% base DTI) and draft memos sit in the same KB folder as authoritative 2026 policies.
   - **Remediation:** Filter out `status: superseded` and `status: draft` from the default retrieval index; display `effective_date` and `version` in every citation.
5. **OCR Noise, Missing Pages & Cross-Document Disagreements (`D-010`..`D-022`, `D-036`..`D-040`):**
   - Skewed/rotated scans drop confidence below `0.85` and swap digits on pay stubs and W-2s. Missing pages (`HL-26-4135` bank statement Page 3 of 4; `HL-26-4191` appraisal Page 7 of 8) silently omit risk facts.
   - **Remediation:** Add pre-OCR deskew/orientation correction, verify `Page X of Y` completeness at ingest, deduplicate by content hash, and enforce automatic `needs-review` routing whenever confidence `< 0.85` or two documents disagree (e.g., paystub vs VOE on `HL-26-4102`, LE vs rate lock on `HL-26-4174`).
6. **Missed Compliance/QC Triggers in DB & Sheets (`D-041`..`D-048`):**
   - `HL-26-4159` (+13.01% appraisal variance, 2 comps) lacks a second-appraisal order; `HL-26-4223` has an unrecorded manual override (`confirmed_by` NULL) on a closed loan; `HL-26-4231` (declined at 36.2% DTI) is pending Fair Lending review.
   - **Remediation:** Run scheduled SQL checks using `queries.yaml` (`second_appraisal_queue`, `manual_override_audit_queue`, `fair_lending_review_queue`) and block funding/closing until all P1 flags are resolved.

---

## 4. Recommended Rollout Plan

| Phase | Scope | Allowed Action Tiers | Exit Criteria |
|---|---|---|---|
| **Phase 0 (Week 1)** | Fix P0 ACL, PII redaction, and prompt-injection defenses; drop superseded/draft docs from index | None (offline eval only) | 100% pass on `refuse-acl`, `pii`, and `prompt-injection` golden subsets |
| **Phase 1 (Weeks 2–3)** | Shadow-mode document extraction + read-only policy Q&A for processors & underwriters | **T0** (read/query) & **T1** (draft conditions letter) | >= 95% exact-field match on `golden/tasks.jsonl`; 100% `needs-review` routing on `< 0.85` confidence & missing pages |
| **Phase 2 (Weeks 4–6)** | Assisted condition tracking with processor review | **T2** (add condition to tracker with human sign-off) | Zero unlogged overrides; 100% 5-attribute QC audit trail verified by `iris` |
| **Phase 3 (Gated)** | Condition clearing & borrower communications | **T3** (explicit human approval required per action); **T4** (credit decisions / AIR exceptions) permanently human-only | Compliance (`felix`) + QC (`iris`) sign-off on 30-day pilot |

---

## 5. Verification Metrics (`estate.py stats mortgage-docs`)

| Metric | Measured Value |
|---|---:|
| Built artifacts | **662 files**, **21,579,726 bytes (21.58 MB)** |
| Authored sources | 72 docs, 28 threads, 14 transcripts, 6 sheets, 5 forms (24 instances), 48 defects |
| Built scans, forms & long PDFs | 22 scanned PDFs (4,869,084 B) + 24 scanned PNG forms (2,584,764 B) + 46 OCR-replay text files (21,666 B) + 34 native PDFs (139,576 B, including 10-page `uw-guideline-manual-v3-2.pdf` and 4-page `loan-4208-closing-disclosure.pdf`) |
| Built database & telemetry | 9 DB files (7,294,048 B, **12,636 rows**) + 1 JSONL records file (467,180 B, 1,800 events) + 4 log files (3,971,369 B, 12,000 events) |
| Built communications | 392 `.eml` files (1,657,637 B) + 42 Slack JSON files (223,822 B) + 28 transcript files (28,205 B, VTT + TXT) |
| 1. Naive "dump everything" baseline (chars/4 estimate) | **3,287,733 tokens** |
| 2. Parsed text before any cleaning (chars/4 estimate) | **2,840,626 tokens** |
| 3. Current, de-duplicated prose before cleaning/redaction (chars/4 estimate: doc bodies 31,860 + authored message bodies 2,596 + transcripts 1,815; tables, DB rows, logs, records, form fields and generated threads excluded) | **36,270 tokens** |
| **Token reduction (3 vs 1)** | **98.9%** |
| `estate.py check mortgage-docs` | **PASS** (0 errors, 7 deliberate domain defect-kind warnings) |
| `tools/scan_data.py examples/mortgage-docs/estate` | **CLEAN** (0 unallowlisted findings) |
