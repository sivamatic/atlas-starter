---
id: sop-phi-deidentification
title: SOP - HIPAA Safe Harbor de-identification for analytics and AI pipelines
kind: sop
owner: privacy-office
version: "2026.2"
effective: 2026-09-01
status: current
supersedes: ""
acl: privacy, admin, clinical
render:
  - md
  - pdf
defects: []
---
## Safe Harbor 18-identifier removal
Before any clinic dataset, transcript, or spreadsheet enters an analytics warehouse or AI retrieval index, remove all 18 HIPAA Safe Harbor identifiers:
1. Names (patient, relatives, household members).
2. Geographic subdivisions smaller than a state (street address, city, full ZIP; first 3 ZIP digits allowed only if population > 20,000).
3. All elements of dates (except year) directly related to an individual (birth date, admission/visit date, discharge date); ages > 89 aggregated into 90+.
4. Telephone numbers, fax numbers, and email addresses.
5. Medical Record Numbers (`SYN-xxxxxx`), health plan beneficiary numbers (`MBR-xxxxxx`), and claim/account numbers.
6. Device serials, URLs, IP addresses, biometric identifiers, and full-face photos.

## Free-text scrubbing requirement
Structured column removal is not sufficient. Free-text columns (such as prior-auth notes, chat threads, and call transcripts) frequently contain pasted names, DOBs, and MRNs and must pass automated regex + NER redaction with manual spot-check validation before leaving the clinical trust boundary.
## Pre-export review and free-text scrubbing requirements
Before any operational dataset leaves Larchmere's EHR for quality-improvement dashboards, board reporting, or AI evaluation, Samir Haddad and Hannah Osei verify full **HIPAA Safe Harbor (45 CFR 164.514(b)(2))** removal of all 18 identifiers—including names, dates more specific than year, full ZIP codes, phone numbers, emails, MRNs (`SYN-xxxxxx`), member IDs, and claim numbers linked to individuals.

Crucially, dropping structured identifier columns is **not sufficient** when free-text columns (`notes`, call transcripts, or chat exports) remain in the extract, because staff routinely paste names, DOBs, and callback numbers into free-text fields (`D-037`, `D-038`, `D-039`). All analytics exports must either drop free-text columns entirely (using read-only aggregate views in `queries.yaml`) or pass validated automated PHI redaction plus a 5% manual Privacy Office spot-check.
