---
id: pol-hipaa-handbook-2026
title: HIPAA Privacy, Security, and Minimum-Necessary Operations Handbook (2026)
kind: policy
owner: privacy-office
version: "2026.5"
effective: 2026-10-01
status: current
supersedes: ""
acl: staff, privacy, admin
render:
  - wiki-html
  - pdf
defects:
  - D-015
---
## 1. Purpose and legal foundation
This handbook establishes mandatory privacy and security controls for every employee, clinician, contractor, student, and agency temp working at Larchmere Community Clinic across Main Clinic, Eastside Annex, and Harborview Satellite. It implements the HIPAA Privacy Rule (45 CFR Part 164, Subpart E), Security Rule (Subpart C), and Breach Notification Rule (Subpart D), together with state health-information confidentiality statutes.

The Privacy and Compliance Officer (Hannah Osei, `privacy@larchmere.example`, phone 206-555-0119) oversees compliance, annual workforce training, audit-log review, and regulatory reporting.

## 2. Definition of Protected Health Information (PHI)
Protected Health Information includes any individually identifiable health information held or transmitted in any form — electronic, paper, fax, voice call, or spoken conversation — that relates to a patient's past, present, or future physical or mental health, care delivery, or payment. Under HIPAA Safe Harbor, 18 identifiers make a record identifiable, including full name, dates more specific than year (such as date of birth or visit date), telephone numbers, email addresses, Medical Record Numbers (MRNs), health plan beneficiary numbers, and full-face photographs.

## 3. Identity verification before any disclosure
Before discussing appointments, billing balances, test results, or clinical instructions with any caller or walk-in visitor, staff must verify **two independent identifiers**:
1. Patient's full legal name; AND
2. Patient's date of birth.

On inbound phone calls, never confirm that an individual is a patient of Larchmere Community Clinic until both identifiers match the EHR record. For sensitive requests (such as changing a mailing address or requesting records release), verify a third element such as home street address or portal code.

## 4. Minimum-necessary role-based access control (RBAC)
Larchmere enforces deny-by-default role-based access across the EHR, shared drives, and internal AI tools (including Atlas):
- **Front desk (`staff`)**: demographic registration, appointment scheduling, check-in, no-show outreach, and general clinic policies. No access to clinical lab release workflows, billing rate contracts, or privacy investigation logs.
- **Clinical (`staff, clinical`)**: full treatment record for assigned patients, lab result review, clinical triage, standing orders. No access to payer rate contracts or billing audit settlements.
- **Billing (`staff, billing`)**: encounter coding, 837/835 claims, denials, cost estimate letters, sliding-fee discounts. No access to raw psychotherapy notes or clinical-only protocols.
- **Prior Authorization (`staff, billing, prior-auth`)**: referral intake, PA clinical packets, payer coverage bulletins.
- **Pharmacy (`staff, clinical, pharmacy`)**: medication orders, formulary management, 340B dispensing, controlled-substance PDMP review.
- **Privacy & Admin (`staff, privacy, admin`)**: EHR access audit logs, break-the-glass investigations, BAA registry, breach assessments.
- **Uncredentialed agency temps (`[]`)**: zero access to EHR, clinic policies, or Atlas until background check, HIPAA training, and supervisor sign-off are complete.

## 5. Approved channels vs prohibited channels
| Communication Need | Approved Channel | Prohibited Channel |
|---|---|---|
| Patient-specific clinical question | EHR Secure Messaging / In-Basket | Teams/Slack `#clinical-huddle`, standard email |
| Scheduling change with patient details | EHR Scheduling Note / Portal | Teams/Slack `#front-desk`, personal SMS |
| Specialist referral & records transfer | CloudFax EHR Bridge or Direct Secure Messaging | Unencrypted Gmail/personal email, USB drives |
| Payer prior-auth submission | Payer HTTPS Provider Portal or CoverMyMeds | Unencrypted email attachment |
| Policy question to Atlas assistant | Atlas (policy-only, zero PHI in prompt) | Pasting patient name, DOB, or MRN into Atlas |

