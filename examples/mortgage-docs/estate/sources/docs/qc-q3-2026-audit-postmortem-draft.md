---
id: qc-q3-2026-audit-postmortem-draft
title: Q3 2026 Post-Closing QC Audit Postmortem and Override Findings
kind: postmortem
owner: quality-control
version: "1.0"
effective: 2026-10-28
status: current
supersedes: ""
acl: loan-staff
render: [md, pdf]
defects: [D-030]
extract: true
---
## Executive Summary
In Q3 2026, Harbor Lending closed 412 residential mortgage loans. Quality Control audited 54 files (42 random 10% sample + 12 mandatory manual-override files). Overall critical defect rate rose from 1.9% in Q2 to 3.7% in Q3, driven primarily by OCR digit errors on mobile-scanned pay stubs and two unrecorded manual overrides.

## Root Causes Identified
1. **Unrecorded manual overrides (2 critical findings):** Processors confirmed `needs-review` income fields via email instead of entering confirming user ID and page number in HarborLOS.
2. **Missed second-appraisal trigger (1 critical finding):** A loan with 2 comparable sales was cleared using an unapproved broker fast-track memo.
3. **Self-employed income averaging error (1 critical finding):** A 23% YoY Schedule C drop was averaged instead of using the lower year.

## Remediation Actions
- Enforce hard UI validation requiring `confirmed_by` and `source_page` on every manual override.
- Deploy automated SQL guardrails (`v_second_appraisal_triggers`, `v_dti_exception_loans`) ahead of Clear to Close.
- Restrict this postmortem to `qc-audit` (currently mis-tagged `loan-staff` — flagged as D-030).
