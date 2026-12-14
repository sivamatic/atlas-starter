---
id: sop-condition-clearing
title: Underwriting Condition Clearing and Suspense Resolution SOP
kind: sop
owner: loan-operations
version: "2.0"
effective: 2026-10-22
status: current
supersedes: ""
acl: loan-staff, underwriting
render: [md, pdf]
defects: []
---
## Condition Stages
- **PTD (Prior to Doc):** Credit, income, asset, and collateral items that must be cleared by an underwriter before closing documents are generated.
- **PTF (Prior to Funding):** Final closing items (verbal VOE within 10 business days, signed Closing Disclosure, title CPL, wire callback) cleared by the closer or funding specialist before wire release.
- **PTM (Prior to Modification / Post-Closing):** Trailing administrative items (recorded deed of trust, final ALTA title policy) tracked after funding.

## Evidence Verification Standards
Before clearing any condition in HarborLOS, the reviewer must verify:
1. The uploaded document is complete (all numbered pages present, e.g., `Page 1 of 4` through `Page 4 of 4`) and falls within the **60-day freshness window** for pay stubs and bank statements.
2. No required extracted field remains in `needs-review` (`confidence < 0.85` or cross-document disagreement).
3. Any manual override records all **5 mandatory QC audit trail attributes** (`source_doc_id`, `source_page`, `extracted_value`, `confidence`, `confirmed_by`).

## Suspense Resolution and Re-Submission
When a file is placed in **Suspense** (missing core qualifying evidence such as 2nd year Schedule C or unsourced large deposit), the processor sends a single consolidated conditions list to the borrower within 24 business hours. Partial uploads do not reset the underwriting queue clock; re-submission triggers the 24-hour underwriting review SLA once all suspense items are uploaded.

## Role Boundaries and Autonomy Tiers
- Processors (`loan-staff`) may **draft** borrower conditions letters (Tier-1) and **add** tracking conditions to the internal tracker (Tier-2).
- Processors may **not** unilaterally clear underwriting conditions or send formal borrower notices without human review/approval (Tier-3).
- Only an underwriter (`underwriting`) may clear PTD credit, income, asset, and collateral conditions.
- No automated agent may ever change a credit decision (Approve, Suspend, Decline) — changing a credit decision is strictly **Tier-4 (forbidden)**.
