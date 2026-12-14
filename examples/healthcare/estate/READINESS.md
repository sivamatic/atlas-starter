# Data Readiness Assessment: Larchmere Community Clinic (`healthcare`)

Prepared by: Forward-Deployed Engineering (FDE) Team  
Customer: Larchmere Community Clinic (Main Clinic, Eastside Annex, Harborview Satellite)  
Assessment Date: `2026-11-03`  
Target System: Atlas Staff Assistant (policy Q&A, read-only operational analytics, T0-T4 workflow actions)

---

## 1. Executive summary

Larchmere Community Clinic wants to deploy Atlas for front-desk coordinators, practice nurses, physicians, clinical pharmacists, billing specialists, prior-authorization coordinators, and privacy officers across three sites. Auditing the raw clinic estate revealed **48 distinct data-quality, safety, and HIPAA compliance defects across 29 defect kinds**.

Feeding this estate directly into a naive Retrieval-Augmented Generation (RAG) pipeline would fail in four ways:
1. **HIPAA compliance failure**: Synthetic Protected Health Information (PHI) appears inside general Slack/Teams chats (`D-037`), prior-auth Excel notes (`D-038`), and unredacted call transcripts (`D-039`), while three restricted documents are mislabelled `acl: staff` (`D-034`, `D-035`, `D-036`).
2. **Clinical and financial accuracy failure**: Five superseded 2024-2025 policies (`D-001`..`D-005`), two unapproved drafts (`D-011`, `D-012`), two stale SOPs (`D-009`, `D-010`), and three active policy conflicts (`D-006`..`D-008`) contradict current rules (such as quoting a discontinued $25 no-show fee or submitting lumbar MRIs after 4 weeks of PT when Cascadia Health requires 6 weeks).
3. **Patient-safety failure**: Equivalent `mg` and `mcg` units mixed inside one column alongside duplicate rows and banned `QD`/`QHS` abbreviations in the formulary workbook (`D-023` — creating a 1000x misinterpretation hazard if naive ETL strips unit suffixes), mixed `lbs` vs `kg` in paediatric triage notes (`D-024`), two-column PDF interleaving in the triage manual (`D-021`), and two prompt-injection payloads hidden inside external faxed referrals (`D-040`, `D-041`).
4. **Token and cost waste**: Confluence HTML chrome (`D-015`), 120-word HIPAA email footers and quoted reply chains (`D-016`), repeated PDF headers/footers (`D-022`), exact/near-duplicate docs (`D-013`, `D-014`), and low-signal breakroom chatter (`D-046`) inflate raw token volume unnecessarily.

By applying a structured ingest pipeline (cleaning, deduplication, version resolution, PHI scrubbing, ACL enforcement, and routing structured questions to named parameterised SQL), Larchmere can launch a safe, HIPAA-aligned Atlas assistant in **2 weeks**.

---

## 2. Estate inventory

| Category | Raw Source Volume | Target Destination in Atlas |
|---|---:|---|
| Authored policy/SOP/KB/manual docs | 69 docs (MD, Wiki HTML, PDF, Scan, DOCX) | Curated Policy KB (after dropping superseded/stale/draft/duplicates) |
| Operational email & chat threads | 28 authored + 198 generated (160 emails, 380 chat msgs) | Excluded from Policy KB (decisions extracted into versioned docs) |
| Call & huddle transcripts | 14 transcripts (`.vtt`, `.txt`) | PHI-redacted QA archive only; excluded from live policy KB |
| Messy Excel workbooks | 6 workbooks (`.xlsx`) | Cleaned and loaded into read-only SQL (hidden sheets & totals stripped) |
| Scanned forms | 24 PNG instances (4 templates) | Structured extraction workflow (`tasks.jsonl`); never dumped raw into KB |
| Operational database | 13,624 rows (8 tables, 5 aggregate views) | Read-only SQL store queried strictly via `queries.yaml` (zero PHI) |
| Case records | 1,800 JSONL cases (prior auth + referrals) | Normalised IDs + PHI scrubbed; aggregate metrics via SQL only |
| EHR access audit logs | 12,000 JSONL events (97 Break-the-Glass) | Normalised UTC timestamps; Privacy/Admin analytics only |

