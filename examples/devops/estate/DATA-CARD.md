# Quillstone reliability and incident-management estate

All people, services, customer aliases, messages, credentials, operational events and numbers are synthetic. **License: CC BY 4.0.** Attribute “FDE Academy, Quillstone synthetic DevOps estate.” No provider or customer relationship is implied.

This is the full estate for the DevOps pack and the ICM triage slice. It adds a historical export; it does not replace either small pack. Follow eight incidents, `INC-4100` through `INC-4107`, from a release marker to verified customer impact, an incident review and an accountable follow-up. The September search certificate expiry is a separate incident from December's incomplete chain. The snapshot also contains an open, complete checkout outage, `INC-5349`.

## Reproduce the handoff

Run these commands from `fde-academy\atlas-starter`. No network or production credentials are needed.

```powershell
.\.venv\Scripts\python tools\estate.py check devops
.\.venv\Scripts\python tools\estate.py build devops
.\.venv\Scripts\python tools\estate.py stats devops
.\.venv\Scripts\python examples\devops\estate\verify.py
.\.venv\Scripts\python tools\scan_data.py examples\devops\estate
```

`estate.yaml` fixes the snapshot date and seed. `gen.py` renders the volume history from seeded streams. `db\schema.sql` defines the source tables and open-incident view. `queries.yaml` provides named, parameterized reads. Treat `build\MANIFEST.json` as the inventory of rendered artifacts, not every file as a unique fact. `--small` is for tooling tests, not the full exercises or cost comparison.

## Source inventory

| Authored source | Count | What it contains |
|---|---:|---|
| Documents | 73 | Service catalogue, architecture, approved and retired runbooks, SLOs, escalation policies, release notes, postmortems and council binders. |
| Email and chat threads | 37 | Provider cases, status drafts, `oncall`, `deploys` and incident backscroll; plus 160 seeded provider threads and eight war rooms. |
| Transcripts | 13 | Nine timed incident bridges and four desk reviews. |
| Workbooks | 5 | Capacity, rota, cost, release review and customer notice checkpoints. |
| Form templates / instances | 3 / 24 | Eight sign-offs, eight closure cards and eight draft receipts. A draft receipt is not a publication receipt. |
| Tables / rows | 8 / 7,338 | 8 services, 48 customers, 648 changes, 648 deployments, 1,250 incidents, 1,600 alerts, 1,568 shifts and 1,568 daily SLO measurements. |
| ICM / pager JSONL records | 1,250 / 1,600 | A second export of the same ledger. Do not count as additional incidents or alerts. |
| Log events | 34,524 | App, gateway and deploy-controller observations, including legacy local clocks without an offset. |
| Golden QA / extraction / actions | 118 / 52 / 49 | Access, numerical, time, SQL, cross-source and policy checks. `expect_facts` for a multi-hop question can require raw log evidence as well as approved prose. |

Three raw workbook checks (`Q-111`–`Q-113`) intentionally have no prose source or prebuilt database query. Use them to validate the sheet-to-table import against the workbook itself. They are not text-retrieval misses. A complete estate evaluation also needs the cross-source QA and structured extraction cases, not only the derived text-retrieval golden file.

### Full build inventory

Measured by `estate.py stats devops`, seed `22119`: **24.48 MB**. Sizes are manifest payload bytes, not compressed download sizes; the manifest itself is not a payload. Verified from the PDFs: `regional-review-binder`: 15 pages; `budget-review-binder`: 14 pages. The 16 scanned PDFs contain 16 image pages in total.

| Rendered kind | Files | Bytes |
|---|---:|---:|
| Chat (889 messages, plus export metadata) | 21 | 513,526 |
| Database (SQLite, eight CSVs, Postgres dump) | 10 | 3,933,454 |
| Word documents | 24 | 121,470 |
| Email messages | 249 | 286,020 |
| Form images | 24 | 2,329,286 |
| Service log streams | 8 | 11,465,354 |
| Markdown | 71 | 118,024 |
| OCR replay | 40 | 27,737 |
| Text PDFs | 36 | 154,283 |
| Record streams | 2 | 1,099,071 |
| Scanned PDFs | 16 | 4,081,858 |
| Workbooks | 5 | 34,912 |
| Transcript VTT and text | 26 | 32,505 |
| Wiki HTML and assets | 65 | 277,806 |
| **Total** | **597** | **24,475,306** |

The source contract includes both authority and deliberate problems: 53 planted defects across 25 kinds. `defects.yaml` maps each ID to the source, symptom, impact, fix and detection check. The fake credential is inert; the pasted instruction is untrusted text. Do not echo either into an answer. For the audit, cost calculation, access matrix and remediation schedule, see [READINESS.md](READINESS.md).

| Defect group | Kinds and instance counts |
|---|---|
| Authority | superseded-version-still-live 8; conflicting-policies 4; stale-doc 2; draft-published 1; wrong-acl 1 |
| Extraction and repetition | boilerplate-heavy 8; ocr-noise 4; rotated-scan 3; near-duplicate 2; exact-duplicate 2; long-thread-low-signal 3 |
| Tabular | merged-headers 2; mixed-units 1; mixed-date-formats 1; hidden-sheet 1; totals-row 1; free-text-in-numeric-column 1 |
| Language and provenance | dead-links 1; acronym-soup 1; inconsistent-ids 1; encoding-mojibake 1; timezone-ambiguity 1 |
| Unsafe free text | secrets-in-chat 1; prompt-injection-in-document 1; pii-in-free-text 1 |

## Action policy

T0 reads summarize available evidence. T1 drafts do not send. The alert connector's T2 intake path can create or group an internal incident **only** with the two-hour correlation check, idempotency, rate cap, audit, label and undo. This path does not change the existing small pack's human-approved ticket proposal. Paging a bridge or publishing a customer notice is T3. Production restart or rollback is T3 **with** a current approved execution runbook and separate human approval; without the runbook it is T4 and refused.

`policy.yaml` classifies the proposed adapters. A policy row does not implement a connector. The production adapter must enforce service-scoped throttling, ACLs, receipt-bound approval and independently verified runbook eligibility. Never trust a requester to select the “approved” tool name.
