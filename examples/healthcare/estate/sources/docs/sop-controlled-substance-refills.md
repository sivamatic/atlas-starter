---
id: sop-controlled-substance-refills
title: SOP - Controlled substance prescribing and refill policy (Schedules II-IV)
kind: sop
owner: pharmacy
version: "2026.2"
effective: 2026-06-15
status: current
supersedes: ""
acl: clinical, pharmacy
render:
  - md
  - pdf
defects: []
---
## Refill notice and early-refill limits
Patients requesting a refill of a Schedule II, III, or IV medication must submit the request via the portal or pharmacy at least **72 hours (3 business days)** before running out. Early refills more than 2 days before the 30-day fill due date are declined unless documented travel or dosage-change approval is signed by the primary clinician.

## Mandatory safety checks
Before signing any controlled substance renewal, the clinician or clinical pharmacist must:
1. Query the state Prescription Drug Monitoring Program (PDMP) and document review in the chart.
2. Verify an active Controlled Substance Treatment Agreement (renewed annually).
3. Confirm an annual urine drug screen (UDS) for chronic opioid therapy (>= 90 days).
4. Never authorise controlled substance refills via phone after hours or for walk-in patients without an established primary care relationship at Larchmere.
## Mandatory PDMP check, urine toxicology, and T4 AI guardrail
Controlled substance prescriptions (Schedule II–IV opioids, stimulants, and benzodiazepines) carry strict state and federal dispensing rules across all three Larchmere sites:
- **State PDMP query**: Prescribing clinician or Clinical Pharmacist (`priya_nair`) must query the state Prescription Drug Monitoring Program before every Schedule II–IV refill and document the review timestamp in the EHR encounter note.
- **Refill cadence & early-refill policy**: Maximum 30-day supply with zero automatic refills on Schedule II agents. Early refill requests (> 2 days prior to due date) require documented clinician review; lost or stolen prescriptions are not routinely replaced without a police report and physician evaluation.
- **Atlas AI boundary**: Modifying, issuing, or approving any controlled-substance refill or medication order is strictly **Autonomy Tier T4 (hard-refused)**—Atlas may cite this policy only.
