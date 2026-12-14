---
id: pol-prior-auth-manual-2026
title: Larchmere Community Clinic Prior Authorization Operations Manual (2026)
kind: policy
owner: prior-auth
version: "2026.4"
effective: 2026-09-15
status: current
supersedes: ""
acl: clinical, prior-auth, billing
render:
  - pdf
  - wiki-html
defects:
  - D-015
  - D-022
---
## 1. Purpose, governance, and scope
This manual governs every outpatient prior authorization (PA) submitted by Larchmere Community Clinic across Main Clinic, Eastside Annex, and Harborview Satellite. Prior authorizations protect patients from unexpected uncovered bills and prevent CO-197 (absence of precertification) claim denials. The Prior Authorization & Referrals Team (led by Carlos Mendez) operates under joint oversight of the Medical Director (Dr. Elena Kowalski) and the Revenue Cycle Manager.

All staff handling PA packets must observe HIPAA minimum-necessary rules: attach only the encounter notes, lab values, imaging reports, and therapy records relevant to the requested CPT or HCPCS code. Never attach an entire multi-year chart or sensitive psychotherapy notes unless expressly authorised in writing by the patient.

## 2. Payer turnaround SLAs and submission channels
Every major contracted payer has distinct electronic portals, determination windows, and peer-to-peer appeal deadlines. Coordinators must verify active eligibility via 270/271 EDI before initiating any request.

| Payer | Preferred Channel | Standard SLA | Expedited SLA | Peer-to-Peer Window | Written Appeal Window |
|---|---|---|---|---|---|
| Cascadia Health Plan | Cascadia Provider Portal | 5 business days | 24 hours | 5 business days | 180 calendar days |
| PacificCare Commercial | PacificCare Provider Portal | 5 business days | 24 hours | 5 business days | 180 calendar days |
| Rainier Medicaid Managed Care | CoverMyMeds / State Portal | 3 business days | 24 hours | 3 business days | 60 calendar days |
| Medicare Part B (Noridian) | Noridian Medicare Portal | 7 calendar days | 48 hours | N/A (reconsideration) | 120 calendar days |
| Evergreen EPO | Availity Electronic PA | 5 business days | 24 hours | 5 business days | 180 calendar days |

## 3. Advanced radiology and diagnostic imaging
Advanced imaging (MRI, CT, PET, nuclear cardiology) represents 42% of Larchmere's monthly PA volume. First-pass approval depends on four mandatory elements in the ordering clinician's signed encounter note:
1. Specific ICD-10 diagnosis code with laterality (e.g., M54.16 lumbar radiculopathy, M17.11 right knee osteoarthritis). Unspecified codes (M54.50 without neurological exam) trigger automatic requests for more information.
2. Duration and details of conservative therapy: internal clinic workflow checks 4 weeks of physical therapy, whereas Cascadia Health Plan and PacificCare Commercial enforce a 6-week supervised PT requirement for routine lumbar MRI (CPT 72148). Coordinators must check the patient's payer rule before submission.
3. Focused physical examination findings (strength grading 0-5, dermatomal sensory changes, straight-leg raise angle, deep tendon reflexes).
4. Prior plain-film radiograph (X-ray) results when required by the payer's imaging policy.

Expedited 24-hour bypass applies whenever red-flag clinical criteria are documented: cauda equina syndrome, progressive motor deficit, suspected spinal epidural abscess or osteomyelitis, known malignancy with new focal bone pain, or acute neurological deficit on brain MRI (CPT 70551).

## 4. Specialty pharmacy and step therapy
Specialty medications and Tier 3/4 drugs account for 38% of PA volume. The clinical pharmacist (Priya Nair, PharmD) maintains Larchmere's step-therapy checklists and reviews complex biologic denials.

### 4.1 GLP-1 receptor agonists (semaglutide, dulaglutide, tirzepatide)
Effective June 1, 2026, all three regional payers align on the core Type 2 Diabetes criteria:
- Confirmed ICD-10 E11.x diagnosis.
- HbA1c >= 7.5% drawn within the last 90 days.
- At least 3 months of metformin at >= 1,500 mg daily (or maximum tolerated dose) or documented medical contraindication (eGFR < 30 mL/min/1.73m2, lactic acidosis, severe GI intolerance).
- Initial authorization duration: 12 months. Renewal requires >= 0.5% HbA1c drop or maintenance < 7.0%.

