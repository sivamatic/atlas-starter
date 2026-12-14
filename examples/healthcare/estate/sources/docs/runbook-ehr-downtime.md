---
id: runbook-ehr-downtime
title: Runbook - Unplanned EHR downtime and clinical continuity
kind: runbook
owner: it-ops
version: "2026.2"
effective: 2026-07-01
status: current
supersedes: ""
acl: staff, clinical, admin
render:
  - md
  - pdf
defects: []
---
## Declaring downtime
If the EHR (`ehr.larchmere.example`) is unavailable for > 10 minutes during clinic hours, EHR Analyst Samir Haddad and Medical Director Dr. Elena Kowalski declare Code Grey (EHR Downtime) via the all-site overhead page and `#ehr-support` channel.

## Clinic workflow during downtime
- **Front desk**: Print or open the encrypted read-only 7:00 AM daily schedule backup from the Downtime Binder workstation. Verify patient two identifiers on paper Downtime Registration Forms.
- **Clinical**: Document visits on numbered Paper Downtime Encounter Sheets. Place urgent lab orders in **Red Downtime Folders** and phone critical orders directly to NorthSound Diagnostics Lab (206-555-0181).
- **Recovery and back-entry SLA**: Once the EHR returns online, all paper encounter notes, orders, and check-ins must be entered and reconciled within **24 hours**, and paper sheets scanned into the chart before shredding.
## Planned vs unplanned downtime execution
Each clinic site maintains an encrypted 07:00 Pacific daily downtime schedule binder locked in the nurse manager's cabinet plus pre-numbered paper Downtime Encounter Packets (intake sheet, vital signs log, paper lab requisition, and written prescription pad).
- **During downtime**: Verify patient identity with two identifiers (full legal name + DOB), record vitals and clinical assessments on paper packets, and telephone urgent lab orders directly to NorthSound Diagnostics Lab (`206-555-0160`). Never store temporary patient lists on personal phones or unencrypted USB drives.
- **Recovery & back-entry**: Within 24 hours of EHR restoration, rooming MAs and clinicians transcribe paper encounters into the EHR, scan signed paper consents into Document Management, and place all paper scratch sheets into locked cross-cut shred bins.
