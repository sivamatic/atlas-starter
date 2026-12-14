---
id: sop-vaccine-cold-chain
title: SOP - Vaccine refrigerator cold-chain monitoring and excursion response
kind: sop
owner: clinical-governance
version: "2026.1"
effective: 2026-03-15
status: current
supersedes: ""
acl: clinical, pharmacy
render:
  - md
  - wiki-html
defects: []
---
## Storage temperature range
All refrigerated vaccines (influenza, Tdap, HPV, Hepatitis B, Shingrix) must be maintained strictly between **2.0 C and 8.0 C** (36 F to 46 F) in purpose-built pharmaceutical refrigerators equipped with calibrated Digital Data Loggers (DDLs).

## Twice-daily logging
The designated site practice nurse checks and records current, minimum, and maximum DDL temperatures twice daily at **08:00 AM and 04:00 PM Pacific time** in the EHR Cold-Chain Log.

## Excursion response
If the temperature falls below 2.0 C or exceeds 8.0 C:
1. Do NOT discard vaccines immediately and do NOT administer them.
2. Label affected stock **"DO NOT USE — QUARANTINED"** and move to a functioning backup unit at 2-8 C.
3. Download the DDL CSV file, notify Clinical Pharmacist Priya Nair within 1 hour, and contact vaccine manufacturers for stability determinations before returning any vial to active inventory.
## Daily Digital Data Logger (DDL) monitoring and excursion response
Vaccines stored at Main Clinic, Eastside Annex, and Harborview Satellite represent high-value clinical inventory governed by CDC Vaccine Storage & Handling and state VFC rules:
- **Twice-daily DDL checks**: Practice nurses (`lin`) inspect and log calibrated Digital Data Logger minimum, maximum, and current temperatures at **08:00 and 16:00 Pacific** every clinic day (refrigerator target **2.0 to 8.0 C**; freezer **-50 to -15 C**).
- **Excursion protocol**: If any reading falls outside `2.0–8.0 C`, immediately label affected stock **"DO NOT USE — QUARANTINE"**, keep the unit door closed (or transfer to a validated backup unit if power failed), download the continuous DDL CSV log, and notify Clinical Pharmacist Priya Nair (`pharmacy@larchmere.example`) within 30 minutes to obtain manufacturer stability determinations before discarding or administering any dose.
