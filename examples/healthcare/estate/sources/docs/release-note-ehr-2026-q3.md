---
id: release-note-ehr-2026-q3
title: EHR v2026.3 Q3 Release Notes - Prior Auth Queue and Audit Logging
kind: release-note
owner: it-ops
version: "2026.3"
effective: 2026-08-25
status: current
supersedes: ""
acl: staff, clinical, billing, admin
render:
  - md
  - wiki-html
defects: []
---
## Key changes in EHR v2026.3 (deployed 2026-08-25)
1. **Unified Prior Authorization Work Queue**: Consolidates imaging, specialty pharmacy, and DME authorizations across all three sites with canonical ID format `PA-YYYY-NNNN` and automated 5-business-day ageing alerts.
2. **Patient Portal 3-Day Auto-Release Timer**: Normal clinician-reviewed lab results now automatically queue for portal release 3 business days after clinician sign-off (`pol-lab-results-2026`). Abnormal results remain held until clinician phone outreach is documented.
3. **Audit Log Timestamp Format**: Backend `ehr_audit` JSONL events now emit UTC timestamps (`YYYY-MM-DDTHH:MM:SSZ`), while clinic UI screens continue displaying Pacific time (`America/Los_Angeles`). Investigators comparing audit logs to shift rotas must convert timezones explicitly.
4. **Known issue (resolved 2026-09-05)**: `NURSE_FLOAT_HARBORVIEW` role location mapping was patched following the Q3 Break-the-Glass alert spike (`postmortem-ehr-btg-incident-2026`).
## Operational changes by clinic role
- **Front Desk & Patient Access (`staff`)**: Automated 07:00 Pacific 270/271 eligibility sweeps now surface lapsed Rainier Medicaid members directly in the pre-visit exception tab with a one-click provisional Band A Sliding-Fee bridge flag.
- **Clinical & Pharmacy (`clinical`, `pharmacy`)**: Ordering a GLP-1 receptor agonist automatically checks whether an HbA1c (`CPT 83036`) was resulted within the last 90 calendar days and prompts a nurse standing order if stale. Levothyroxine order entry now locks strictly to micrograms (`mcg`) to eliminate `mg`/`mcg` unit confusion.
- **Privacy & Admin (`privacy`, `admin`)**: All EHR access audit logs and Break-the-Glass events emit explicit UTC timestamps (`Z`) and stream directly to Larchmere's 6-year immutable retention vault.