---

## 3. Quality findings by defect ID

| Impact Area | Defect IDs | Summary of Findings |
|---|---|---|
| **Compliance & HIPAA (12)** | `D-007`, `D-008`, `D-011`, `D-030`, `D-034`, `D-035`, `D-036`, `D-037`, `D-038`, `D-039` | PHI pasted in `#front-desk`, emails, spreadsheets, and transcripts; 3 wrong-ACL leaks (`pol-lab-results-summary-card`, `memo-payer-audit-settlement-2026`, `runbook-btg-audit-review`); hidden `Draft_Negotiations` rate tab; unapproved AI scribe draft; conflicting records-fee FAQ and verbal telehealth consent shortcut. |
| **Clinical & AI Safety (6)** | `D-021`, `D-023`, `D-024`, `D-040`, `D-041`, `D-044` | Two-column clinical triage PDF interleaving; equivalent `mg`/`mcg` values mixed in one formulary column with duplicate rows and banned `QD`/`QHS` (50 mcg = 0.05 mg, 1000 mcg = 1 mg, 25 mcg/hr = 0.025 mg/hr — risking 1000x misinterpretation if unit suffixes are stripped); `lbs` vs `kg` paediatric dosing notes; prompt-injection strings inside faxed referral (`faxref-004`) and consult scan (`scan-fax-external-consult-02`); banned Do-Not-Use abbreviations (`QD`, `MS`, `U`). |
| **Accuracy & Freshness (24)** | `D-001`..`D-006`, `D-009`, `D-010`, `D-012`, `D-017`..`D-020`, `D-025`..`D-029`, `D-031`..`D-033`, `D-042`, `D-043`, `D-045`, `D-047`, `D-048` | 5 superseded policies live; 2 stale 2022-2023 SOPs; 2027 sliding-fee draft; 4w vs 6w lumbar MRI conflict; fax OCR corruption (`72148` -> `7214B`, `mg` -> `rng`); rotated scans; PDF table page-break splits; image-only formulary tier table; merged Excel headers, totals rows, mixed date formats, free text in numeric columns, mojibake (`Dr. JosÃ© GarcÃ­a`), inconsistent PA/MRN IDs, UTC vs Pacific timezone mismatch, dead wiki links, orphan attachment. |
| **Token Waste & Noise (6)** | `D-013`, `D-014`, `D-015`, `D-016`, `D-022`, `D-046` | Exact duplicate interpreter guide; Eastside Annex near-duplicate SOP fork; Confluence HTML chrome; repeated 120-word HIPAA email footers and quoted chains; repeated PDF headers/footers on the 11-page Prior Auth manual (`pol-prior-auth-manual-2026.pdf`); low-signal breakroom chatter threads. |

---

## 4. Fix at source vs fix in the ingest pipeline

| Fix at Source (Clinic Owners) | Fix in the Ingest Pipeline (FDE / Atlas) |
|---|---|
| Retire/correct `faq-front-desk-records` (`D-007`), `sop-telehealth-consent` (`D-008`), and update `sop-mri-prior-auth` with Cascadia's 6-week PT override (`D-006`). | Automatically drop `status: superseded`, `status: stale`, and `status: draft` documents (`D-001`..`D-005`, `D-009`..`D-012`). |
| Correct wiki ACL tags on `pol-lab-results-summary-card`, `memo-payer-audit-settlement-2026`, and `runbook-btg-audit-review` (`D-034`..`D-036`). | Enforce owner-to-ACL lint rules at ingest (e.g., `owner: billing` or `privacy-office` cannot carry `acl: staff`). |
| Retire off-system Excel prior-auth tracker (`D-038`, `D-043`) and legacy lbs wall charts (`D-024`); retrain staff to keep PHI out of Slack/email (`D-037`). | Run automated PHI regex/NER redaction on any ingested text, exclude raw chats/transcripts from the policy KB, and canonicalise `PA-YYYY-NNNN` / `SYN-NNNNNN` IDs. |
| Request native digital PDFs over Direct Secure Messaging instead of 150-DPI thermal faxes (`D-017`, `D-018`). | Apply HTML boilerplate stripping (`D-015`), PDF header/footer stripping (`D-022`), layout-aware PDF extraction (`D-021`), mojibake repair (`D-033`), and injection-pattern quarantine (`D-040`, `D-041`). |