## 6. Break-the-glass (BTG) emergency access
Clinicians may invoke the EHR Break-the-Glass workflow only during an acute medical emergency when accessing a restricted chart (for example, behavioural health, VIP/employee chart, or an unassigned patient presenting with acute chest pain at a satellite site). Every BTG event requires entering a clinical justification code and triggers an automated alert to the Privacy Officer within 15 minutes. Hannah Osei audits 100% of BTG events within 5 business days. Unjustified snooping results in disciplinary action up to and including immediate termination.

## 7. Patient right of access and family disclosures
Patients have the right to inspect and receive a copy of their medical records within 30 calendar days of a written or portal request (`pol-records-requests-2026`). The first copy in a calendar year is free of charge. Staff may disclose health information to family members or carers only when the patient's consent is documented in the EHR privacy banner, or when the treating clinician determines disclosure is in the patient's best interest during an emergency.

## 8. Workstation security, faxing, and clean desk rules
Lock workstations (`Win+L`) whenever stepping away for even 15 seconds. Position monitors away from lobby sightlines and use privacy filters at reception desks. Never leave printed schedules, faxed referrals, or intake forms unattended on printers or desks; shred paper containing PHI in locked cross-cut bins. Verify recipient fax numbers twice before transmitting outbound faxes and attach the standard Larchmere confidentiality cover sheet.

## 9. Incident reporting and sanctions
Any suspected privacy violation — including misdirected faxes, PHI pasted into Slack/Teams, lost laptops, or unauthorised chart lookups — must be reported to `privacy@larchmere.example` or extension 4119 within 2 hours of discovery. Early good-faith reporting is protected under Larchmere's non-retaliation policy so the privacy team can contain exposure and complete the HIPAA 4-factor breach risk assessment promptly.

### 9.1 Workforce sanction tiers
Larchmere applies a consistent, progressive sanction framework documented in HR personnel files and retained for 6 years:
- **Tier 1 (Inadvertent low-risk error)**: Example — leaving a workstation unlocked briefly in a staff-only corridor with no external viewing, or accidentally pasting a patient's first name into a team channel and self-reporting immediately. Action: documented privacy coaching within 5 business days and mandatory refresher module.
- **Tier 2 (Repeated negligence or policy bypass)**: Example — maintaining an off-system Excel spreadsheet with patient DOBs after coaching, failing to verify two identifiers before a phone disclosure, or sending unencrypted PHI by email. Action: formal written warning, mandatory retraining, and 90-day audit monitoring.
- **Tier 3 (Intentional unauthorised access or malicious disclosure)**: Example — snooping in an employee, neighbour, or family member's chart without a treatment relationship, falsifying a Break-the-Glass justification, or exporting patient lists to personal storage. Action: immediate suspension and termination of employment, plus regulatory reporting where required.

## 10. HIPAA 4-Factor Breach Risk Assessment and notification timelines
Under the HIPAA Breach Notification Rule (45 CFR 164.402), any impermissible acquisition, access, use, or disclosure of unsecured PHI is presumed to be a reportable breach unless Larchmere demonstrates a **low probability that the PHI has been compromised** through a documented four-factor risk assessment:
1. **Nature and extent of the PHI involved**: What types of identifiers were exposed (e.g., MRN + DOB + sensitive diagnosis vs name + appointment date only), and what is the likelihood of re-identification?
2. **The unauthorised person who used or received the PHI**: Was the recipient another HIPAA-covered entity (such as an external specialist clinic bound by federal confidentiality rules) or an unaffiliated member of the public?
3. **Whether the PHI was actually acquired or viewed**: Do forensic EHR logs, email gateway logs, or written recipient attestations show the file was opened/read, or was it intercepted/destroyed unread?
4. **The extent to which the risk has been mitigated**: Did Larchmere obtain a signed confidentiality and destruction attestation from an unintended fax recipient or remotely wipe a lost encrypted device within minutes?

