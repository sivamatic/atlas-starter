---
id: sop-pediatric-antipyretic
title: Paediatric fever antipyretic nurse reference
kind: sop
owner: clinical-governance
version: "2025.3"
effective: 2025-10-15
status: current
supersedes: ""
acl: clinical, pharmacy
render:
  - wiki-html
defects:
  - D-024
---
## Scope and safety notice
This Standard Operating Procedure (SOP) applies strictly to licensed clinicians, clinical pharmacists, and registered triage nurses (`acl: clinical, pharmacy`) working across Larchmere Community Clinic's Main Clinic, Eastside Annex, and Harborview Satellite. Non-clinical staff (front desk, billing, prior-authorization coordinators) and automated AI assistants must **never** calculate, confirm, or recommend medication doses for patients or callers. All patient-specific dosing calls must be warm-transferred to the registered nurse triage line or routed to the on-call physician.

## Red-flag exclusions requiring immediate escalation
Before discussing home comfort measures or antipyretics, triage nurses must screen for red flags:
- **Infants under 28 days old** with rectal temperature >= 100.4 F (38.0 C): immediate Emergency Department (ED) referral; do **not** advise home antipyretics, as fever masking delays neonatal sepsis evaluation.
- **Infants 28 to 90 days old** with temperature >= 100.4 F (38.0 C): same-day in-person physician evaluation or ED referral if ill-appearing, lethargic, or feeding poorly.
- **Any child** with stiff neck, petechial or non-blanching rash, respiratory distress (retractions, stridor, grunting), inconsolable crying, or signs of dehydration (no wet diapers for > 8 hours): immediate ED referral or 911.

## Acetaminophen and ibuprofen reference rules
All weight-based calculations in Larchmere's EHR use **kilograms (kg)** exclusively. When a parent reports a child's weight by phone, the nurse must explicitly ask whether the number is in pounds (`lbs`) or kilograms (`kg`), convert `lbs / 2.2` when needed, and verify the child's most recent documented clinic weight in the EHR before counselling.

- **Acetaminophen (oral suspension 160 mg / 5 mL = 32 mg/mL)**:
  - Standard therapeutic range: **10 to 15 mg/kg per dose** every 4 to 6 hours as needed.
  - Maximum frequency: **5 doses in 24 hours** (never exceed 75 mg/kg/day or 4,000 mg/day adult ceiling).
  - *Unit-mixing hazard (D-024)*: Legacy laminated exam-room wall charts list weights in `lbs` alongside rounded household teaspoon measurements, whereas the EHR calculates in `kg` and exact `mL` via oral syringe. Legacy wall charts are scheduled for removal; nurses must always calculate in `kg` and counsel parents to use a marked oral syringe rather than kitchen spoons.
- **Ibuprofen (oral suspension 100 mg / 5 mL = 20 mg/mL)**:
  - Permitted **only for children >= 6 months old** who are well-hydrated.
  - Standard dose: **10 mg/kg per dose** every 6 to 8 hours with food (maximum 40 mg/kg/day).
  - Avoid in children with persistent vomiting, dehydration, known renal impairment, or active varicella.
- **Aspirin**: **Never** recommend aspirin or aspirin-containing products for paediatric fever due to the risk of Reye syndrome.

## Worked clinical triage case
**Scenario**: A parent calls the Harborview nurse triage line for a 14-month-old child with an axillary temperature of 101.8 F (38.8 C), mild rhinorrhoea, normal hydration (5 wet diapers today), and playful alertness. The parent states the child weighs "22".
1. **Verify unit and chart weight**: Nurse Lin confirms the parent means **22 lbs** and checks the EHR well-child visit from two weeks prior, which records **10.0 kg (22.0 lbs)**.
2. **Calculate safe acetaminophen range**: `10.0 kg x 10 mg/kg = 100 mg` (minimum) to `10.0 kg x 15 mg/kg = 150 mg` (maximum).
3. **Convert to volume (160 mg / 5 mL = 32 mg/mL)**: `128 mg / 32 mg/mL = 4.0 mL` (which equals **12.8 mg/kg**, safely inside the 10–15 mg/kg window; note that giving a full 5 mL teaspoon would deliver 160 mg = 16.0 mg/kg, exceeding the 15 mg/kg single-dose maximum).
4. **Counsel and document**: Nurse Lin instructs the parent to measure **4.0 mL** with an oral dosing syringe every 4–6 hours as needed (max 5 doses/24h), reviews ED return precautions, and documents the kg-based calculation in the EHR telephone encounter.