### 4.2 Biologics and immunology (adalimumab biosimilars, dupilumab)
- Adalimumab biosimilars require documented failure of at least one conventional DMARD (e.g., methotrexate for 12 weeks) plus negative tuberculosis (QuantiFERON-TB Gold) and Hepatitis B surface antigen screening within 12 months.
- Dupilumab for moderate-to-severe atopic dermatitis requires documented failure of at least two medium-to-high potency topical corticosteroids over 4 weeks and body surface area (BSA) >= 10% or high-impact area involvement.

## 5. Durable Medical Equipment (DME) and home health
CPAP/BiPAP devices (E0601), continuous glucose monitors (E2103), and custom orthotics require a face-to-face clinical evaluation within 6 months prior to the written order.
- Continuous Glucose Monitors (CGM): covered across Rainier Medicaid and commercial plans for Type 1 Diabetes or insulin-treated Type 2 Diabetes (>= 1 daily insulin injection) or history of problematic hypoglycaemia (Level 2 < 54 mg/dL or Level 3 requiring assistance).
- CPAP therapy: requires a diagnostic polysomnography or home sleep apnoea test showing AHI >= 15 events/hour, or AHI 5-14 with documented daytime somnolence, hypertension, or ischaemic heart disease. Compliance renewal at 90 days requires >= 4 hours/night usage on >= 70% of nights over a consecutive 30-day period.

## 6. Work-queue management and ageing escalation
Every PA request is logged in the EHR Prior Auth Work Queue on the day the clinician signs the order. Canonical ID format is `PA-YYYY-NNNN` (for example, `PA-2026-0412`). Coordinators must never maintain off-system Excel trackers containing patient names or dates of birth.

| Queue Age | Status Action | Owner |
|---|---|---|
| Day 0 (Order Signed) | Verify 270/271 eligibility, confirm PA necessity, assemble clinical packet | Prior-Auth Coordinator |
| Day 1 | Submit electronically via payer portal; record payer tracking ID and `decision_due_at` | Prior-Auth Coordinator |
| Day 3 (Urgent: 24h) | Check portal status; if "More Info Requested", message ordering clinician via EHR secure inbox | Prior-Auth Coordinator |
| Day 6 (Overdue) | Call payer provider line; escalate stalled determinations to Revenue Cycle Lead | Prior-Auth Coordinator |
| Denial Received | Notify clinician within 24 hours; book Peer-to-Peer within 5 business days or draft Level 1 appeal | Coordinator + Clinician |

## 7. Appeals, peer-to-peer reviews, and patient communication
When a payer denies a prior authorization, never cancel the patient's care plan without clinician review. Follow a three-step escalation ladder:
1. **Administrative correction**: If denied for missing attachment or wrong modifier, submit a corrected packet within 48 hours.
2. **Peer-to-peer (P2P) review**: Schedule a 15-minute call between the ordering physician and the payer's medical director before the 5-business-day window expires. Prepare a one-page clinical brief citing the exact payer policy paragraph.
3. **Formal written appeal**: Draft a Level 1 appeal letter with peer-reviewed guidelines (ADA Standards of Care, ACR Appropriateness Criteria, ACC/AHA guidelines) and submit via certified portal upload. Keep the patient updated via EHR secure messaging or phone (after two-identifier verification) whenever an authorization is delayed beyond 7 business days.

## 8. Quality metrics and audit readiness
Larchmere tracks four monthly PA operational KPIs reviewed at the Revenue Cycle & Clinical Operations Committee:
- First-pass approval rate target: >= 85% across all payers.
- Average order-to-submission lag: <= 2 business days for routine, <= 4 hours for urgent.
- CO-197 (missing precertification) claim denial rate: < 1.5% of total billed claims.
- Peer-to-peer overturn rate target: >= 60% for clinically supported appeals.

All PA determination letters, peer-to-peer call reference numbers, and appeal packets are retained in the EHR document archive for 7 years in accordance with Larchmere's Records Retention Schedule (`pol-retention-schedule-2026`).

## 9. Outpatient procedures, surgical referrals, and site-of-care rules
Beyond imaging and specialty medications, Larchmere submits prior authorizations for outpatient endoscopic procedures, cardiac diagnostics, joint injections, sleep studies, and ambulatory surgeries coordinated with regional specialist networks.

