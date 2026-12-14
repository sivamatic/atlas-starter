---
id: scan-payer-bulletin-pacificcare
title: PacificCare Commercial 2026 Prior Authorization Code Update (scanned fax bulletin)
kind: memo
owner: billing
version: "2026.4"
effective: 2026-09-01
status: current
supersedes: ""
acl: billing, prior-auth
render:
  - pdf-scan
defects:
  - D-018
---
## Bulletin header
PACIFICCARE COMMERCIAL HEALTH PLAN — PROVIDER NETWORK OPERATIONS
Bulletin ID: PC-PA-2026-09
Effective Date: September 1, 2026
Distribution: Primary Care & Community Clinics (Fax Broadcast)
Provider Support Phone: 206-555-0150 | Portal: portal.pacificcare.example

## Summary of 2026 prior-authorization changes
Beginning September 1, 2026, PacificCare Commercial updates its outpatient prior-authorization list for advanced radiology, cardiac diagnostics, and specialty biologics. Clean electronic submissions via the PacificCare Provider Portal receive standard determinations within 5 business days and expedited clinical reviews within 24 hours.

## Advanced imaging CPT table
| CPT Code | Description | Prior Auth Required | Conservative Therapy Window |
|---|---|---|---|
| 72148 | MRI lumbar spine without contrast | Yes | 6 weeks PT or red-flag bypass |
| 72149 | MRI lumbar spine with contrast | Yes | 6 weeks PT + prior plain film |
| 70551 | MRI brain without contrast | Yes | Neurological deficit or headache red flags |
| 71250 | CT thorax without contrast | Yes | Suspicious nodule or chronic cough > 8 weeks |
| 93306 | Transthoracic echocardiogram complete | No (removed 2026) | N/A — routine covered with valid ICD-10 |
| 93247 | External ECG recording > 7 to 15 days | Yes | Documented palpitations or syncope |

## Specialty pharmacy updates
GLP-1 receptor agonists (semaglutide, dulaglutide, tirzepatide) require Type 2 Diabetes (E11.x), HbA1c >= 7.5% within 90 days, and a 3-month metformin trial unless contraindicated. Initial approval duration is 12 months.

## Retroactive authorization and appeals
Retroactive prior authorizations are accepted only for true emergent services within 72 hours of service delivery. Denied authorizations may request a peer-to-peer medical director review within 5 business days by calling 206-555-0151. Formal Level 1 written appeals must be submitted within 180 calendar days of the denial notice.

## Page 2 — Expanded Outpatient Procedure and DME Prior-Auth Schedule
| CPT / HCPCS | Service Description | PA Required (2026) | Site-of-Care Rule | Mandatory Clinical Attachments |
|---|---|---|---|---|
| 73721 | MRI lower extremity joint (knee) w/o contrast | Yes | Freestanding Imaging default | Weight-bearing X-ray + 6 wks conservative care |
| 72141 | MRI cervical spine without contrast | Yes | Freestanding Imaging default | Neuro exam + 6 wks PT or myelopathy red flags |
| 78452 | Myocardial perfusion imaging (nuclear stress) | Yes | Office / Freestanding | Baseline ECG + intermediate/high CAD risk |
| 43239 | Upper GI endoscopy (EGD) with biopsy | HOPD only | ASC preferred | Alarm symptoms OR 8 wks PPI failure |
| 45378 | Screening colonoscopy (asymptomatic 45-75) | No | Any in-network | ICD-10 Z12.11 preventive coding |
| E0601 | CPAP device continuous airway pressure | Yes | In-network DME vendor | Sleep study AHI >= 15 (or 5-14 w/ symptoms) |
| E2103 | Non-adjunctive Continuous Glucose Monitor | Yes | In-network DME/Rx | T1DM or insulin-treated T2DM / Level 2-3 hypo |
| J0135 | Adalimumab biosimilar injection | Yes | Specialty Pharmacy | 12 wks DMARD failure + QuantiFERON-TB + HepB |

## Page 3 — Electronic Submission Checklist and Denial Reason Codes
### Portal Upload Requirements (`portal.pacificcare.example`)
1. Submit active 270/271 eligibility verification date and member ID (`MBR-xxxxxx`).
2. Attach signed clinical encounter note dated within 60 days (unsigned draft notes are auto-pended).
3. Include exact start and end dates for all conservative physical therapy or step-therapy drug trials.
4. For faxed fallback (only during portal downtime), transmit at 300 DPI minimum; low-DPI thermal faxes causing unreadable CPT digits (`72148` vs `7214B`) will be returned unprocessed.

### Frequent CARC Denial Codes and Remedies
- **CO-197 (Precertification/authorization absent)**: Verify Box 23 tracking number; submit corrected claim (frequency code 7) within 30 calendar days if valid PA existed on date of service.
- **CO-50 (Non-covered / not medically necessary)**: Request Peer-to-Peer within 5 business days or file Level 1 written appeal with peer-reviewed clinical guidelines within 180 calendar days.
- **CO-16 (Lacks information / billing error)**: Confirm ICD-10 laterality and CPT modifier (`25`, `59`, `LT`/`RT`) and resubmit electronically within 30 calendar days.