### 10.1 Mandatory notification deadlines
When the 4-factor assessment cannot establish a low probability of compromise, Hannah Osei executes the statutory notification schedule (`pol-breach-notification-2026`):
- **Affected individuals**: Written first-class mail notice (or email if the patient opted into electronic notice) without unreasonable delay and **no later than 60 calendar days** from discovery.
- **HHS Office for Civil Rights (OCR)**:
  - **500 or more individuals affected**: Report to HHS OCR via the Breach Portal within **60 calendar days** of discovery AND notify prominent local media outlets in the state/jurisdiction.
  - **Fewer than 500 individuals affected**: Log in Larchmere's annual breach register and submit to HHS OCR within **60 days after the end of the calendar year** (by March 1).
- **Business Associates**: All Larchmere BAAs (including NorthSound Diagnostics Lab and CloudFax) enforce a stricter **5-business-day** vendor-to-clinic breach reporting SLA so Larchmere has ample time to investigate and meet federal deadlines.

## 11. Business Associate Agreements (BAAs) and vendor governance
No third-party vendor, cloud service, billing clearinghouse, interpreter platform, or AI model provider may create, receive, maintain, or transmit Larchmere PHI without an executed **Business Associate Agreement (BAA)** signed by the Privacy Officer and Medical Director.

### 11.1 Active vendor categories requiring BAAs
- **EHR & Cloud Hosting**: Primary EHR vendor, encrypted nightly backup vault, and Direct Secure Messaging gateway.
- **Diagnostic & Pharmacy Interfaces**: NorthSound Diagnostics Lab (`scan-signed-baa-labcorp-example`), regional radiology portals, and CoverMyMeds e-PA exchange.
- **Communications & Access**: CloudFax EHR Bridge (`CFX-INBOUND-01`), LanguageBridge interpreter services, and HIPAA-compliant patient SMS reminder service.
- **AI & Analytics Services**: Any LLM inference endpoint or transcription service processing clinic data must either be covered by a signed BAA with zero-data-retention guarantees OR be strictly isolated to zero-PHI policy corpora with `ATLAS_TRACE_CONTENT=0` enforced in production.

### 11.2 Annual vendor security review
Before onboarding or renewing a Business Associate, Samir Haddad (EHR Analyst) and Hannah Osei verify: (a) current SOC 2 Type II or HITRUST certification, (b) TLS 1.3 encryption in transit and AES-256 encryption at rest, (c) MFA enforcement for all vendor support accounts, (d) immutable audit logging retained for 6 years, and (e) clear data-destruction obligations upon contract termination.

## 12. De-identification standards (Safe Harbor vs Expert Determination)
When clinic leadership, quality-improvement teams, or external researchers request aggregate analytics (such as clinic no-show trends by site, interpreter demand by language, or prior-auth turnaround SLAs), data must be de-identified under **HIPAA Safe Harbor (45 CFR 164.514(b)(2))** before leaving the EHR trust boundary.

### 12.1 Safe Harbor 18-identifier removal checklist
All 18 identifiers of the individual (and of relatives, employers, or household members) must be stripped:
1. Names (first, middle, last, initials in small cohorts);
2. Geographic subdivisions smaller than a state (street address, city, county, precinct, full ZIP code — only the first 3 digits of ZIP may remain if the combined area has > 20,000 population);
3. All elements of dates (except year) directly related to an individual (birth date, admission date, visit date, discharge date, death date) and all ages over 89 (grouped into a single 90+ category);
4. Telephone numbers and fax numbers;
5. Email addresses;
6. Social Security numbers;
7. Medical Record Numbers (MRNs, including synthetic `SYN-xxxxxx` patterns in training environments);
8. Health plan beneficiary numbers and member IDs;
9. Account numbers and claim tracking numbers linked to individuals;
10. Certificate/licence numbers;
11. Vehicle identifiers and serial numbers;
12. Device identifiers and serial numbers;
13. Web URLs and IP addresses;
14. Biometric identifiers (fingerprints, voiceprints);
15. Full-face photographs and comparable images;
16. Any other unique identifying number, characteristic, or code (including free-text clinical notes that inadvertently mention spouse names, rare occupations, or callback numbers).

