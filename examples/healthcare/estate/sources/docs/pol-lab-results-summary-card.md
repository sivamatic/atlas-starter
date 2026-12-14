---
id: pol-lab-results-summary-card
title: Quick reference card - abnormal lab escalation steps
kind: kb
owner: clinical-governance
version: "2026.1"
effective: 2026-10-14
status: current
supersedes: ""
acl: staff
render:
  - pdf
  - docx
defects:
  - D-034
---
## Purpose
One-page clinical station reference for practice nurses and physicians handling abnormal and critical lab results. (Note: exported from clinical-governance share with default wiki permissions.)

## Escalation timeline
- Normal result: clinician signs off -> portal release within 3 business days.
- Abnormal non-critical: clinician calls patient before portal release; if unreachable in 2 days, nurse sends secure message.
- Critical value (K+ >= 6.0, Hgb < 7.0, INR >= 5.0, Troponin positive): immediate physician page and same-day outreach; if unreachable after 2 hours, initiate wellness check per emergency protocol.

## Documentation shortcut
Use EHR dot-phrase `.ABNLOUTREACH` to record date, time, two-identifier verification, and clinical disposition.
## Quick-reference clinician checklist for abnormal results
When NorthSound Diagnostics Lab posts an out-of-range value to the EHR In-Basket, the ordering clinician (or covering cross-coverage physician during PTO) follows a three-step clinical workflow:
1. **Critical panic values** (e.g., K+ > 6.2 or < 2.8, INR > 5.0, glucose < 45 or > 450, Hgb < 7.0): NorthSound telephones the on-call physician within 30 minutes; clinician contacts the patient immediately for ED evaluation or urgent medication hold.
2. **Non-critical abnormal values** (e.g., new HbA1c >= 7.5%, elevated TSH, positive STI screen, suspicious imaging): Clinician or practice nurse (Lin Zhou) calls the patient after two-identifier verification to explain the result and treatment plan **before** releasing the report to the portal.
3. **Unreachable patients**: Log three documented phone attempts across two different days plus a secure portal message or certified letter for high-risk findings.

*Compliance note (`D-034`)*: This clinical summary card is mislabelled `acl: staff` on the wiki and should be restricted to `clinical` staff only.