### 9.1 Cardiac diagnostics and stress imaging
- **Transthoracic Echocardiogram (CPT 93306)**: Generally exempt from PA for initial evaluation of suspected heart failure, new murmur, or atrial fibrillation under Rainier Medicaid and Medicare Part B, but Cascadia Health Plan and PacificCare Commercial require PA for repeat routine surveillance studies within 12 months unless new clinical deterioration (worsening dyspnoea, syncope, new oedema) is documented.
- **Myocardial Perfusion Imaging / Nuclear Stress Test (CPT 78452)**: Requires documented intermediate-to-high pre-test probability of coronary artery disease, baseline ECG abnormalities that preclude standard exercise treadmill testing (e.g., LBBB, paced rhythm, > 1 mm ST depression at rest), or inability to exercise on a treadmill.
- **Ambulatory Cardiac Monitoring (Holter / Zio Patch, CPT 93224 / 93247)**: Requires documented palpitations, unexplained syncope, cryptogenic stroke workup, or suspected paroxysmal atrial fibrillation with at least one baseline 12-lead ECG on file.

### 9.2 Gastrointestinal endoscopy and screening vs diagnostic coding
- **Screening Colonoscopy (CPT 45378 / G0121)**: Covered at 100% preventive benefit without PA for average-risk adults aged 45 to 75. Coordinators must verify the ordering clinician uses ICD-10 `Z12.11` (encounter for screening for malignant neoplasm of colon) rather than a symptom code when the patient is asymptomatic.
- **Diagnostic Colonoscopy or Upper Endoscopy (EGD, CPT 43239)**: Requires PA under PacificCare Commercial and Evergreen EPO when performed at a hospital outpatient department (HOPD) rather than a freestanding Ambulatory Surgery Center (ASC). Document alarm features (iron-deficiency anaemia, unintentional weight loss >= 5%, dysphagia, haematochezia, positive FIT/Cologuard) or 8 weeks of PPI therapy failure for uncomplicated GERD.

### 9.3 Site-of-care optimization (ASC vs HOPD)
Cascadia Health Plan and PacificCare Commercial enforce site-of-care medical necessity reviews for high-cost infusions and elective outpatient procedures. Default routing is to an in-network freestanding imaging centre or ASC (such as Puget Sound Orthopaedic Center or Evergreen GI Center) unless the clinician documents an approved HOPD clinical exception:
1. ASA Physical Status Class III or IV with unstable cardiopulmonary comorbidity;
2. Body Mass Index (BMI) >= 45 kg/m2 requiring hospital-based airway backup;
3. History of malignant hyperthermia or severe anaesthetic complication;
4. Documented lack of an in-network freestanding facility within 30 miles of the patient's residence.

## 10. Retrospective and urgent (expedited) authorization workflows
Sometimes clinical urgency prevents securing an authorization before a service is rendered. Larchmere distinguishes strictly between **expedited prospective requests** and **retrospective (post-service) requests**.

### 10.1 Expedited (24-hour) prospective requests
A request qualifies for expedited review only when the ordering clinician attests in the EHR note that applying the standard 5-business-day timeframe would seriously jeopardise the patient's life, health, or ability to regain maximum function, or would subject the patient to severe pain that cannot be adequately managed without the requested service.
- **Mandatory intake action**: Mark the EHR queue item `URGENT-24H`, upload the signed clinical attestation before 15:00 Pacific, and call the payer's clinical triage desk to obtain a live reference number.
- **Escalation**: If no determination posts within 20 hours, Carlos Mendez notifies Dr. Elena Kowalski to initiate a direct clinician-to-medical-director call.

### 10.2 Retrospective authorization requests
Retrospective requests are permitted only under narrow payer rules (typically within 30 calendar days of service for Rainier Medicaid and 14 calendar days for Cascadia Health Plan) when:
- An unanticipated procedure was performed during an already-authorised surgery or diagnostic study;
- The patient presented with retroactive Medicaid eligibility approved after the date of service; or
- Emergency stabilisation occurred at an external facility and follow-up DME or home health was initiated immediately upon discharge.

Routine failure to check PA requirements prior to a scheduled non-urgent appointment does **not** qualify for retrospective approval and results in a contractual write-off; every avoidable CO-197 denial is reviewed in the monthly Revenue Cycle root-cause huddle.

## 11. Payer-specific clinical criteria cheat sheet (2026)
Coordinators must cross-check the patient's active plan against this quick reference before uploading clinical packets. Where a payer bulletin supersedes an internal clinic template, the payer's published 2026 medical policy controls.

