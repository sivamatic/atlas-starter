---
id: sop-high-alert-medications
title: SOP - High-alert outpatient medications independent double-check
kind: sop
owner: pharmacy
version: "2026.2"
effective: 2026-07-15
status: current
supersedes: ""
acl: clinical, pharmacy
render:
  - md
  - pdf
defects: []
---
## High-alert medication list
Larchmere designates five outpatient medication classes as High-Alert due to narrow therapeutic windows:
1. **Insulins** (glargine, lispro, NPH) — always write **units** in full; verify pen concentration (U-100 vs U-200).
2. **Oral anticoagulants** (warfarin, apixaban, rivaroxaban) — confirm renal function (eGFR/CrCl), weight, and bleeding history before renewal.
3. **Oral methotrexate** for non-oncologic autoimmune disease — **WEEKLY dosing only**; EHR order composer blocks daily frequency unless oncology override is entered.
4. **Levothyroxine** — always prescribe in **micrograms (mcg)**; never mix mg and mcg.
5. **Opioid analgesics & benzodiazepines** — mandatory PDMP check and co-prescribe naloxone for >= 50 MME/day or concurrent benzodiazepine use.

## Independent double-check
For in-clinic administration of insulin or injectable biologics, two licensed clinical staff (e.g. practice nurse + pharmacist or physician) verify patient two identifiers, drug, dose, unit, route, and expiry before administration.
## Canonical units, independent double-checks, and look-alike safeguards
ISMP high-alert outpatient medications—including insulin, anticoagulants (warfarin, apixaban), oral methotrexate, fentanyl transdermal patches, and narrow-therapeutic-index thyroid replacement (levothyroxine)—require enhanced pharmacy and nursing safeguards at Larchmere:
- **Strict unit locking**: Levothyroxine and fentanyl transdermal patches must always be prescribed, displayed, and counselled in **micrograms (`mcg` / `mcg/hr`)** only—never converted to decimal milligrams (`0.05 mg` or `0.025 mg/hr`) in clinical notes or spreadsheets (`D-023`).
- **Oral methotrexate weekly guard**: For non-oncologic rheumatoid/psoriatic indications, EHR order entry enforces **WEEKLY ONLY** dosing with a mandatory specific day-of-week patient instruction (e.g., "Take every Tuesday") and hard-stop alerts against accidental daily refills.
- **Patient teach-back**: Practice nurses (`lin`) and Clinical Pharmacist (`priya_nair`) document teach-back confirmation before initiating any new insulin pen, DOAC, or weekly methotrexate regimen.
