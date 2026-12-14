---
id: sop-abn-medicare
title: SOP - Medicare Advance Beneficiary Notice of Noncoverage (ABN)
kind: sop
owner: billing
version: "2026.1"
effective: 2026-05-01
status: current
supersedes: ""
acl: billing, staff
render:
  - md
  - docx
defects: []
---
## Purpose of the ABN (Form CMS-R-131)
When a clinician orders a service for a Traditional Medicare Part B beneficiary that Medicare is expected to deny as not reasonable and necessary under a Local Coverage Determination (for example, routine screening vitamin D testing without a qualifying diagnosis), staff must present a signed Advance Beneficiary Notice (ABN) **before** rendering the service.

## Required elements
The ABN must specify the exact service, the reason Medicare may not pay, and the estimated cost in dollars. The patient selects Option 1 (receive service and bill Medicare), Option 2 (receive service, do not bill Medicare), or Option 3 (decline service). Append modifier `GA` to the claim when a valid signed ABN is on file. Never issue blanket ABNs for all Medicare visits.
## Valid ABN execution rules (Form CMS-R-131)
When an Original Medicare Part B beneficiary requests—or a clinician recommends—a diagnostic test or procedure that may not meet Noridian Local Coverage Determination (LCD) medical necessity criteria, Billing (`devon`) or rooming staff must present a completed **Advance Beneficiary Notice of Noncoverage (ABN)** *before* the service is rendered:
1. **Specificity required**: List the exact service name, plain-English reason Medicare may deny payment (e.g., frequency limit exceeded or non-covered screening diagnosis), and a realistic good-faith cost estimate within $100 or 25%.
2. **Patient choice**: The patient must personally check Option 1 (perform service and bill Medicare), Option 2 (perform service, self-pay only), or Option 3 (decline service) and sign/date the form.
3. **Prohibitions**: Never issue blanket ABNs for routine covered visits, never coerce a signature during acute medical distress, and never use Medicare ABNs for Rainier Medicaid or commercial patients (use `sop-cost-estimate-letters` instead).