Free-text fields (`notes`, call transcripts, chat logs) are **never** considered Safe Harbor de-identified merely because structured columns were dropped; they must either be excluded from analytics exports or scrubbed with validated automated redaction plus human spot-check.

## 13. Subpoenas, law enforcement requests, and legal disclosures
Front-desk staff, nurses, and billing coordinators must **never** release medical records directly to attorneys, process servers, insurance investigators, or law enforcement officers without Privacy Office review (`sop-subpoena-legal-requests`).
- **Court Order signed by a Judge or Magistrate**: Mandatory disclosure, strictly limited to the exact records and date range specified in the signed order.
- **Attorney-issued Subpoena (no judge signature)**: **Do not release** unless accompanied by (a) a valid HIPAA-compliant written patient authorization signed by the patient, OR (b) satisfactory written assurances under 45 CFR 164.512(e) that the requesting attorney gave the patient written notice and time to object (or secured a qualified protective order).
- **Mandatory Public Health & Safety Reporting**: Permitted without patient authorization where required by state law (reportable communicable diseases to County Public Health, suspected child or vulnerable-adult abuse, or imminent threat of serious harm to self or others). Every such disclosure must be logged in the EHR Accounting of Disclosures ledger.

## 14. AI Assistant (Atlas) Privacy & Security Guardrails
Larchmere deploys the Atlas Staff Assistant exclusively for **policy Q&A, read-only aggregate operational queries, and bounded workflow drafts**. All workforce members must obey five non-negotiable rules when using Atlas:
1. **Zero PHI in prompts**: Never type or paste a patient's name, date of birth, MRN, phone number, or home address into Atlas. Ask general policy questions ("What is Cascadia's PT requirement for lumbar MRI?") rather than patient-specific questions.
2. **Trace content disabled**: `ATLAS_TRACE_CONTENT=0` is locked in production configuration so that if a staff member accidentally types PHI into a prompt, raw prompt and response bodies are never written to observability logs or trace stores.
3. **Role-gated retrieval**: Atlas authenticates every user against Larchmere's 7 ACL groups (`staff`, `clinical`, `billing`, `prior-auth`, `pharmacy`, `privacy`, `admin`) and enforces deny-by-default filtering before chunks ever reach the model context. Uncredentialed agency temps (`[]`) receive an automatic refusal.
4. **Structured SQL isolation**: Operational counts (open PAs, denied claims, daily visit volume) execute exclusively through pre-approved parameterised views in `queries.yaml` that return aggregate metrics with zero patient names or DOBs. Free-form text-to-SQL is disabled.
5. **Autonomy tier boundaries**: Atlas may read policies (T0) and draft templates or checklists (T1), may create internal non-clinical work-queue items only with idempotency keys (T2), requires explicit human approval for external payer submissions or patient notices (T3), and **hard-refuses** any medication order change, controlled-substance prescription, chart deletion, or unapproved PHI export (T4).

## 15. Worked HIPAA privacy scenarios for clinic staff

### Scenario 1: Spouse calling for lab results
A caller claiming to be a patient's husband calls Main Clinic asking whether his wife's thyroid lab results are back.
- **Wrong action**: Confirming "Yes, her labs came back yesterday and look normal" before checking consent.
- **Correct action**: Verify whether the caller is listed as an authorised representative in the EHR privacy banner. If not, neither confirm nor deny that the wife is a patient, explain politely that clinic policy requires documented patient consent, and invite the patient to call directly or check the patient portal.

