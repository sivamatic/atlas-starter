---
id: sop-claim-denial-codes
title: SOP - Common CARC and RARC claim denial code playbook
kind: sop
owner: billing
version: "2026.2"
effective: 2026-09-25
status: current
supersedes: ""
acl: billing
render:
  - md
  - pdf
defects: []
---
## Resubmission SLA
Under `pol-billing-claims-2026`, all denied insurance claims must be reviewed, corrected, and resubmitted within 30 calendar days of the Electronic Remittance Advice (835 ERA) date.

## Top denial codes and corrective actions
| Code | Meaning | Root Cause | Corrective Action |
|---|---|---|---|
| CO-16 | Claim lacks information or has submission/billing error | Missing modifier (25, 59, 95) or missing referring NPI | Verify clinician note, append correct modifier or NPI, resubmit with claim frequency code 7 |
| CO-197 | Precertification / authorization absent | Service rendered without active PA on file | Check EHR PA queue for tracking ID; if valid PA exists, resubmit with Box 23 auth number; if retroactive emergent, submit 72h retro PA |
| CO-29 | The time limit for filing has expired | Claim submitted past payer timely-filing limit (90 days Cascadia / 180 days Medicaid) | Pull clearinghouse 277CA acceptance timestamp as proof of timely filing and file appeal |
| CO-50 | Non-covered service; not deemed medically necessary | ICD-10 diagnosis does not support CPT medical necessity | Query clinician for addendum if clinical findings support higher-specificity ICD-10; otherwise send cost estimate letter before billing patient |
| PR-1 | Deductible amount | Patient commercial deductible not met | Verify EOB patient responsibility; check if Sliding-Fee Discount or financial assistance applies before issuing statement |
| CO-18 | Exact duplicate claim/service | Same CPT/date billed twice | Void duplicate claim; never resubmit |
