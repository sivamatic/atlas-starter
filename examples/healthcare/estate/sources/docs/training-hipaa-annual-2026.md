---
id: training-hipaa-annual-2026
title: Annual HIPAA and Minimum-Necessary Staff Training (2026 Module)
kind: training
owner: privacy-office
version: "2026.1"
effective: 2026-01-15
status: current
supersedes: ""
acl: staff
render:
  - md
  - wiki-html
defects: []
---
## Completion requirement
Every Larchmere employee, clinician, contractor, and credentialed agency temp must complete this module within 14 days of hire and annually thereafter by March 31. Completion logs are retained for 6 years (`pol-retention-schedule-2026`).

## Scenario 1 - Phone caller asking about a spouse
A caller says: "Hi, I'm calling to confirm my husband's 2:00 PM appointment today."
- **Correct action**: Do NOT confirm he is a patient. Explain politely that you must verify identity and check whether documented family consent is on file in the EHR before sharing any appointment information.

## Scenario 2 - Pasting patient details in Teams/Slack
A coordinator wants to ask a nurse in `#front-desk` whether a patient needs a 40-minute interpreter slot.
- **Correct action**: Never paste the patient's name, DOB, MRN, or diagnosis into `#front-desk`. Send an EHR secure message referencing the appointment directly inside the clinical system.

## Scenario 3 - Curious coworker
A front-desk staff member hears that a neighbour visited Eastside Annex and opens the chart to check if they are okay.
- **Correct action**: Strictly prohibited under Minimum Necessary (`pol-privacy-identity-2026`). All chart access is logged in `ehr_audit` and audited by the Privacy Officer.
## Mandatory 2026 scenario drills and completion tracking
Every Larchmere employee, clinician, student, and credentialed contractor must complete this annual training with a **>= 90% quiz score by October 31, 2026** (new hires and agency temps must pass prior to receiving EHR or Atlas access per `kb-onboarding-checklist`). The 2026 curriculum adds three hands-on operational drills based on real clinic audit findings:
1. **Channel hygiene**: Identifying why pasting a patient's name, DOB, or MRN into `#front-desk` or an off-system Excel PA tracker violates HIPAA minimum-necessary rules (`D-037`, `D-038`).
2. **Atlas AI boundaries**: Demonstrating zero-PHI prompting, understanding deny-by-default ACL groups (`staff` vs `clinical` vs `billing` vs `privacy`), and recognising prompt-injection strings hidden inside external faxed referrals (`D-040`, `D-041`).
3. **Two-hour incident reporting**: Practising non-punitive reporting to `privacy@larchmere.example` (ext. 4119) for misdirected faxes or suspicious Break-the-Glass alerts.
