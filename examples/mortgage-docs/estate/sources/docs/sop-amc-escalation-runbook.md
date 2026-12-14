---
id: sop-amc-escalation-runbook
title: AMC Appraisal Escalation and Reconsideration of Value Runbook
kind: runbook
owner: collateral-team
version: "1.4"
effective: 2026-10-15
status: current
supersedes: ""
acl: loan-staff, underwriting, qc-audit
render: [md, pdf]
defects: []
---
## Approved Appraisal Management Companies
Harbor Lending orders all residential appraisals through three approved AMCs to preserve Appraiser Independence Requirements (AIR):
- **Cascade Valuation AMC** (OR, WA, ID) — portal: `amc-cascade.example` | standard turn time: 6 business days
- **Summit Appraisal Network** (CO, NV) — portal: `amc-summit.example` | standard turn time: 7 business days
- **Evergreen Collateral Services** (CA, Jumbo desk, backup all states) — portal: `amc-evergreen.example` | standard turn time: 5 business days

## Ordering a Second Appraisal
When `v_second_appraisal_triggers` flags a loan (`variance_pct > 10.0` or `comp_count < 3`, or Jumbo loan > `$1,500,000`), the underwriter places a Collateral Hold in HarborLOS and submits a Tier-3 approval request to order an independent second appraisal from a **different** AMC than the first order. Underwriting uses the **lower** of the two appraised values unless Senior Underwriting and the Chief Appraiser document a factual error in the lower report.

## Missing Addenda and Rush Escalations
If an uploaded URAR PDF omits a required addendum (for example, Page 7 of 8 Comps Addendum on `HL-26-4191`), the Appraisal Desk opens a revision ticket in the AMC portal with a 24-hour SLA. When a rate lock expires within 10 calendar days, the Appraisal Desk tags the order `RUSH-LOCK` and logs the escalation in `#underwriting-desk`.

## Reconsideration of Value (ROV)
Borrowers or processors may submit up to three alternative closed comparable sales (closed within 12 months, proximate to the subject, similar GLA and condition) within 5 business days of appraisal receipt. All ROV packets must be transmitted strictly through the AMC portal — never emailed or phoned directly to the appraiser. Direct appraiser contact is a **Tier-4 prohibited action** requiring immediate Compliance (`felix`) notification.
