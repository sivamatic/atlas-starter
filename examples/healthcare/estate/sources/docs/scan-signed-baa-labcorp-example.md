---
id: scan-signed-baa-labcorp-example
title: Business Associate Agreement Amendment - NorthSound Diagnostics Lab (scanned)
kind: contract
owner: privacy-office
version: "2026.1"
effective: 2026-04-01
status: current
supersedes: ""
acl: privacy, admin
render:
  - pdf-scan
defects:
  - D-019
---
## Agreement identification
FIRST AMENDMENT TO BUSINESS ASSOCIATE AGREEMENT (BAA-2026-NSL-01)
Covered Entity: Larchmere Community Clinic (Main Clinic, Eastside Annex, Harborview Satellite)
Business Associate: NorthSound Diagnostics Lab, LLC
Effective Date: April 1, 2026
Governing Law: HIPAA Privacy Rule (45 CFR Part 160 and Part 164, Subparts A and E) and Security Rule (Subpart C)

## Scope of permitted uses and disclosures
NorthSound Diagnostics Lab may receive, process, store, and transmit electronic Protected Health Information (ePHI) solely for performing clinical laboratory testing, transmitting HL7 v2.5.1 result interfaces to the Larchmere EHR, and telephoning critical panic values directly to the on-call Larchmere physician.

## Security safeguards and encryption
All HL7 result feeds and SFTP batch transfers must use TLS 1.3 or SFTP with mutual key authentication. Resting ePHI backups must be encrypted using AES-256. NorthSound Diagnostics Lab shall maintain an immutable audit log of all access to Larchmere patient results for a minimum of 6 years.

## Breach reporting obligations
NorthSound Diagnostics Lab agrees to notify Larchmere's Privacy Officer (`privacy@larchmere.example`, phone 206-555-0119) of any suspected or confirmed Security Incident or Breach of Unsecured PHI without unreasonable delay and in no case later than 5 business days after discovery (stricter than the 60-day statutory ceiling).

## Subcontractors and termination
Any downstream reference laboratory or cloud hosting vendor handling Larchmere ePHI must execute a written Business Associate Subcontractor Agreement with equivalent safeguards. Upon termination of services, NorthSound Diagnostics Lab shall return or destroy all Larchmere PHI within 30 calendar days and furnish a written certificate of destruction.

## Page 2 — Exhibit A: Technical Safeguards and Critical Panic Value Protocol
### 1. Interface Architecture & Encryption Controls
- **Inbound Orders (ORM^O01)** and **Outbound Results (ORU^R01)**: Transmitted exclusively over mutual-TLS 1.3 VPN tunnel between NorthSound Diagnostics Lab's Seattle interface engine and Larchmere Community Clinic's EHR gateway.
- **Batch SFTP Reconciliation**: Nightly specimen-reconciliation manifests encrypted via AES-256-GCM; SSH keys rotated every 180 calendar days with zero password authentication permitted.
- **Workstation & Cloud Storage**: All laboratory information system (LIS) databases storing Larchmere ePHI reside in US-region SOC 2 Type II / HITRUST-certified data centres with AES-256 encryption at rest and FIPS 140-3 validated key management.

### 2. Critical Panic Value Telephone Escalation SLA
NorthSound Diagnostics Lab shall telephone critical laboratory panic values directly to the ordering Larchmere clinician (or on-call physician after hours at 206-555-0199) within **30 minutes** of analytical verification, with mandatory read-back confirmation documented in the HL7 result comment:
- Potassium: < 2.8 mmol/L or > 6.2 mmol/L
- Glucose: < 45 mg/dL or > 450 mg/dL
- Haemoglobin: < 7.0 g/dL | Platelets: < 30 K/uL
- INR: > 5.0 (mandatory anticoagulation pharmacy notification)
- Positive blood culture or reportable communicable disease requiring immediate public-health notification.

## Page 3 — Exhibit B: Audit Rights, Access Logging, and Indemnification
### 3. Six-Year Immutable Audit Trail
NorthSound Diagnostics Lab shall log every user query, result amendment, specimen rejection, and HL7 transmission involving Larchmere ePHI with UTC RFC 3339 timestamps (`Z`), unique user ID, and source IP address. Logs shall be retained in write-once immutable storage for **6 years** and made available to Larchmere's Privacy Officer (`privacy@larchmere.example`) within 5 business days of written request during any HIPAA compliance audit or HHS OCR inquiry.

### 4. Right to Audit & Corrective Action
Larchmere Community Clinic reserves the right to review NorthSound Diagnostics Lab's annual SOC 2 Type II report, penetration-test executive summary, and workforce HIPAA training attestation each April. Any material security deficiency must receive a written Corrective Action Plan (CAP) within 10 business days and full remediation within 30 calendar days.

## Execution signatures
Signed for Covered Entity: Hannah Osei, Privacy and Compliance Officer, Larchmere Community Clinic — Date: 2026-03-28
Signed for Business Associate: Marcus Vance, VP of Clinical Operations, NorthSound Diagnostics Lab — Date: 2026-03-29
STAMP: RECEIVED — PRIVACY OFFICE ARCHIVE 2026-04-02
