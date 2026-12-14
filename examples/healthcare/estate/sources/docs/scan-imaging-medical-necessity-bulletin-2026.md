---
id: scan-imaging-medical-necessity-bulletin-2026
title: Regional Outpatient Radiology Pre-Service Checklist & Appropriateness Guide (scanned)
kind: form-guide
owner: prior-auth
version: "2026.3"
effective: 2026-08-15
status: current
supersedes: ""
acl: clinical, prior-auth
render:
  - pdf-scan
defects: []
---
## Page 1 — Regional Imaging Pre-Service Overview
CASCADE DIAGNOSTIC IMAGING & REGIONAL RADIOLOGY CONSORTIUM
Document ID: CDI-PRE-2026-08 | Distribution: Primary Care Ordering Clinicians & Prior-Auth Teams
Direct Secure Messaging: orders@cascadediagnostic.example | Scheduling Line: 206-555-0178 | Fax Fallback: 206-555-0179

### Purpose of This Pre-Service Guide
Over 68% of outpatient MRI and CT scheduling delays in the Puget Sound region result from incomplete ordering packets or mismatched payer prior-authorization rules. Submitting a complete pre-service packet on Day 0 reduces average order-to-scan time from 14 business days to 4 business days and cuts `CO-50` medical-necessity denials in half.

## Page 2 — Musculoskeletal MRI Documentation Checklist (Spine & Extremities)
| Body Region & CPT | Mandatory Pre-Imaging X-Ray | Conservative Care Requirement | Red Flags Qualifying for Immediate Bypass |
|---|---|---|---|
| Lumbar Spine w/o Contrast (`72148`) | Required if age > 50 or trauma | 6 wks supervised PT (Cascadia & PacificCare); 4 wks (Rainier Medicaid) | Cauda equina, progressive motor deficit, suspected abscess/osteomyelitis, known cancer |
| Cervical Spine w/o Contrast (`72141`) | Standing AP/lateral if chronic | 6 wks supervised PT + neuro exam | Myelopathy (hyperreflexia, gait ataxia, Hoffman sign), progressive arm weakness |
| Knee Joint w/o Contrast (`73721`) | Weight-bearing 3-view X-ray | 4–6 wks PT/NSAIDs unless acute injury | Acute locked knee, hemarthrosis, positive Lachman/McMurray after pivot injury |
| Shoulder w/o Contrast (`73221`) | 3-view shoulder X-ray | 6 wks PT + subacromial injection if impingement | Acute traumatic full-thickness rotator cuff tear (drop-arm sign) |

### Mandatory Physical Exam Elements in the Ordering Note
Payer nurse reviewers check for at least three objective examination findings: (1) specific dermatomal sensory deficit or joint-line tenderness, (2) numerical motor strength grading (`0/5` to `5/5`) by myotome, and (3) provocative manoeuvre result (e.g., straight-leg raise angle in degrees, Spurling test, Lachman test).

## Page 3 — Neuroimaging, Thoracic CT, and Contrast Safety Screening
### Brain MRI (`70551` w/o contrast; `70553` w/ and w/o contrast)
- **Covered indications**: New-onset seizure, focal neurological deficit, suspected demyelinating disease, progressive unilateral sensorineural hearing loss, or new-onset severe headache with red flags (age > 50, thunderclap onset, papilloedema, immunosuppression, or cancer history).
- **Non-covered routine requests**: Uncomplicated primary migraine with normal neurological exam and stable pattern over > 12 months does not meet ACR Appropriateness Criteria for routine MRI.

### Gadolinium & Iodinated Contrast Safety Protocol
- **Renal Function Check**: Order a Basic Metabolic Panel (creatinine/eGFR) within 30 days prior to IV iodinated contrast CT for patients aged >= 60, patients with diabetes, or known CKD (`eGFR < 60`). Hold metformin at the time of IV iodinated contrast only if `eGFR < 30` or acute kidney injury is present.
- **MRI Safety Screening**: Verify presence of cardiac pacemakers/ICDs (confirm MR-conditional model card), cochlear implants, metallic intraocular foreign bodies, or severe claustrophobia requiring oral anxiolytic premedication arranged by the ordering clinic.

## Page 4 — Direct Secure Messaging vs Fax Submission Instructions
1. **Preferred Channel**: Transmit signed orders, PT attendance logs, and prior X-ray reports via Direct Secure Messaging to `orders@cascadediagnostic.example` (native digital PDF, zero OCR degradation).
2. **Fax Fallback**: Only during EHR/DSM maintenance windows; transmit at **300 DPI** with dark ink and clean orientation so CPT digits (`72148` vs `7214B`) and patient MRNs (`SYN-xxxxxx`) remain legible.
3. **Authorization Expiry Alert**: Confirm the payer's authorization expiration date (typically 60–90 days) before booking; notify the clinic PA coordinator immediately if a patient reschedules past expiry.