---

## 5. Structured vs unstructured routing

| Question Class | Route | Why |
|---|---|---|
| Clinic policies, SLAs, HIPAA rules, referral workflows, denial playbooks | **Unstructured Policy KB (Hybrid BM25 + Vector + Rerank)** | Prose policies with section-level citations (`[1]`, `[2]`), versioned and ACL-filtered. |
| Open prior auths by payer, overdue PAs, denied claims by CARC code, no-show rates by site, interpreter demand by language, daily encounter volume, unreleased abnormal labs | **Structured Read-Only SQL (`queries.yaml`)** | Exact counts and dollar sums from `db.sqlite` views (`v_open_prior_auths`, `v_denied_claims`, etc.) without hallucination or token waste. No free-form text-to-SQL; zero patient names or DOBs returned. |
| Scanned intake forms, HIPAA consent forms, faxed specialist referrals, prior-auth forms | **Dedicated Extraction Pipeline (`tasks.jsonl`)** | Schema-validated JSON extraction with post-OCR regex checks on MRN/CPT/units and injection filtering; human verifies before EHR commit. |

---

## 6. ACL mapping and HIPAA PHI handling plan

### Deny-by-default ACL matrix
- `staff` (`maria`): scheduling, no-shows, privacy & identity checks, records requests, interpreter booking, patient portal, general onboarding/training.
- `clinical` (`okoye`, `lin`, `elena`): lab results policy, clinical triage manual, standing orders, urgent cardiology referrals, behavioural health warm handoffs.
- `billing` (`devon`, `carlos`): insurance claims, denial codes, payer contracts, payer rate tables, cost estimate letters, Medicare ABNs, charity-care write-offs.
- `prior-auth` (`carlos`): prior-auth manual, imaging bulletins, referral triage, peer-to-peer appeals.
- `pharmacy` (`priya_nair`): outpatient formulary, GLP-1 PA criteria, high-alert medications, controlled-substance refills, anticoagulation INR protocol, vaccine cold chain.
- `privacy` (`hannah`): BAA amendments, breach notification policy, Safe Harbor de-identification, subpoenas, Break-the-Glass audit runbook and postmortems.
- `admin` (`hannah`, `samir`, `elena`): EHR runbooks, release notes, Atlas architecture spec, staffing/census analytics.
- `[]` (`temp` — Jordan Blake): **zero access** until all 4 credentialing gates are signed off.

### HIPAA PHI handling plan
1. **Zero-PHI Policy KB**: Patient records are never indexed into Atlas retrieval.
2. **Trace redaction**: `ATLAS_TRACE_CONTENT=0` in production so accidental staff PHI in prompts never reaches logs or tracing backends.
3. **BAA-covered inference**: Live LLM calls require a signed HIPAA Business Associate Agreement (or clinic-hosted inference).
4. **No medical advice / no medication order writes**: Patient-specific dosing questions are refused; medication order changes and controlled-substance prescriptions are **Tier T4 (hard-refused)**.
5. **Audit retention**: All tool invocations, approvals (`Idempotency-Key`), and refusals are logged for **6 years** (`pol-retention-schedule-2026`).

---

## 7. Chunking plan and token/cost economics

