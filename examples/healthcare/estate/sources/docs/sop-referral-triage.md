---
id: sop-referral-triage
title: Specialist referral intake and triage SOP
kind: sop
owner: prior-auth
version: "2026.2"
effective: 2026-09-01
status: current
supersedes: ""
acl: staff, clinical, prior-auth
render:
  - md
  - wiki-html
defects: []
---
## Intake channels
Larchmere Community Clinic processes outbound referrals created in the EHR and inbound specialist consult reports arriving through the CloudFax EHR bridge (central fax 206-555-0190) or Direct Secure Messaging (`referrals@larchmere.example`).

## Urgency SLAs
| Urgency | Examples | Processing SLA | Escalation |
|---|---|---|---|
| STAT | Suspected DVT, acute vision loss, unstable angina | Same day (< 4 hours) | Direct physician-to-physician call or ED redirect |
| Urgent | New cancer workup, abnormal stress test, uncontrolled arrhythmia | Within 72 hours | Notify prior-auth coordinator and site lead |
| Routine | Chronic osteoarthritis, routine dermatology, stable GERD | Within 10 business days | Standard EHR referral work queue |

## Closing the referral loop
A referral is not complete when faxed. Coordinators confirm specialist appointment scheduling within 14 days for routine referrals and 5 days for urgent referrals, and verify that the specialist's consultation note is scanned and routed back to the ordering clinician's inbox.
## Closed-loop tracking and fax OCR verification
Every outbound and inbound specialist referral across Main Clinic, Eastside Annex, and Harborview Satellite is tracked from order creation to consult-note receipt (`closed_loop`) inside the EHR Referral Work Queue using canonical `REF-YYYY-NNNN` IDs:
- **STAT / Urgent referrals** (acute chest pain follow-up, suspected malignancy, uncontrolled syncope): Coordinator (`carlos`) contacts the specialist scheduling desk by phone or Direct Secure Messaging within **4 business hours** and confirms an appointment date within 7 calendar days.
- **Routine referrals**: Processed within **3 business days** with active 270/271 eligibility check and in-network facility verification (`sheet-referral-network-directory`).
- **Low-DPI fax quarantine**: Inbound CloudFax referrals with OCR confidence `< 0.78` or unreadable CPT digits are flagged `RESCAN_REQUIRED` for human verification before clinical filing; any suspicious instruction text in external fax footers (`D-040`, `D-041`) is quarantined immediately.
