---
id: pol-breach-notification-2026
title: HIPAA Breach Notification and Risk Assessment Policy (2026)
kind: policy
owner: privacy-office
version: "2026.2"
effective: 2026-08-01
status: current
supersedes: ""
acl: privacy, admin
render:
  - md
  - pdf
defects: []
---
## Presumption of breach and 4-factor risk assessment
Any impermissible acquisition, access, use, or disclosure of unsecured PHI is presumed to be a reportable breach unless Larchmere demonstrates a low probability that PHI was compromised using the mandatory HIPAA 4-factor assessment:
1. Nature and extent of the PHI involved (sensitivity, clinical detail, identifiers).
2. The unauthorised person who used the PHI or to whom disclosure was made.
3. Whether the PHI was actually acquired or viewed.
4. The extent to which the risk to the PHI has been mitigated (for example, signed confidentiality assurance and verified deletion).

## Statutory notification timelines
- **Affected individuals**: Written notice by first-class mail (or email if elected) without unreasonable delay and no later than **60 calendar days** from discovery.
- **HHS Office for Civil Rights (OCR)**:
  - Breaches affecting **< 500 individuals**: logged and submitted annually to HHS OCR within 60 days after the end of the calendar year.
  - Breaches affecting **>= 500 individuals**: reported to HHS OCR and prominent regional media within **60 calendar days** of discovery.
- **Business Associates**: Under Larchmere's standard BAA (`scan-signed-baa-labcorp-example`), vendors must notify Larchmere within **5 business days** of discovery.
## Incident triage, 4-factor risk assessment, and statutory clocks
Every suspected privacy or security incident—misdirected fax, lost unencrypted media, accidental PHI in Slack/email, or unauthorised chart snooping—must be reported to Hannah Osei (`privacy@larchmere.example`, ext. 4119) within **2 hours** of discovery. The statutory 60-day clock begins on the first day the incident is known (or by exercising reasonable diligence would have been known) to any Larchmere workforce member.

1. **Containment (Hours 0–2)**: Delete unauthorised chat posts, recall/revoke misdirected shares, lock compromised credentials, and request written destruction attestations from unintended HIPAA-covered recipients.
2. **4-Factor Risk Assessment (Days 1–5)**: Evaluate (a) nature/extent of PHI, (b) unauthorised recipient, (c) whether PHI was actually acquired/viewed, and (d) extent of mitigation.
3. **Statutory Notifications**: Notify affected patients in writing without unreasonable delay and **<= 60 calendar days**; notify HHS OCR within **60 days** (+ local media) if >= 500 individuals are affected, or in the annual HHS OCR log within 60 days after year-end if < 500 individuals are affected. Business Associates (such as NorthSound Diagnostics Lab) must notify Larchmere within **5 business days**.

## Worked breach assessment case
**Scenario**: A coordinator accidentally emails a 2-patient prior-auth summary (containing names, DOBs, and CPT 72148 codes) to an unintended external personal email address (`@patient.example`) and reports it to Hannah Osei 45 minutes later.
1. Because the recipient is an unaffiliated member of the public (not a HIPAA-covered entity) and email gateway logs confirm delivery without recall, the 4-factor assessment cannot establish a low probability of compromise.
2. Hannah classifies the event as a reportable < 500-individual breach, mails plain-language written notifications to both affected patients within 14 calendar days (well inside the 60-day federal deadline), logs the incident for Larchmere's annual HHS OCR submission, and conducts Tier 1/Tier 2 coaching.
