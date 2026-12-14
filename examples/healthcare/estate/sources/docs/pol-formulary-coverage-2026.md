---
id: pol-formulary-coverage-2026
title: 2026 Outpatient Clinic Formulary and Step-Therapy Coverage Guide
kind: policy
owner: pharmacy
version: "2026.3"
effective: 2026-07-01
status: current
supersedes: ""
acl: clinical, pharmacy, prior-auth
render:
  - pdf
defects:
  - D-020
---
## 1. Formulary governance and Pharmacy & Therapeutics Committee
The Larchmere Community Clinic Pharmacy & Therapeutics (P&T) Committee meets quarterly to review drug efficacy, safety alerts, regional payer formulary updates, and 340B contract-pharmacy pricing. Voting members include the Medical Director (Dr. Elena Kowalski), Clinical Pharmacist (Priya Nair, PharmD), Lead Physician (Dr. Ada Okoye), and Practice Nurse Representative (Lin Zhou).

Clinicians should prescribe Tier 1 preferred generics whenever clinically equivalent. When prescribing a Tier 2, Tier 3, or Tier 4 agent, check step-therapy and prior-authorization flags in the EHR order composer before signing so patients do not face unexpected pharmacy rejections.

## 2. Cardiovascular and metabolic formulary matrix
| Drug (Generic) | Class | Canonical Unit | Typical Maintenance Dose | Tier (Cascadia / PacificCare / Medicaid) | PA Required | Step Therapy / Clinical Notes |
|---|---|---|---|---|---|---|
| Metformin ER | Biguanide | mg | 500 mg to 2000 mg daily | T1 / T1 / T1 | No | First-line T2DM; hold if eGFR < 30 |
| Lisinopril | ACE Inhibitor | mg | 10 mg to 40 mg daily | T1 / T1 / T1 | No | Check BMP (K+, Cr) in 2 weeks |
| Amlodipine | CCB | mg | 5 mg to 10 mg daily | T1 / T1 / T1 | No | Monitor for ankle oedema |
| Atorvastatin | Statin | mg | 20 mg to 80 mg daily | T1 / T1 / T1 | No | High-intensity >= 40 mg for ASCVD |
| Metoprolol succinate | Beta-blocker | mg | 25 mg to 200 mg daily | T1 / T1 / T1 | No | Preferred in HFrEF and AFib rate control |
| Empagliflozin | SGLT2i | mg | 10 mg to 25 mg daily | T2 / T2 / T1 | No | Preferred for T2DM + HF or CKD |
| Apixaban | DOAC | mg | 5 mg twice daily | T2 / T2 / T2 | No | Reduce to 2.5 mg BID if >=2: age>=80, wt<=60kg, Cr>=1.5 |
| Semaglutide (Ozempic) | GLP-1 RA | mg | 0.25 mg to 2 mg weekly | T3 / T3 / T3 | Yes | T2DM, HbA1c >= 7.5%, 3m metformin |
| Tirzepatide (Mounjaro) | GIP/GLP-1 | mg | 2.5 mg to 15 mg weekly | T3 / T3 / T3 | Yes | T2DM, HbA1c >= 7.5%, 3m metformin |
| Insulin glargine biosimilar | Basal insulin | units | Weight-based daily | T1 / T2 / T1 | No | High-alert med; verify pen units clearly |

## 3. Endocrine, thyroid, respiratory, and behavioural health matrix
| Drug (Generic) | Class | Canonical Unit | Typical Maintenance Dose | Tier (Cascadia / PacificCare / Medicaid) | PA Required | Step Therapy / Clinical Notes |
|---|---|---|---|---|---|---|
| Levothyroxine | Thyroid hormone | mcg | 25 mcg to 200 mcg daily | T1 / T1 / T1 | No | ALWAYS prescribe in mcg; never convert casually to mg |
| Budesonide-formoterol | ICS/LABA | mcg | 160/4.5 mcg 1-2 puffs BID | T2 / T2 / T1 | No | Preferred SMART asthma therapy |
| Albuterol HFA | SABA | mcg | 90 mcg/actuation 2 puffs PRN | T1 / T1 / T1 | No | Rescue inhaler; track refills for overuse |
| Sertraline | SSRI | mg | 50 mg to 200 mg daily | T1 / T1 / T1 | No | First-line MDD and GAD; review at 4 weeks |
| Escitalopram | SSRI | mg | 10 mg to 20 mg daily | T1 / T1 / T1 | No | Max 20 mg/day due to QTc prolongation |
| Bupropion XL | NDRI | mg | 150 mg to 300 mg daily | T1 / T1 / T1 | No | Contraindicated in seizure disorder or eating disorder |
| Vitamin B12 (cyanocobalamin) | Vitamin | mcg | 1000 mcg daily oral or IM | T1 / T1 / T1 | No | Prescribe in mcg consistently |
| Methotrexate (oral) | DMARD | mg | 7.5 mg to 25 mg WEEKLY | T1 / T1 / T1 | No | HIGH ALERT: weekly dosing ONLY, never daily |
| Adalimumab biosimilar | Anti-TNF biologic | mg | 40 mg SC every 2 weeks | T4 / T4 / T4 | Yes | Prior DMARD trial + negative TB & Hep B |
| Dupilumab | IL-4/13 biologic | mg | 300 mg SC every 2 weeks | T4 / T4 / T4 | Yes | 2 topical steroids failed; specialty pharmacy |

## 4. Safe dosing units and high-alert medication rules
Unit confusion between milligrams (mg) and micrograms (mcg) is a known root cause of 1,000-fold dosing errors. Larchmere enforces three strict prescribing rules:
1. Prescribe levothyroxine, vitamin B12, fentanyl patches, and inhaled corticosteroids exclusively in **micrograms (mcg)** — never mix `0.05 mg` and `50 mcg` in clinical notes or spreadsheets.
2. Never use trailing zeros (`5.0 mg` must be written `5 mg`) and always use a leading zero (`0.5 mg`, never `.5 mg`).
3. Never use Joint Commission Do-Not-Use abbreviations (`U` -> write `units`; `QD` -> write `once daily`; `MS` -> write `morphine sulfate` or `magnesium sulfate` in full).

## 5. 340B contract pharmacy and uninsured patient access
Larchmere Community Clinic participates in the federal 340B Drug Pricing Program through our contract pharmacy partner, Evergreen Community Pharmacy (located two blocks from Main Clinic). Uninsured patients enrolled in the Sliding-Fee Discount Program (Bands A through D) pay a flat $4 dispensing fee for Tier 1 generics and receive manufacturer Patient Assistance Program (PAP) navigation for insulin and inhalers through the clinical pharmacist.

## 6. Therapeutic interchange and drug shortage protocol
When a regional drug shortage affects a Tier 1 agent (for example, amoxicillin suspension or injectable glucagon), the clinical pharmacist issues a P&T Shortage Alert specifying the approved therapeutic substitute and updates EHR preference lists within 24 hours. Staff must never substitute medications outside an approved P&T protocol without a new clinician order.
