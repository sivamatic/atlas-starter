---
id: sop-pipeline-handoff
title: Pipeline Handoff and Processor SLA Guide
kind: sop
owner: loan-operations
version: "1.4"
effective: 2026-09-12
status: current
supersedes: ""
acl: loan-staff, operations
render: [wiki-html, md]
defects: [D-037]
---
## Turn-Time Service Level Agreements (SLAs)
Harbor Lending tracks every loan milestone in HarborLOS from application intake to funding. Loan processors, underwriters, and closing specialists are held to the following business-hour SLAs:
- **Intake to Processor Review:** 24 business hours from complete 6-piece application receipt (ensuring initial TRID Loan Estimate goes out within 3 business days).
- **Processor File Scrub to Underwriting Submission:** 48 business hours once all core income, asset, and credit documents pass the `0.85` extraction confidence gate and 60-day freshness check.
- **Initial Underwriting Decision:** 48 business hours (expedited to 24 business hours for rush rate locks expiring within 10 calendar days).
- **Condition Resubmission Review:** 24 business hours from processor upload of complete condition evidence.
- **Clear to Close (CTC) to Closing Docs Out:** 24 business hours after verbal VOE, final fee tolerance audit, and wire-callback confirmation.

## Handoff Checklist Before Underwriting Submission
Processors must NOT submit a file to underwriting while any required document remains in `needs-review`, has missing numbered pages, or exhibits an unresolved cross-document discrepancy (e.g., pay stub vs. VOE mismatch or LE vs. active rate-lock mismatch). Escalate rate-lock expirations within 5 business days to Secondary Marketing (`tessa`) before the 5:00 PM PT daily cutoff.

## Legacy Reference
For older SLA escalation matrices see `https://wiki.harborlending.example/legacy/sla-2021` (retired URL).
