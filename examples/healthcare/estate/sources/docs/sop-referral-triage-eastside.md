---
id: sop-referral-triage-eastside
title: Eastside Annex specialist referral intake and triage SOP
kind: sop
owner: prior-auth
version: "2026.1-eastside"
effective: 2026-07-10
status: current
supersedes: ""
acl: staff, clinical, prior-auth
render:
  - wiki-html
defects:
  - D-014
---
## Intake channels
Eastside Annex processes outbound referrals created in the EHR and inbound specialist consult reports arriving through the legacy annex fax line (206-555-0177) or Direct Secure Messaging (`referrals@larchmere.example`).

## Urgency SLAs
| Urgency | Examples | Processing SLA | Escalation |
|---|---|---|---|
| STAT | Suspected DVT, acute vision loss, unstable angina | Same day (< 4 hours) | Direct physician-to-physician call or ED redirect |
| Urgent | New cancer workup, abnormal stress test, uncontrolled arrhythmia | Within 72 hours | Notify prior-auth coordinator and site lead |
| Routine | Chronic osteoarthritis, routine dermatology, stable GERD | Within 10 business days | Standard EHR referral work queue |

## Closing the referral loop
A referral is not complete when faxed. Coordinators confirm specialist appointment scheduling within 14 days for routine referrals and 5 days for urgent referrals, and verify that the specialist's consultation note is scanned and routed back to the ordering clinician's inbox.
## Eastside Annex local queue routing (Near-duplicate fork `D-014`)
Eastside Annex coordinators follow the same closed-loop `REF-YYYY-NNNN` tracking standards as Main Clinic, with two site-specific handoff notes: urgent cardiology referrals route preferentially to Harborview Cardiology Associates via Direct Secure Messaging (`cardiology@harborview.example`), and low-DPI thermal faxes arriving on the Eastside Annex queue are flagged `RESCAN_REQUIRED` by 14:00 Pacific each weekday so Carlos Mendez can request clean digital PDFs before clinic close.

*Governance note (`D-014`)*: This page is a near-duplicate local fork of `sop-referral-triage` maintained by Eastside Annex reception. During Atlas KB curation, site-specific contact lines should be merged into a single authoritative `sop-referral-triage` document and this duplicate archived so retrieval does not split relevance across near-identical chunks.
