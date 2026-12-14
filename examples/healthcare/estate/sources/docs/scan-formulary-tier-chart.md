---
id: scan-formulary-tier-chart
title: 2026 Payer Formulary Tier and Copay Reference Chart (scanned image table)
kind: form-guide
owner: pharmacy
version: "2026.2"
effective: 2026-07-01
status: current
supersedes: ""
acl: clinical, pharmacy, prior-auth
render:
  - pdf-scan
defects:
  - D-048
---
## 2026 Outpatient Formulary Tier and Copay Summary
This quick-reference chart summarises outpatient prescription tiers across Larchmere Community Clinic's three primary payers. Because this sheet was distributed as a faxed raster image from the regional PBM consortium, text-only PDF parsers miss the tier table unless OCR or structured re-entry is used.

## Tier and copay matrix (30-day retail supply)
| Tier | Category | Cascadia Health | PacificCare Commercial | Rainier Medicaid | Prior Auth / Step Therapy |
|---|---|---|---|---|---|
| Tier 1 | Preferred Generic (metformin, lisinopril, atorvastatin, levothyroxine) | $5 copay | $10 copay | $0 copay | None |
| Tier 2 | Preferred Brand (empagliflozin, apixaban, budesonide-formoterol) | $35 copay | $40 copay | $0 copay | Step therapy on select agents |
| Tier 3 | Non-Preferred Brand (semaglutide, dulaglutide, tirzepatide) | $75 copay | $85 copay | $0 copay (with PA) | Prior Auth required (HbA1c >= 7.5%, 3m metformin) |
| Tier 4 | Specialty / Biologic (adalimumab biosimilars, dupilumab) | 20% coinsurance (max $250) | 25% coinsurance (max $300) | $0 copay (with PA) | Mandatory PA + specialty pharmacy routing |

## Pharmacy support notes
90-day mail-order fills are available for Tier 1 and Tier 2 maintenance medications at 2x the 30-day copay for commercial plans. For uninsured patients on the Sliding-Fee Discount Program (Band A-D), Larchmere's 340B contract pharmacy fills Tier 1 generics at $4 per 30-day supply.

## Page 2 — Therapeutic Class Preferred Agents and Step-Therapy Matrix
| Therapeutic Class | Preferred Tier 1 / Tier 2 Agents | Non-Preferred / PA Required | Required Step-Therapy Trial |
|---|---|---|---|
| Antihypertensives (ACEi/ARB) | Lisinopril, Losartan, Amlodipine, HCTZ | Azilsartan, Sacubitril-valsartan (HFrEF exception) | 1 preferred generic for >= 30 days |
| Dyslipidaemia (Statins/PCSK9) | Atorvastatin, Rosuvastatin, Ezetimibe | Evolocumab, Alirocumab, Inclisiran | High-intensity statin + ezetimibe x 12 weeks |
| Type 2 Diabetes (Non-Insulin) | Metformin ER, Glipizide, Empagliflozin (Tier 2) | Semaglutide, Dulaglutide, Tirzepatide (Tier 3) | Metformin >= 1500 mg x 3 months + HbA1c >= 7.5% (90d) |
| Asthma / COPD Inhalers | Albuterol HFA, Budesonide-formoterol (Tier 2) | Fluticasone-umeclidinium-vilanterol (Tier 3) | Dual ICS/LABA therapy x 90 days |
| Anticoagulation (DOACs) | Apixaban (Tier 2), Rivaroxaban (Tier 2), Warfarin | Dabigatran, Edoxaban | Documented intolerance to preferred DOAC |
| Thyroid Replacement | Levothyroxine (canonical unit: mcg only) | Brand Synthroid / Tirosint | Documented TSH instability on 2 generic lots |
| Immunology / Biologics | Methotrexate (WEEKLY ONLY), Hydroxychloroquine | Adalimumab biosimilars, Dupilumab (Tier 4) | Conventional DMARD x 12 weeks + TB/HepB screen |

## Page 3 — Quantity Limits, 340B Contract Pharmacy, and Exception Appeals
### Standard Quantity Limits (30-Day Retail)
- GLP-1 Receptor Agonists: 1 pen/box (28-day supply) per 28 days; dose escalations require updated prescription, not a new PA during active 12-month authorization.
- Short-Acting Beta Agonists (Albuterol HFA): maximum 2 inhalers per 30 days; refills exceeding 2 inhalers/month trigger clinical pharmacist asthma-control review.
- Controlled Substances (Schedule II-IV): strictly limited to 30-day supply with mandatory state PDMP review prior to every refill (`sop-controlled-substance-refills`).

### 340B Safety-Net Prescribing Guidance
Larchmere Community Clinic participates in the federal 340B Drug Pricing Program for eligible patients seen at Main Clinic, Eastside Annex, and Harborview Satellite. Uninsured Sliding-Fee patients receive Tier 1 generics for $4 (30-day) or $10 (90-day) and preferred insulins (glargine biosimilar, lispro) at discounted 340B pass-through pricing. Contact Priya Nair, PharmD (`pharmacy@larchmere.example`, ext. 4140) for urgent formulary exceptions or patient-assistance foundation applications.
