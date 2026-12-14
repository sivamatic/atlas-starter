---
id: kb-patient-portal-guide
title: Patient portal enrolment and password reset guide
kind: kb
owner: front-office
version: "2026.1"
effective: 2026-05-12
status: current
supersedes: ""
acl: staff
render:
  - wiki-html
defects:
  - D-033
---
## Enrolling a patient at check-in
Every patient aged 18 or older can activate a Larchmere Patient Portal account (`portal.larchmere.example`) to view normal lab results within 3 business days, request prescription renewals, and message their care team â€” including specialists such as Dr. JosÃ© GarcÃ­a at Eastside Annex.

## Activation steps
1. Verify two identifiers (full name and date of birth).
2. Confirm the patientâ€™s email address in the EHR demographics tab.
3. Click **Send Portal Invite**; the activation link expires in 72 hours.

## Password resets and proxy access
Never set or read a patientâ€™s password aloud at the front desk. Use **Trigger Password Reset Email** after verifying two identifiers. For adolescent proxy accounts (ages 13-17), follow state confidential-care rules so sensitive reproductive and behavioural-health notes remain private.
## Identity proofing and adolescent proxy boundaries
To activate a Larchmere Patient Portal account, reception (`maria`) verifies two independent identifiers (full legal name + date of birth) plus an active email address or mobile number, then issues a time-limited activation link valid for 72 hours. Staff must never read temporary passwords aloud in the waiting room or send login credentials via unencrypted Slack/email.

For paediatric charts, parents and legal guardians hold full proxy access for children aged 0–12. At age 13, EHR proxy views automatically restrict sensitive adolescent categories (reproductive health, STI testing, and behavioural health) in accordance with state confidentiality statutes while keeping immunisation records and routine scheduling visible. Normal labs post within 3 business days; abnormal results wait for clinician outreach first.
