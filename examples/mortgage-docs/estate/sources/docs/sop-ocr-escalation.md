---
id: sop-ocr-escalation
title: OCR Quality Control and Manual Review Escalation SOP
kind: sop
owner: loan-operations
version: "1.5"
effective: 2026-11-01
status: current
supersedes: ""
acl: loan-staff
render: [md, wiki-html]
defects: []
---
## Purpose
Mobile phone photos and multi-generation fax scans frequently introduce skew, 90-degree rotation, creases, and low contrast that degrade OCR accuracy. This SOP defines how processors handle `needs-review` alerts from the Atlas extraction pipeline.

## Escalation Steps
1. **Check orientation, completeness, and legibility:** If a scan is rotated 90/180 degrees, missing a numbered page (`Page 3 of 4`), or blurred beyond human legibility, reject the document in HarborLOS and request a clean native PDF download or 300-DPI upright scan from the borrower.
2. **Verify numeric fields:** Inspect every currency amount, interest rate, date, and ID number where OCR confidence is below `0.85`. Watch specifically for `0`/`O`, `1`/`l`, `5`/`S`, `6`/`8`, and `8`/`B` digit substitutions (for example, `$4,125` misread as `$4,185` on a low-contrast pay stub).
3. **Cross-document reconciliation:** Compare pay stub annualized gross pay against W-2 Box 1 and VOE base salary; compare LE interest rate against `rate_locks.locked_rate_pct`; verify bank statement arithmetic (`opening + credits - debits == closing`) on every page.
4. **Confirm with complete 5-attribute audit trail:** When manually confirming or overriding a field in HarborLOS, record all five mandatory QC attributes: `confirmed_by` (user ID), `confirmed_at` (UTC timestamp), `source_doc_id`, exact `source_page`, and `override_reason`. Never confirm a field via email or Slack alone — unrecorded overrides trigger a Critical QC finding (`D-048`) and 100% post-closing audit selection.

## SLA and Escalation Path
Processors resolve `needs-review` flags within 8 business hours of upload. If a borrower fails to supply a legible replacement scan within 3 business days, escalate to the assigned underwriter and log a PTD condition so closing timelines remain visible on the pipeline report.
