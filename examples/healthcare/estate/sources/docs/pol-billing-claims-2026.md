---
id: pol-billing-claims-2026
title: Insurance claims submission and denial management (2026)
kind: policy
owner: billing
version: "2026.3"
effective: 2026-09-22
status: current
supersedes: pol-billing-claims-2025
acl: billing
render:
  - md
  - wiki-html
  - pdf
defects: []
---
## Submitting clean claims
Submit insurance claims within 5 business days of the patient visit. Before releasing a claim to the clearinghouse, verify that the CPT procedure codes, modifiers, and ICD-10 diagnosis codes match the clinician's signed encounter note and that active eligibility was confirmed.

## Managing denied claims
For every denied claim, read the CARC and RARC denial reason codes on the Electronic Remittance Advice (835 ERA), correct the coding, modifier, or attachment issue, and resubmit the corrected claim within 30 calendar days of the denial date. Log the root cause in the billing work queue so recurring errors are fed back to clinical coding.

## Non-covered services and patient billing
If a payer denies a claim stating the service is not covered under the patient's benefit plan, do not immediately send a statement. First verify whether a signed Advance Beneficiary Notice or financial responsibility waiver is on file, and send the patient a written cost estimate letter explaining the uncovered charge and financial assistance options before you bill them.
## Clean-claim scrubbing, 835 ERA reconciliation, and denial routing
Larchmere's Billing Team (`devon`) operates on strict revenue-cycle SLAs to keep days-in-A/R below 32 days and prevent timely-filing write-offs across Cascadia Health Plan, PacificCare Commercial, Rainier Medicaid, Medicare Part B, and Evergreen EPO:
- **Initial claim submission (5 business days)**: Every signed encounter is scrubbed for ICD-10 specificity, CPT modifier accuracy (`25` for separately identifiable E&M with procedure, `59`/`XS` for distinct procedural services, `LT`/`RT` laterality), and Box 23 prior-authorization numbers (`Loop 2300 REF*G1`) before electronic 837P transmission within **5 business days** of date of service.
- **835 ERA denial triage (30 calendar days)**: Electronic Remittance Advice batches post daily. Denied lines (`CO-197` missing PA, `CO-50` medical necessity, `CO-16` coding/modifier gap, `CO-29` timely filing) are routed by root cause and corrected/resubmitted (frequency code `7`) or appealed within **30 calendar days** of denial receipt.
- **Balance-billing prohibition**: Rainier Medicaid beneficiaries are never balance-billed for covered services or clinic-side PA omissions; uninsured and underinsured patients receive written Cost Estimate Letters and Sliding-Fee screening before any patient statement issues.

## Worked billing denial case
**Scenario**: An 835 ERA batch from Cascadia Health Plan returns `CO-197` (absence of precertification) on a $480 lumbar MRI follow-up claim (`CPT 72148`, Claim `CLM-2026-04118`).
1. Devon Price checks the EHR Authorization tab and confirms Carlos Mendez had secured valid approval `PA-2026-0389` three days prior to the scan, but the tracking number was omitted from CMS-1500 Box 23.
2. Devon enters `PA-2026-0389` into `Loop 2300 REF*G1`, sets claim frequency code `7` (replacement of prior claim), and transmits the corrected 837P electronically on Day 4—well inside Larchmere's **30-calendar-day** resubmission SLA.
3. Cascadia remits full contracted reimbursement on the next 835 cycle with zero patient balance.