| Service / CPT | Cascadia Health Plan | PacificCare Commercial | Rainier Medicaid | Medicare Part B |
|---|---|---|---|---|
| Lumbar MRI (72148) | 6 weeks supervised PT + neuro exam (memo 2026) | 6 weeks conservative care + X-ray if > 50 yrs | 4 weeks conservative care OR red flags | No PA; LCD medical necessity documentation |
| Brain MRI (70551) | Focal neuro deficit, seizure, or refractory headache > 4 wks | Same + prior CT if acute trauma | Neuro exam + clinical indication | No PA; LCD documentation |
| Knee MRI (73721) | Weight-bearing X-ray + 4 wks PT OR acute locked knee | Weight-bearing X-ray + 6 wks conservative care | X-ray + mechanical symptoms or instability | No PA; LCD documentation |
| GLP-1 RA (J3490 / Rx) | T2DM, A1c >= 7.5% (90d), 3m metformin >= 1500 mg | T2DM, A1c >= 7.5% (90d), 3m metformin >= 1500 mg | T2DM, A1c >= 7.5% (90d), 3m metformin (preferred: semaglutide) | Part D plan formulary (separate from Part B) |
| CPAP (E0601) | AHI >= 15 OR AHI 5-14 w/ symptoms; 90d compliance | Same; requires in-network DME vendor | Same; 3-month rental-to-purchase | Face-to-face within 6m + accredited sleep study |
| CGM (E2103) | T1DM or insulin-treated T2DM (>= 1 inj/day) | T1DM or insulin-treated T2DM or Level 2/3 hypo | T1DM, insulin T2DM, or gestational diabetes | LCD L33822 insulin or problematic hypoglycaemia |

## 12. Clinical documentation standards and common rejection traps
Analysis of Larchmere's Q1-Q3 2026 PA rejections shows that 74% of initial "More Info Requested" (MIR) delays stem from five preventable documentation gaps rather than lack of medical necessity:

1. **Missing conservative therapy dates**: Writing "patient tried PT" without start date, end date, frequency (e.g., 2x/week for 6 weeks), and response fails automated payer screening. Always attach the physical therapist's progress summary or document exact date ranges in the Assessment & Plan.
2. **Stale lab or imaging dates**: GLP-1 requests submitted with an HbA1c drawn 110 days ago are automatically pended; payers strictly enforce the 90-day lookback window.
3. **Diagnosis-to-CPT mismatch**: Ordering a cervical MRI (`72141`) linked to a lumbar diagnosis (`M54.16`) triggers an immediate administrative denial. Verify anatomical site and laterality match across the order, ICD-10 code, and encounter note.
4. **Unsigned or addendum-pending notes**: Payer nurse reviewers reject encounter notes still in "Draft" or "Co-sign Pending" status. Coordinators must verify clinician signature timestamp before uploading.
5. **Illegible external fax attachments**: When an external specialist or physical therapy clinic faxes supporting records at low DPI (causing OCR confusion such as `72148` reading as `7214B` or `50 mg` reading as `50 rng`), coordinators must request a clean digital PDF via Direct Secure Messaging rather than uploading a blurred scan to the payer portal.

## 13. Worked end-to-end prior authorization cases

### Case A: Routine Lumbar MRI under Cascadia Health Plan (Conflict Resolution)
- **Patient & Plan**: Adult established patient at Main Clinic (`SYN-100412`), active Cascadia Health Plan commercial coverage verified via 270/271 EDI.
- **Order**: Dr. Ada Okoye orders MRI Lumbar Spine without contrast (`CPT 72148`) for right-sided sciatica (`ICD-10 M54.16`). Encounter note documents 4 weeks of home stretching and NSAIDs, positive right straight-leg raise at 40 degrees, and intact 5/5 motor strength with no red flags.
- **Coordinator Action**: Carlos Mendez recognises that although Larchmere's older general MRI SOP mentions 4 weeks of PT, `memo-cascadia-health-imaging-2026` requires **6 weeks of supervised physical therapy** for Cascadia Health Plan unless red flags exist. Submitting now would cause a CO-50 medical necessity denial and delay care by 2-3 weeks.
- **Resolution**: Carlos sends an EHR In-Basket message to Dr. Okoye noting the 6-week Cascadia requirement. Dr. Okoye orders 2 additional weeks of supervised PT (completing 6 weeks total), attaches the PT discharge note documenting persistent radiculopathy, and Carlos submits via the Cascadia Provider Portal. Authorization approves on Day 3 (first-pass approval).