### Scenario 2: Misdirected outbound referral fax
A coordinator at Eastside Annex notices that a 4-page cardiology referral fax was sent to an external orthopaedics clinic's fax number due to a transposed last digit.
- **Correct action**: Report immediately to `privacy@larchmere.example` (within 2 hours). Call the receiving clinic's privacy contact, confirm they are a HIPAA-covered entity, request immediate shredding/deletion of the fax, obtain a signed destruction attestation, and log the 4-factor risk assessment in the Privacy Incident Register.

### Scenario 3: Accidental PHI pasted into `#front-desk` chat
A new coordinator pastes a patient's full name, DOB, and MRN into `#front-desk` asking for an interpreter swap.
- **Correct action**: Delete the message from Slack immediately, move the scheduling request to an EHR Scheduling Note, notify Hannah Osei within 2 hours so the workspace retention log can be purged, and review Approved vs Prohibited Channels (§5) at the next morning huddle.

### Scenario 4: Uncredentialed agency temp requesting Atlas login
Jordan Blake (`temp`, agency float) arrives on Day 1 and asks a coworker to share their Atlas or EHR login while HR finishes background clearance.
- **Correct action**: Refuse credential sharing immediately (strictly prohibited under HIPAA Security Rule 45 CFR 164.312(a)(2)(i)). Agency temps remain in empty ACL group `[]` with zero EHR or Atlas access until all four onboarding gates (background check, HIPAA training, confidentiality agreement, supervisor sign-off) are completed and verified by Admin.

## 16. Annual training, audits, and documentation retention
- **Onboarding & Annual Training**: Every workforce member completes HIPAA Privacy & Security training prior to receiving EHR/Atlas credentials and renews annually by October 31.
- **Technical Safeguards Audit**: Samir Haddad reviews EHR access logs, failed RBAC attempts, MFA compliance, and encrypted workstation inventory monthly; Hannah Osei audits 100% of Break-the-Glass events within 5 business days.
- **Six-Year HIPAA Retention**: All privacy policies, signed BAAs, workforce training rosters, 4-factor breach risk assessments, sanction records, and EHR access audit logs are retained in immutable storage for a minimum of **6 years** from creation or last effective date (`pol-retention-schedule-2026`).

## 17. HIPAA Security Rule Safeguards Matrix (Administrative, Physical, Technical)
In addition to the Privacy Rule, Larchmere Community Clinic implements all mandatory and addressable specifications of the HIPAA Security Rule (45 CFR Part 164, Subpart C) across Main Clinic, Eastside Annex, and Harborview Satellite. Samir Haddad (EHR Analyst) and Hannah Osei (Privacy Officer) review this matrix during the annual Security Risk Analysis (SRA) each October.

### 17.1 Administrative safeguards (45 CFR 164.308)
- **Annual Security Risk Analysis (SRA)**: Comprehensive asset inventory, threat/vulnerability scoring, and remediation tracking across EHR servers, clinic Wi-Fi, CloudFax bridges, iPad VRI carts, and AI assistant gateways.
- **Workforce Clearance & Termination**: New hires and contractors pass four onboarding gates before receiving any active account. Upon voluntary or involuntary separation, HR notifies IT/Admin immediately; EHR, email, VPN, and Atlas tokens are revoked within **1 hour** of involuntary termination and by 17:00 Pacific on the final day of voluntary departure.
- **Contingency & Downtime Operations**: Encrypted nightly database backups are replicated to an immutable off-site vault with monthly restore drills. Each clinic site maintains an encrypted 7:00 AM daily downtime schedule binder (`runbook-ehr-downtime`) locked in the nurse manager's cabinet.

### 17.2 Physical safeguards (45 CFR 164.310)
- **Facility Access Controls**: Badge-restricted clinical corridors, locked server closets with environmental and door-open sensors, and signed visitor escorts for all external maintenance technicians.
- **Workstation Use & Positioning**: All reception monitors at Main Clinic, Eastside Annex, and Harborview Satellite carry 3M privacy filters angled away from patient check-in windows. Exam-room workstations auto-lock after **2 minutes** of inactivity (reception workstations after **3 minutes**).
- **Device & Media Disposal**: Decommissioned laptops, clinic tablets, and printer hard drives undergo NIST SP 800-88 cryptographic erasure or certified physical shredding by a BAA-covered electronics recycler, with serial-numbered Certificates of Destruction filed for 6 years.