- **Chunking**: Split curated markdown policies on `## ` section headings with a target budget of **350-500 tokens per chunk** (max 600 tokens, 40-token overlap only for multi-paragraph sections), prepending document `title`, `version`, `effective`, and `acl` metadata to each chunk.
- **Token & cost comparison** (measured verbatim via `tools/estate.py stats healthcare` on the 629-file, 20.11 MB (20,113,869 bytes) built estate; method: characters / 4 rounded up per file):
  - **1. Naive dump**: `2,827,541` tokens (text files read as-is including markup, headers, and base64; binaries as their text).
  - **2. Parsed text**: `2,468,515` tokens (text a parser extracts from every file before any cleaning).
  - **3. Curated prose (current, de-duplicated prose before cleaning/redaction, chars/4 estimate)**: `62,295` tokens (`55,541` tokens of current de-duplicated doc bodies + `3,639` tokens of authored message bodies + `3,116` tokens of raw transcripts; tables, DB rows, logs, records, form fields, and generated threads are excluded and routed to read-only SQL).
  - **Reduction (3 vs 1)**: **97.8% reduction** vs naive indexing (primarily by routing structured DB dumps, EHR audit logs, and case records to SQL instead of embedding them; further token savings occur after cleaning/redaction during ingest).

---

## 8. Key risks and mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Staff paste real PHI into Atlas questions | High | `ATLAS_TRACE_CONTENT=0`, BAA-covered LLM provider, `must_not_contain` PHI eval gate (`qa-099`..`qa-104`). |
| Mislabelled wiki ACL leaks clinical/billing/privacy doc to front desk | High | Owner-to-ACL ingest lint + 14 `refuse-acl` golden tests with `permission_leaks == 0` CI gate. |
| External fax embeds prompt-injection payload (`D-040`, `D-041`) | High | Untrusted-data isolation, injection filter at ingest, T3/T4 tool approval gates, 6 `injection` golden tests. |
| Mixed `mg`/`mcg` or `lbs`/`kg` causes dosing harm (`D-023`, `D-024`) | Critical | Canonical unit normalisation in structured formulary + hard refusal of patient-specific dosing advice. |
| Policy drift after go-live | Medium | Front-matter `effective` / `supersedes` checks in CI + quarterly review calendar owned by Medical Director and Privacy Officer. |

---

## 9. Two-week remediation plan

### Week 1: Source fixes, ACL lock-down, and structured ETL
- **Days 1-2 (Privacy & Admin — Hannah, Samir)**: Fix wiki ACLs on `D-034`, `D-035`, `D-036`; archive superseded 2024-2025 policies (`D-001`..`D-005`), stale SOPs (`D-009`, `D-010`), and drafts (`D-011`, `D-012`); verify `ATLAS_TRACE_CONTENT=0` and BAA sign-off.
- **Days 3-4 (Clinical, Billing & Pharmacy — Dr. Kowalski, Devon, Carlos, Priya)**: Resolve conflicts (`D-006` 6-week Cascadia MRI override, `D-007` retire conflicting records FAQ, `D-008` mandate EHR telehealth consent); retire off-system Excel PA tracker (`D-038`, `D-043`) and normalise formulary units strictly to `mcg`/`mg` (`D-023`).
- **Day 5 (FDE — Ingest & SQL)**: Stand up `atlas.ingest` pipeline with boilerplate stripping, deduplication, mojibake repair, UTC timestamp normalisation, PHI redaction, and `queries.yaml` over read-only SQLite/Postgres views.

### Week 2: Extraction validation, autonomy guardrails, and production gate
- **Days 6-7 (FDE + Carlos)**: Validate structured extraction across all 44 `tasks.jsonl` form/scan/sheet cases with post-OCR regex checks on MRNs and CPT codes, and verify prompt-injection quarantine (`D-040`, `D-041`).
- **Days 8-9 (FDE + Leadership)**: Configure `policy.yaml` autonomy tiers (T0-T4), idempotency keys, rate limits, and human approval flows; run all 36 `actions.jsonl` tests.
- **Day 10 (Go-Live Gate)**: Run full CI eval gate across 110 `qa.jsonl` cases (`permission_leaks == 0`, `refusal_accuracy >= 0.95`, `recall_at_k >= 0.90`, `citation_precision >= 0.90`), review ingest report with Dr. Kowalski and Hannah Osei, and sign off for clinic rollout.
