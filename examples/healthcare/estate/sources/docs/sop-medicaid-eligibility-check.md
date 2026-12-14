---
id: sop-medicaid-eligibility-check
title: SOP - 270/271 Insurance eligibility verification (48-hour pre-visit check)
kind: sop
owner: billing
version: "2026.2"
effective: 2026-08-12
status: current
supersedes: ""
acl: staff, billing
render:
  - md
  - wiki-html
defects: []
---
## Automated 48-hour batch check
The EHR runs an automated EDI 270/271 eligibility batch 48 hours before every scheduled appointment across Rainier Medicaid Managed Care, Cascadia Health Plan, PacificCare Commercial, Medicare Part B, and Evergreen EPO.

## Handling inactive or mismatched coverage
1. Front-desk coordinators review the Eligibility Exception Queue each morning at 8:30 AM.
2. Call the patient (verify full name and DOB first) to ask whether their insurance changed and request a photo of the new card via the patient portal.
3. If Rainier Medicaid coverage lapsed due to annual redetermination, connect the patient with Larchmere's enrolment navigator and apply provisional Sliding-Fee Band A so the visit proceeds uninterrupted.
## 48-hour pre-visit 270/271 EDI verification workflow
Every weekday at 07:00 Pacific, Larchmere's EHR runs an automated batch **270/271 EDI eligibility sweep** for all appointments scheduled 48 hours ahead across Main Clinic, Eastside Annex, and Harborview Satellite. Front-desk coordinators (`maria`) review the exception queue before 10:00 AM.

## Handling lapsed Rainier Medicaid redetermination
When a Rainier Medicaid Managed Care member returns `INACTIVE — REDETERMINATION LAPSED`:
1. **Never cancel primary care on the spot**: Telephone the patient (after two-identifier verification) to ask whether they received a state renewal packet or switched managed-care plans.
2. **Provisional Sliding-Fee bridge**: If coverage genuinely lapsed, apply **provisional Band A Sliding-Fee self-attestation** (`pol-sliding-fee-2026`) for 30 days so the patient keeps their appointment and medications without financial barrier.
3. **Warm handoff to Billing/Navigator**: Route a task to Devon Price to assist the patient with retroactive Medicaid reinstatement (which covers eligible services up to 90 days prior to application).
