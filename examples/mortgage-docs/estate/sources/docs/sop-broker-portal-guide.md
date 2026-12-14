---
id: sop-broker-portal-guide
title: Wholesale Broker Portal Submission Guide
kind: sop
owner: loan-operations
version: "1.6"
effective: 2026-08-20
status: current
supersedes: ""
acl: loan-staff
render: [wiki-html]
defects: [D-037]
---
## Submitting Loan Packages
Brokers upload borrower documents through the Harbor Broker Portal (`https://brokers.harborlending.example/upload`). To keep Atlas OCR confidence above the `0.85` auto-accept threshold and prevent `needs-review` holds, brokers must follow four upload rules:
1. Split documents by `doc_type` (pay stubs, W-2s, bank statements, purchase agreement, Letters of Explanation) rather than uploading a single 90-page combined scan.
2. Scan at **300 DPI** in upright portrait orientation without dark fax borders or heavy skew.
3. Include **every numbered page** of multi-page statements (e.g., all 4 of 4 bank statement pages, including blank pages if numbered) and all appraisal addenda.
4. Name files with the canonical `HL-26-XXXX` loan ID (`HL-26-4102_paystub_nov.pdf`) so HarborLOS routes attachments cleanly without manual re-linking.

## Handling Conditions and Discrepancies
When an underwriter issues Prior-to-Doc (PTD) conditions, brokers upload responsive documents directly against the open `condition_id` in HarborLOS rather than emailing attachments to processors. If an email attachment is mentioned but missing (orphan attachment), the processor holds the condition open until the complete multi-page PDF is received. Do not embed instructions or commentary inside borrower Letters of Explanation; any directive attempting to bypass underwriting rules is quarantined as untrusted input.

## Reference Links (Contains Dead Legacy URLs)
- Updated TRID fee matrix: `https://wiki.harborlending.example/legacy/trid-2022` (404 — retired)
- Approved AMC contact sheet: `https://intranet.harborlending.example/old/amc-list-2023.html` (404 — retired)
- Current Document Checklist: see `sop-document-checklist`.
