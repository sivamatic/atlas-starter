---
id: sop-clinical-abbreviations
title: Clinical abbreviations and Joint Commission Do-Not-Use list
kind: sop
owner: clinical-governance
version: "2026.1"
effective: 2026-04-01
status: current
supersedes: ""
acl: clinical, pharmacy
render:
  - wiki-html
  - pdf
defects:
  - D-044
---
## Prohibited Do-Not-Use abbreviations
To prevent fatal medication errors, Larchmere strictly bans the following abbreviations in orders, clinical notes, and faxes:
- **U / u** (mistaken for 0 or 4) -> write **units**
- **QD / q.d.** (mistaken for QID) -> write **once daily**
- **QOD / q.o.d.** (mistaken for QD or QID) -> write **every other day**
- **MS / MSO4 / MgSO4** (morphine sulfate vs magnesium sulfate vs multiple sclerosis) -> write drug or diagnosis in full
- **Trailing zero (5.0 mg)** -> write **5 mg**; **Lack of leading zero (.5 mg)** -> write **0.5 mg**

## Common legacy shorthand seen in historical charts and faxes
Staff and ingest pipelines frequently encounter legacy shorthand in external faxes and huddle notes: `SOB` (shortness of breath), `NPO` (nothing by mouth), `PRN` (as needed), `BID` (twice daily), `HPI` (history of present illness), `EOB` (explanation of benefits), `COB` (coordination of benefits), `ABN` (Advance Beneficiary Notice), `HTN` (hypertension), `T2DM` (Type 2 Diabetes Mellitus), `CHF` (congestive heart failure), `AFib` (atrial fibrillation). Expand acronyms in patient-facing messages and curated KB summaries.
## Enforcement in EHR templates, spreadsheets, and faxes
Banned Joint Commission "Do Not Use" abbreviations (`QD`, `QOD`, `QHS`, `U`, `IU`, `MS`, `MSO4`, trailing zeros like `5.0 mg`, and naked decimals like `.5 mg`) remain a leading cause of 10-fold medication dosing errors during care transitions and fax OCR ingestion (`D-044`).
- **Mandatory substitutions**: Write `once daily` (never `QD`), `at bedtime` (never `QHS`), `units` (never `U`), `morphine sulfate` (never `MS`), `5 mg` (never `5.0 mg`), and `0.5 mg` (never `.5 mg`).
- **Pharmacy & ETL audit**: Priya Nair, PharmD audits clinic formulary workbooks and standing-order templates quarterly; any row carrying `QD` or `QHS` (such as legacy entries in `sheet-formulary-dosing-matrix`) is flagged for source correction and never reproduced in patient-facing discharge instructions.