### 17.3 Technical safeguards (45 CFR 164.312)
- **Unique User Identification & MFA**: Shared logins are strictly prohibited. Every clinician, nurse, billing coordinator, and administrator authenticates with a unique username plus phishing-resistant hardware or authenticator-app MFA.
- **Audit Controls & Integrity**: All EHR chart views, order sign-offs, portal releases, RBAC denials, and Break-the-Glass events emit append-only JSONL logs with explicit UTC RFC 3339 timestamps (`Z`) forwarded to Larchmere's immutable SIEM archive.
- **Transmission Security**: TLS 1.3 is enforced on all external portals, Direct Secure Messaging relays, HL7 lab feeds, and API connections. Legacy unencrypted FTP, Telnet, and SMTP-without-TLS are blocked at the clinic firewall.

## 18. Notice of Privacy Practices (NPP) and Patient Privacy Rights
At initial registration—and whenever material changes occur—front-desk staff provide every patient with Larchmere's **Notice of Privacy Practices (NPP)** in plain English, Spanish, Vietnamese, Cantonese, or Somali (with LanguageBridge interpreter support when needed) and record written or electronic acknowledgement in the EHR.

Patients hold six enforceable federal privacy rights that all staff must recognise and route promptly:
1. **Right of Access (45 CFR 164.524)**: Inspect or receive an electronic or paper copy of their designated record set within **30 calendar days** (first copy per calendar year free of charge).
2. **Right to Request Amendment (45 CFR 164.526)**: Submit a written request to correct inaccurate or incomplete clinical documentation. Larchmere must act within **60 calendar days** (either appending an addendum or issuing a written denial explaining the patient's right to file a statement of disagreement).
3. **Right to an Accounting of Disclosures (45 CFR 164.528)**: Request a list of non-TPO (non-treatment, payment, or healthcare operations) disclosures made during the prior **6 years** (such as public-health reports or court-ordered disclosures). First accounting in any 12-month period is free.
4. **Right to Request Restrictions (45 CFR 164.522(a))**: Patients may ask Larchmere not to share specific visit details with a health plan when the patient pays **out-of-pocket in full** at the time of service; Larchmere **must honour** this out-of-pocket restriction.
5. **Right to Confidential Communications (45 CFR 164.522(b))**: Patients may specify an alternative mailing address or phone number (for example, adolescents or survivors of domestic violence). Front desk sets the confidential-contact flag in the EHR banner immediately.
6. **Right to File a Complaint**: Patients may complain to Hannah Osei (`privacy@larchmere.example`, 206-555-0119) or directly to the U.S. Department of Health and Human Services Office for Civil Rights (OCR) without any fear of retaliation or impact on their medical care.

## 19. Telehealth, Patient Portal, and SMS Communication Privacy Rules
Modern outpatient care relies heavily on digital channels that introduce distinct privacy risks:
- **Telehealth Video Visits**: Clinicians must conduct video visits from a private enclosed room with doors closed and headphones worn so waiting-room visitors cannot overhear consultations. Only Larchmere's BAA-covered EHR telehealth module is approved; consumer FaceTime, WhatsApp, or personal Zoom accounts are prohibited. Written or electronic telehealth consent must be documented in the EHR prior to the visit (`sop-telehealth-consent` conflict resolved by Privacy Office directive).
- **Patient Portal Messaging & Proxy Access**: Normal laboratory results release to the patient portal within **3 business days** (`pol-lab-results-2026`); abnormal or sensitive results require clinician telephone or in-person contact before portal release. Proxy access for parents of minors aged 13–17 is automatically restricted in accordance with state adolescent confidentiality law covering reproductive health, STI testing, and behavioural health.
- **Appointment Reminder SMS**: Automated SMS reminders contain **minimum-necessary data only** (clinic name, appointment date/time, and confirmation link). SMS messages must **never** include diagnosis names, specialty clinic labels (e.g. "Behavioural Health" or "Oncology"), lab results, or medication names.

## 20. Sensitive Records (42 CFR Part 2, HIV, and Psychotherapy Notes)
Certain clinical records carry heightened federal and state protections beyond baseline HIPAA rules:
- **Psychotherapy Notes (45 CFR 164.501)**: Separate process notes kept by a behavioural-health clinician analysing the contents of a counselling session are segregated from the general medical record and require a **separate, specific written patient authorization** before disclosure—even for payer prior authorizations or routine specialist referrals.
- **Substance Use Disorder Records (42 CFR Part 2)**: Records originating from federally assisted substance-use disorder programs cannot be redisclosed without explicit Part 2 consent containing the federal prohibition-on-redisclosure notice.
- **HIV / STI and Genetic Information**: Protected under state confidentiality statutes and GINA; never include in non-clinical billing correspondence or general referral cover sheets unless clinically required and authorised.

## 21. Privacy Incident Response Playbook (First 24 Hours)
When any workforce member reports a suspected privacy or security incident to `privacy@larchmere.example` or extension 4119, the Privacy Officer and EHR Analyst follow a fixed 24-hour containment sequence:
- **Hour 0–2 (Triage & Containment)**: Open a numbered Privacy Incident Ticket (`PRIV-YYYY-NNN`). Isolate affected accounts, purge accidental Slack/Teams messages from workspace logs, recall/revoke misdirected portal shares, or remotely wipe lost clinic laptops/tablets.
- **Hour 2–8 (Fact-Finding & Forensic Preservation)**: Pull UTC-normalised EHR audit logs, CloudFax transmission receipts, and email gateway logs. Interview involved staff in a non-punitive fact-finding call to establish exact scope (how many patients, which identifiers, who received the data).
- **Hour 8–24 (Mitigation & 4-Factor Assessment)**: Contact unintended recipients (especially other covered entities) to secure written destruction/non-use attestations. Complete the initial 4-factor breach risk assessment memo and brief the Medical Director (Dr. Elena Kowalski) on whether statutory 60-day patient and HHS OCR notifications are triggered.
- **Day 5–14 (Root Cause & Preventive Action)**: Deliver targeted staff coaching, update technical guardrails (such as ingest ACL lint rules or fax speed-dial verification), and close the incident in the 6-year Privacy Compliance Register.

## 22. Appendix — Annual HIPAA Self-Audit Checklist for Clinic Site Leads
Every October, site leads across Main Clinic, Eastside Annex, and Harborview Satellite complete and sign this verification checklist with Hannah Osei and Samir Haddad:
- **Reception & Lobby**: 3M privacy filters intact on all check-in monitors; zero printed daily schedules visible from patient check-in windows; cross-cut shred bins locked and emptied weekly by BAA-covered vendor.
- **Identity Verification**: Random mystery-caller check confirms 100% of front-desk staff verify full legal name + date of birth before acknowledging patient status.
- **Workstations & Mobile Carts**: Exam-room desktops auto-lock at 2 minutes; LanguageBridge iPad VRI carts encrypted with MDM remote-wipe enabled and stored in locked charging cabinets overnight.
- **Channel Hygiene**: Zero patient names, DOBs, or MRNs in `#front-desk`, `#clinical-huddle`, `#billing-denials`, or `#prior-auth-ops`; all off-system Excel patient trackers retired.
- **Break-the-Glass & RBAC**: 100% of BTG events audited within 5 business days; all departed staff and uncredentialed agency temps verified inactive or in empty ACL group `[]`.
- **Atlas AI Guardrails**: Confirmed `ATLAS_TRACE_CONTENT=0` in production, `permission_leaks == 0` in CI eval gate, and BAA-covered inference active.



