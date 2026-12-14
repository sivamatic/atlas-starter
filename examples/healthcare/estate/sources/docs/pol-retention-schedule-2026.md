---
id: pol-retention-schedule-2026
title: Medical, billing, and audit record retention schedule (2026)
kind: policy
owner: privacy-office
version: "2026.1"
effective: 2026-03-01
status: current
supersedes: ""
acl: staff, privacy, admin
render:
  - md
  - wiki-html
defects: []
---
## Retention periods by record class
| Record Class | Minimum Retention Period | Storage & Destruction |
|---|---|---|
| Adult medical records (EHR notes, labs, imaging, referrals) | 7 years from date of last encounter | Encrypted EHR archive; certified destruction |
| Paediatric medical records | Until patient turns age 21, OR 7 years from last encounter (whichever is longer) | Encrypted EHR archive |
| Billing claims, 835 ERAs, prior-auth packets, sliding-fee apps | 7 years from final claim adjudication | Revenue cycle archive |
| HIPAA policies, BAAs, training logs, EHR access audit logs | 6 years from date of creation or last effective date (45 CFR 164.530(j)) | Immutable compliance vault |
| Nurse triage & patient-access call recordings / transcripts | 90 days active; 3 years encrypted cold storage (PHI redacted for QA) | Encrypted WORM bucket |

## Legal hold override
Whenever litigation, a payer audit, or a regulatory inquiry is anticipated, the Privacy Officer issues a written Legal Hold suspending scheduled destruction for all covered records until lifted in writing.
## Mandatory retention periods by record category
Larchmere Community Clinic maintains structured retention schedules complying with HIPAA (45 CFR 164.530(j)), Medicare/Medicaid Conditions of Participation, and state medical-records statutes:
- **Adult medical records & EHR encounters**: **7 years** from the date of last clinical encounter (or longer if required by active litigation hold).
- **Paediatric medical records (minors)**: Retain until the patient reaches **age 21** OR **7 years** from last encounter, whichever is longer.
- **Prior authorization determinations, 837/835 claims, and payer audit files**: **7 years** from final claim adjudication or audit closure.
- **HIPAA compliance documentation** (privacy policies, signed BAAs, workforce training logs, 4-factor breach risk assessments, Accounting of Disclosures, and immutable EHR access/Break-the-Glass audit logs): **6 years** from creation or last effective date.
- **Destruction protocol**: Expired paper charts are cross-cut shredded by a BAA-covered vendor with Certificates of Destruction retained permanently; expired electronic archives undergo NIST SP 800-88 cryptographic erasure.

## Worked retention case
**Scenario**: During an October 2026 storage cleanup, an admin asks Samir Haddad whether 2021 EHR Break-the-Glass audit logs and 2021 paediatric encounter notes for a child born in 2014 can be purged.
1. Hannah Osei and Samir check `pol-retention-schedule-2026`: the 2021 BTG audit logs must be retained for **6 years** (eligible for purge no earlier than 2027), and the 2014-born child's records must be retained until **age 21 (2035)**.
2. Both archives remain locked in immutable storage; zero premature deletion occurs.
