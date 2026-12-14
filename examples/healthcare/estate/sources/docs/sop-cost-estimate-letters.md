---
id: sop-cost-estimate-letters
title: SOP - Good Faith Estimates and non-covered service cost estimate letters
kind: sop
owner: billing
version: "2026.1"
effective: 2026-06-10
status: current
supersedes: ""
acl: billing, staff
render:
  - md
  - docx
defects: []
---
## When a cost estimate letter is required
Larchmere issues a written cost estimate letter in two situations:
1. **Uninsured or self-pay patients (No Surprises Act Good Faith Estimate)**: Provide a written Good Faith Estimate within 1 business day when a visit is scheduled 3-9 business days in advance, or within 3 business days when scheduled >= 10 business days ahead.
2. **Denied non-covered services**: Before billing an insured patient for a service denied as non-covered by their payer, send a cost estimate letter detailing the CPT description, allowed/sliding-fee discount amount, and financial assistance contact (`billing@larchmere.example`, 206-555-0130).

## Dispute threshold
If the final billed charge for an uninsured patient exceeds the Good Faith Estimate by $400 or more, the patient may initiate the federal Patient-Provider Dispute Resolution process within 120 calendar days of the bill date.
## No Surprises Act Good Faith Estimate (GFE) and delivery workflow
Under the federal No Surprises Act and Larchmere's financial transparency commitment, Billing (`devon`) generates a written **Cost Estimate Letter / Good Faith Estimate** for every uninsured or self-pay patient—and for insured patients electing a non-covered service—before scheduling non-emergency care:
- **Delivery deadlines**: Provide within **1 business day** when the service is scheduled 3–9 business days ahead, or within **3 business days** when scheduled >= 10 business days ahead.
- **Required contents**: Itemised CPT/HCPCS codes, expected Larchmere self-pay rate, applicable 2026 Sliding-Fee Discount Program band (`pol-sliding-fee-2026`), and clear notice of the patient's right to dispute bills exceeding the estimate by >= $400.
- **Statement hold**: Billing must never issue a patient collection statement until the written estimate has been delivered via Patient Portal or first-class mail.