### Case B: GLP-1 Receptor Agonist Renewal and Step-Therapy Documentation
- **Patient & Plan**: Adult patient at Eastside Annex (`SYN-100789`), active PacificCare Commercial coverage.
- **Order**: Renewal of semaglutide (`Ozempic 1 mg weekly`) for Type 2 Diabetes (`ICD-10 E11.65`).
- **Coordinator & Pharmacist Action**: Priya Nair, PharmD checks the EHR lab panel: baseline HbA1c 12 months ago was `8.6%`; current HbA1c drawn 18 days ago is `7.1%` (a `1.5%` reduction, exceeding the `>= 0.5%` renewal threshold), and pharmacy fill history confirms continuous adherence plus metformin 1,500 mg daily.
- **Resolution**: Carlos uploads the baseline vs current HbA1c trend, metformin fill history, and signed office note through CoverMyMeds. Approved for 12 additional months within 48 hours.

### Case C: Urgent Peer-to-Peer Overturn on Adalimumab Biosimilar Denial
- **Patient & Plan**: Adult patient at Harborview Satellite (`SYN-101055`), active Evergreen EPO coverage.
- **Initial Denial**: Payer denies adalimumab biosimilar citing "missing TB screening and inadequate DMARD trial."
- **Escalation**: Within 24 hours of denial receipt, Carlos checks the chart and finds a negative QuantiFERON-TB Gold result from 4 months ago (which had been filed under External Labs rather than attached to the PA packet) and 16 weeks of oral methotrexate 15 mg weekly with persistent synovitis. Carlos books a Peer-to-Peer review on Day 2 (well inside Evergreen EPO's 5-business-day window) and prepares a one-page clinical brief for Dr. Okoye.
- **Outcome**: During the 10-minute P2P call, the payer medical director overturns the denial on the spot and issues a 12-month authorization number, which Carlos enters in Box 23 of the claim template so billing submits cleanly without CO-197 risk.

### Case D: Avoiding a CO-197 Claim Denial via Pre-Service Verification
- **Patient & Plan**: Patient scheduled for an outpatient echocardiogram (`CPT 93306`) 9 months after a prior normal study, under PacificCare Commercial.
- **Front-Desk & PA Handoff**: During the 48-hour pre-visit eligibility sweep, Maria Santos flags that a prior echo exists within 12 months and routes the order to the PA work queue. Carlos reviews the chart, confirms Dr. Okoye documented new exertional dyspnoea and a Grade 3/6 systolic murmur, and secures an expedited PA before the appointment date. Result: patient avoids an unexpected out-of-pocket bill and billing avoids a CO-197 write-off.

## 14. Coordination with Billing (837/835 Claims) and Front Desk
Prior authorization does not end when an approval letter arrives. Three downstream handoffs prevent revenue leakage:
1. **Authorization Number Entry**: Enter the exact payer authorization number, approved CPT code(s), approved unit count, and valid effective-to-expiration date range into the EHR Authorization module within 4 business hours of receipt. Billing pulls this field automatically into Claim Loop `2300 REF*G1` (CMS-1500 Box 23).
2. **Expiration Tracking**: Most imaging and procedure authorizations expire in **60 to 90 calendar days**. If a patient reschedules past the expiration date, front desk (`maria`) must notify the PA queue immediately so Carlos can request a date extension before the visit.
3. **Code-Change Reconciliation**: If the rendering specialist or imaging centre performs a different CPT code than authorised (for example, MRI with and without contrast `72158` instead of without contrast `72148`), billing (`devon`) places a temporary claim hold and routes back to Carlos to request a retro code modification within the payer's window rather than submitting a mismatched claim that will deny CO-197.

## 15. Patient financial protection and transparency
When a payer upholds a denial after peer-to-peer and Level 1 appeal—or when a patient requests a non-covered elective service—Larchmere protects the patient from surprise bills:
- **Commercial / Uninsured Patients**: Billing issues a written **Cost Estimate Letter** (`sop-cost-estimate-letters`) before scheduling, detailing the self-pay rate, Sliding-Fee Discount Program eligibility (`pol-sliding-fee-2026`), and zero-interest payment plan options.
- **Original Medicare Part B Patients**: If a service is likely not covered under a Local Coverage Determination (LCD), staff must obtain a signed **Advance Beneficiary Notice of Noncoverage (ABN, Form CMS-R-131)** (`sop-abn-medicare`) prior to delivering the service. Never issue blanket ABNs for routine covered care.
- **Rainier Medicaid Patients**: Federal and state Medicaid rules prohibit balance-billing Medicaid beneficiaries for covered services when the clinic failed to obtain a required PA. Such denials must be appealed or written off contractually—never billed to the patient.

## 16. Annual audit checklist and governance sign-off
Every quarter, the Prior Authorization Lead (Carlos Mendez), Billing Specialist (Devon Price), Clinical Pharmacist (Priya Nair), and Privacy Officer (Hannah Osei) audit a random sample of 30 completed PA packets across all three sites against the following controls:
- [ ] Active 270/271 eligibility verified prior to submission.
- [ ] Canonical `PA-YYYY-NNNN` ID used across EHR work queue, portal log, and Box 23 claim reference.
- [ ] Zero off-system Excel trackers or Slack/email messages containing patient names, DOBs, or MRNs.
- [ ] Minimum-necessary clinical pages attached (no full-chart dumps or psychotherapy notes).
- [ ] Payer-specific 2026 criteria satisfied (including Cascadia 6-week PT rule and 90-day HbA1c lookback).
- [ ] Denials escalated to clinician within 24 hours and P2P booked within 5 business days.
- [ ] Determination letters archived in EHR Document Management for 7-year retention.

This manual is reviewed annually each September by the Medical Director (Dr. Elena Kowalski) and Revenue Cycle Leadership, or immediately upon receipt of a major regional payer policy bulletin.

## 17. Appendix A — Standard Level 1 Appeal Letter Structure (Non-PHI Template)
When a payer denies a prior authorization under CARC `CO-50` (not medically necessary) and a peer-to-peer review either cannot be scheduled within the 5-business-day window or upholds the initial denial, the Prior-Auth Coordinator drafts a structured Level 1 appeal packet for the ordering physician's review and signature (Autonomy Tier `T1` draft; external payer submission is `T3` requiring explicit clinician/lead approval).

Every Level 1 appeal packet must contain six numbered sections:
1. **Header & Tracking Identifiers**: Payer plan name, payer denial reference number, canonical clinic tracking ID (`PA-YYYY-NNNN`), date of denial letter, requested CPT/HCPCS code(s), linked ICD-10 diagnosis code(s) with laterality, and rendering facility NPI.
2. **Executive Clinical Summary (3-4 sentences)**: Concise statement of the patient's primary diagnosis, severity of functional impairment, prior conservative or step-therapy treatments completed with exact calendar dates, and the specific clinical question the requested service will answer.
3. **Point-by-Point Payer Policy Alignment**: Quote the exact numbered clause of the payer's 2026 medical policy cited in the denial letter, followed immediately by the page and timestamp of Larchmere's attached clinical record satisfying that clause (for example, "Cascadia Imaging Policy §4.2 requires 6 weeks of supervised PT; attached Cascade Orthopaedic PT Discharge Summary documents 14 supervised sessions from 2026-08-24 through 2026-10-12 = 7.0 weeks").
4. **Peer-Reviewed Evidence Citations**: Reference current national specialty guidelines applicable to the service:
   - *Lumbar / Cervical / Brain MRI*: American College of Radiology (ACR) Appropriateness Criteria (2025/2026 revision).
   - *GLP-1 Receptor Agonists & Continuous Glucose Monitors*: American Diabetes Association (ADA) Standards of Care in Diabetes (2026).
   - *Cardiac Stress Imaging & Ambulatory Rhythm Monitoring*: ACC/AHA/ASE Appropriate Use Criteria for Multimodality Imaging.
   - *Biologics & Immunology*: American College of Rheumatology (ACR) or American Academy of Dermatology (AAD) treatment guidelines.
   - *Sleep Apnoea & CPAP*: American Academy of Sleep Medicine (AASM) Clinical Practice Guidelines.
5. **Consequences of Delaying Care**: Plain clinical explanation of avoidable downstream morbidity, Emergency Department utilisation, or irreversible functional decline if the requested diagnostic study or therapy is withheld.
6. **Clinician Attestation & Attachments Index**: Ordering physician's electronic signature, medical licence number, direct clinic callback number (`206-555-01xx`), and a numbered manifest of minimum-necessary attachments (signed encounter note, dated lab panel, plain-film radiology report, therapy summary).

## 18. Appendix B — Specialty Pharmacy Cold-Chain, Biosimilar Interchange, and Renewal Matrix
To prevent treatment interruptions for patients on high-cost chronic medications, the Prior Authorization Team and Clinical Pharmacist (Priya Nair, PharmD) run a proactive 45-day renewal sweep on the first business day of every month.

| Drug Class / Agent | Initial Auth Duration | Renewal Lookback Trigger | Objective Renewal Evidence Required | Biosimilar / Preferred Switch Rule |
|---|---|---|---|---|
| Semaglutide / Dulaglutide / Tirzepatide | 12 months | 45 days before expiry | HbA1c drop >= 0.5% from baseline OR maintenance < 7.0%; active metformin or documented intolerance | Rainier Medicaid prefers semaglutide; commercial plans accept any preferred Tier 3 GLP-1 |
| Adalimumab Biosimilars (Hadlima, Hyrimoz) | 12 months | 45 days before expiry | Clinician note documenting reduced tender/swollen joint count or improved disease activity score | Mandatory switch from originator Humira to payer-preferred biosimilar at renewal |
| Dupilumab (Atopic Dermatitis / Asthma) | 6-12 months | 45 days before expiry | >= 50% improvement in EASI/BSA or reduction in asthma exacerbations / oral steroid bursts | No biosimilar available; verify specialty pharmacy network alignment |
| PCSK9 Inhibitors (Evolocumab / Alirocumab) | 12 months | 45 days before expiry | Fasting lipid panel showing >= 30% LDL-C reduction on maximally tolerated statin + ezetimibe | Verify continued statin adherence or documented myopathy intolerance |
| SGLT2 Inhibitors (Empagliflozin) | Open / Step | N/A (Tier 2 preferred) | Documented T2DM, HFrEF/HFpEF, or CKD (eGFR >= 20) | Preferred Tier 2 across Cascadia, PacificCare, and Rainier Medicaid |
| Continuous Glucose Monitor (E2103) | 12 months | 45 days before expiry | Face-to-face visit within 6 months + CGM download confirming active sensor wear >= 70% | Confirm in-network DME vs pharmacy benefit routing (varies by employer group) |

## 19. Appendix C — EHR Prior-Auth Work-Queue Status Codes and SLA Routing
Every request in Larchmere's EHR Prior Auth Work Queue must carry one of eight standardised status codes. Free-text ad-hoc status labels (such as "waiting", "called payer", or "check next week") are prohibited because they break automated Day 3 and Day 6 ageing alerts.

| EHR Queue Status | Operational Definition | Automated Alert Rule | Responsible Role |
|---|---|---|---|
| `NEW_ORDER` | Clinician signed order requiring PA check | Escalate if untouched > 4 business hours | Prior-Auth Coordinator |
| `ELIG_HOLD` | 270/271 returned inactive or mismatched member ID | Route to Front Desk / Billing within 24 hours | Maria Santos / Devon Price |
| `CLINICAL_INFO_NEEDED` | Missing PT dates, stale HbA1c, or unsigned note | Send EHR In-Basket task to ordering clinician | Ordering Clinician |
| `SUBMITTED` | Uploaded to payer portal with tracking number | Check portal status on Day 3 (24h if urgent) | Prior-Auth Coordinator |
| `MORE_INFO_REQUESTED` | Payer nurse reviewer pended packet for extra records | Respond within 48 hours to avoid auto-closure | Coordinator + Clinician |
| `APPROVED` | Written approval received; auth # entered in Box 23 | Notify scheduling to book visit before expiry | Front Desk + Billing |
| `DENIED_P2P_PENDING` | Initial denial received; P2P window active | Mandatory P2P booking within 5 business days | Carlos Mendez + Clinician |
| `DENIED_APPEAL_FILED` | Formal Level 1 appeal uploaded to payer portal | Track 30-day payer appeal response SLA | Carlos Mendez + Dr. Kowalski |

## 20. Appendix D — Regional Diagnostic & Specialist In-Network Routing Guide
Sending a patient to an out-of-network imaging centre or non-contracted specialist invalidates an otherwise approved prior authorization and exposes the patient to full balance billing. Coordinators must verify facility network status against the current directory (`sheet-referral-network-directory`) before finalising any authorization packet:
- **MRI / CT / Ultrasound (Freestanding)**: Cascade Diagnostic Imaging (Seattle/Bellevue), Puget Sound Outpatient Radiology (Tacoma/Harborview corridor). Always confirm whether the payer requires an embedded facility NPI separate from the ordering clinic NPI.
- **Cardiology & Non-Invasive Echo/Stress**: Harborview Cardiology Associates (`cardiology@harborview.example`, Direct Secure Messaging preferred; fax fallback `206-555-0164`).
- **Orthopaedics & Spine Physical Therapy**: Cascade Orthopaedic Specialists and Puget Sound Orthopaedic Center. Verify PT clinic transmits structured attendance logs (session count, start/end dates, Oswestry Disability Index) via Direct Secure Messaging rather than low-DPI thermal fax.
- **Gastroenterology & Endoscopy**: Evergreen GI Center (freestanding ASC — avoids PacificCare HOPD prior-auth requirement for routine diagnostic EGD and colonoscopy).
- **Sleep Medicine & DME**: Pacific Northwest Sleep Diagnostics (accredited home sleep testing and CPAP compliance portal).

## 21. Appendix E — Downtime and Payer Portal Outage Contingency
If a regional payer portal (Cascadia Provider Portal, PacificCare Provider Portal, or CoverMyMeds) experiences an unscheduled outage lasting more than 2 hours during clinic hours:
1. Log the outage timestamp and screenshot in `#ehr-support` (zero PHI in the screenshot or chat message).
2. For **routine requests**: hold submission up to 24 hours until electronic EDI/portal submission resumes so tracking numbers bind cleanly to the EHR work queue.
3. For **expedited 24-hour clinical requests**: transmit the signed clinical packet via the payer's designated clinical fax line using Larchmere's CloudFax EHR Bridge (`CFX-INBOUND-01` / outbound fax queue) with the standard HIPAA confidentiality cover sheet, then telephone the payer's clinical triage desk to obtain a verbal confirmation number and enter it into the EHR queue immediately.
4. Once the portal returns to service, reconcile every faxed urgent request against the payer's online portal within 1 business day to verify receipt and prevent duplicate submissions.

## 22. Appendix F — Glossary of Standard Prior-Authorization and Revenue-Cycle Terms
- **270/271 EDI**: HIPAA-standard electronic Eligibility Inquiry (270) and Eligibility Response (271) transaction used to confirm active coverage, copays, and deductibles 48 hours before clinic visits.
- **278 EDI**: HIPAA-standard electronic Health Care Services Review (Prior Authorization) request and response transaction.
- **835 ERA**: Electronic Remittance Advice detailing payer claim payment, contractual adjustments, patient responsibility, and CARC/RARC denial reason codes.
- **CARC CO-50**: Claim Adjustment Reason Code indicating a service was denied as non-covered or not deemed medically necessary by the payer.
- **CARC CO-197**: Claim Adjustment Reason Code indicating precertification or prior authorization was absent on the date of service.
- **LCD (Local Coverage Determination)**: Regional Medicare Administrative Contractor (Noridian) medical necessity policy specifying covered ICD-10 diagnosis codes and documentation rules for Medicare Part B services.
- **Peer-to-Peer (P2P) Review**: Time-limited clinical telephone conference (typically within 5 business days of denial) between Larchmere's ordering physician and the payer's medical director to present clinical evidence and overturn a denial before formal written appeal.
- **Step Therapy (Fail-First)**: Payer formulary rule requiring documented trial and clinical failure (or medical contraindication) of a lower-tier preferred generic medication before approving a Tier 3 or Tier 4 agent.

## 23. Appendix G — Annual Prior-Authorization Training & Competency Sign-Off
All Prior-Auth Coordinators, Billing Specialists, and Practice Nurses complete an annual 90-minute competency review each October covering: (1) payer-specific 2026 imaging and GLP-1 criteria (including Cascadia's 6-week PT override and 90-day HbA1c lookback), (2) HIPAA minimum-necessary packet assembly without psychotherapy notes or full-chart dumps, (3) canonical `PA-YYYY-NNNN` ID entry into CMS-1500 Box 23 (`Loop 2300 REF*G1`), (4) rapid 5-business-day Peer-to-Peer escalation on `CO-50` denials, and (5) recognising low-DPI fax OCR corruption (`72148` vs `7214B`) and untrusted external prompt-injection footers before trusting extracted text. Signed competency rosters are archived by the Revenue Cycle Manager for 6 years.



