---
id: pol-lab-results-2026
title: Releasing laboratory and diagnostic results (2026 clinical policy)
kind: policy
owner: clinical-governance
version: "2026.2"
effective: 2026-10-12
status: current
supersedes: pol-lab-results-2024
acl: clinical
render:
  - md
  - wiki-html
defects: []
---
## Clinician review requirement
Every laboratory and imaging result ordered at Larchmere Community Clinic is routed to the ordering clinician's EHR inbox for review. If the ordering clinician is away for more than 24 hours, the covering site physician reviews and signs off on results.

## Normal results
Normal results are released to the Larchmere Patient Portal within 3 business days of clinician review, accompanied by a plain-language clinician note explaining that the values are within the expected reference range.

## Abnormal results
For any abnormal result, the clinician calls the patient directly to explain the finding and next steps before the result appears in the patient portal. Document the phone outreach attempt in the encounter addendum. If the clinician cannot reach the patient after 2 days (two documented phone attempts), a practice nurse sends an EHR secure message asking the patient to call the clinical line.

## Critical panic values
For critical values phoned in by NorthSound Diagnostics Lab (such as potassium >= 6.0 mmol/L, haemoglobin < 7.0 g/dL, or INR >= 5.0), the on-call physician is paged immediately and contacts the patient the same day to direct urgent evaluation or emergency department transfer.
## Categorised release timelines and clinician review responsibilities
NorthSound Diagnostics Lab transmits results continuously via HL7 v2.5.1 (`ORU^R01`) over TLS 1.3 into Larchmere's EHR In-Basket. Ordering clinicians (Dr. Ada Okoye, Dr. Elena Kowalski, and cross-coverage partners) review incoming results daily and apply three strict release pathways:
1. **Normal routine results** (e.g., normal CBC, BMP, lipid panel, euthyroid TSH, HbA1c at goal): Reviewed and released to the patient portal with a brief plain-language clinician comment within **3 business days** of lab receipt.
2. **Abnormal or sensitive results** (e.g., new diabetes diagnosis, elevated creatinine/potassium, abnormal Pap/biopsy, positive HIV/STI screen, suspicious imaging): **Held from portal auto-release until the clinician or delegated practice nurse (`lin`) speaks with the patient by phone or in person** (after two-identifier verification) to explain clinical meaning and next steps, then released to the portal with the documented follow-up plan.
3. **Critical panic values**: NorthSound telephones the on-call physician within 30 minutes; clinician initiates immediate patient contact or EMS/ED dispatch.

## Worked lab release case
**Scenario**: On Tuesday morning, NorthSound posts an HbA1c of `8.9%` and serum potassium of `5.6 mmol/L` (mildly elevated, non-panic) for an established patient at Main Clinic.
1. Dr. Ada Okoye sees the abnormal flag in her EHR In-Basket and holds portal release pending direct patient outreach.
2. Nurse Lin Zhou calls the patient, verifies full legal name and date of birth, reviews the elevated potassium and HbA1c under Dr. Okoye's instructions, orders a repeat BMP in 7 days and dietary potassium counselling, and schedules a 20-minute follow-up visit.
3. Immediately after the call is documented, Dr. Okoye releases the lab report to the patient portal with the written follow-up instructions.
