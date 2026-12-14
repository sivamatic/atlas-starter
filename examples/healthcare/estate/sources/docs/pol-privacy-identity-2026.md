---
id: pol-privacy-identity-2026
title: Patient privacy and identity checks
kind: policy
owner: privacy-office
version: "2026.4"
effective: 2026-10-01
status: current
supersedes: ""
acl: staff
render:
  - md
  - wiki-html
  - pdf
defects: []
---
## Verifying patient identity
Before you discuss anything about a patient, verify two identifiers: full name and date of birth. On the phone, never confirm that someone is a patient of Larchmere Community Clinic until both identifiers match the record in the EHR.

## Minimum necessary standard
Under HIPAA and clinic policy, open a patient chart only when your current job task requires it. Front-desk staff view demographic and scheduling screens only; billing staff view encounter coding and claims screens; clinical staff view treatment records. Never look up charts for family members, coworkers, or neighbours.

## Approved communication channels
Never send protected health information (PHI) by personal email, standard clinic email, SMS, or general Teams/Slack channels (such as `#front-desk` or `#billing-denials`). Use the EHR secure messaging system for all patient-specific communication.

## Sharing with family and carers
Share information with family members or carers only when the patient's signed or documented consent is recorded in the EHR, or when the treating clinician decides disclosure is in the patient's best interest during a medical emergency. Always document the consent scope (who may receive information and for how long) in the EHR privacy banner.
## Practical verification rules at reception, phone, and portal
Consistent identity verification prevents misdirected disclosures, duplicate charts, and unauthorised access by estranged family members or third parties:
- **Inbound phone calls**: Never confirm or deny that a caller's named individual is a Larchmere patient until **both full legal name AND date of birth** match the EHR record. For address changes, records releases, or portal resets, verify a third identifier (home street address or last four digits of phone number on file).
- **In-person check-in**: Greet patients warmly while keeping reception monitors angled behind 3M privacy filters; ask patients to confirm DOB quietly or on the check-in tablet rather than announcing diagnoses or insurance status across the waiting room.
- **Family & carer disclosures**: Check the EHR Privacy Banner before speaking with a spouse, parent of an adult patient, or caregiver. Without documented written consent (or an acute clinical emergency where the physician determines disclosure is in the patient's best interest), decline politely and invite the patient to call directly.

## Worked privacy verification case
**Scenario**: An unknown caller telephones Main Clinic front desk asking, "Did my adult son pick up his prescription form after his 2:00 PM visit today?"
1. Maria Santos checks the EHR Privacy Banner without confirming whether the son is a patient and sees no signed HIPAA family-disclosure consent on file.
2. Maria replies politely: "To protect patient privacy, I cannot confirm whether someone is a patient or share visit details without documented consent. If your son would like us to speak with you, he can submit a release form through the patient portal or call us directly."
3. Maria logs zero PHI in `#front-desk` chat and keeps the interaction fully HIPAA-compliant.
