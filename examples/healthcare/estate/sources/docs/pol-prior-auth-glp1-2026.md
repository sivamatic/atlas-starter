---
id: pol-prior-auth-glp1-2026
title: Prior authorization criteria - GLP-1 receptor agonists (2026)
kind: policy
owner: pharmacy
version: "2026.2"
effective: 2026-06-01
status: current
supersedes: pol-prior-auth-glp1-2025
acl: clinical, prior-auth, pharmacy
render:
  - md
  - pdf
defects: []
---
## Covered indications
Effective June 1, 2026, Larchmere Community Clinic's standard clinical documentation packet for GLP-1 receptor agonists (semaglutide, dulaglutide, tirzepatide) covers Type 2 Diabetes Mellitus (ICD-10 E11.x) across Cascadia Health, PacificCare Commercial, and Rainier Medicaid.

## Required step therapy and lab thresholds
To pass first-pass prior authorization review, attach EHR documentation showing all three criteria:
1. Confirmed Type 2 Diabetes diagnosis with a recent HbA1c >= 7.5% drawn within the last 90 days.
2. Documented trial of metformin (minimum 1,500 mg daily, or maximum tolerated dose) for at least 3 months, OR documented contraindication (eGFR < 30 mL/min/1.73m2, lactic acidosis history, or severe GI intolerance).
3. Baseline BMI and renal panel recorded in the ordering encounter note.

## Renewal criteria
Initial authorization is granted for 12 months. For renewal, document either an HbA1c reduction of at least 0.5 percentage points from baseline or maintenance of HbA1c < 7.0% alongside medication adherence.

## Weight-loss-only requests
Requests solely for weight management (ICD-10 E66.x without Type 2 Diabetes or established cardiovascular disease) are excluded under Rainier Medicaid and require a separate employer-rider benefit check for commercial plans before submitting a PA.
## Aligned 2026 regional payer criteria and pharmacist review
Effective June 1, 2026, Cascadia Health Plan, PacificCare Commercial, and Rainier Medicaid harmonised their Type 2 Diabetes prior-authorization criteria for GLP-1 receptor agonists (`semaglutide`, `dulaglutide`, `tirzepatide`), superseding the stricter 2025 dual-agent rule (`pol-prior-auth-glp1-2025`):
- **Mandatory clinical criteria**: (1) Confirmed Type 2 Diabetes (`ICD-10 E11.x`), (2) dated **HbA1c >= 7.5% drawn within the last 90 calendar days**, and (3) **at least 3 months of metformin >= 1,500 mg daily** (or maximum tolerated dose, or documented medical contraindication such as `eGFR < 30 mL/min/1.73m2`, lactic acidosis, or severe GI intolerance).
- **Authorization duration & renewal**: Initial approval runs **12 months**. Renewal requires a documented **>= 0.5% HbA1c reduction** from baseline OR maintenance of HbA1c `< 7.0%`, plus ongoing adherence.
- **Weight-loss exclusion check**: Commercial plans and Rainier Medicaid separate Type 2 Diabetes (`Ozempic`/`Mounjaro`) from standalone obesity indications (`Wegovy`/`Zepbound`); coordinators must verify benefit coverage before submitting to avoid automatic non-covered denials.

## Worked GLP-1 prior-auth case
**Scenario**: Dr. Ada Okoye prescribes semaglutide (`Ozempic`) for an Eastside Annex patient with Type 2 Diabetes (`E11.65`) whose most recent HbA1c was `8.1%` drawn 105 days ago and who has taken metformin ER 1,500 mg daily for 6 months.
1. Priya Nair, PharmD and Carlos Mendez review the order before submission and spot that the HbA1c is **105 days old**—exceeding the strict **90-day** payer lookback window.
2. Using `sop-diabetes-a1c-standing-order`, Nurse Lin Zhou pends a fresh HbA1c (`CPT 83036`), which returns `8.2%` three days later.
3. Carlos submits the fresh lab, 6-month metformin fill history, and signed encounter note via CoverMyMeds; Cascadia Health approves a 12-month authorization on Day 2.
