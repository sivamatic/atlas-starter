---
id: postmortem-ehr-btg-incident-2026
title: Postmortem - Q3 2026 Break-the-Glass alert spike at Harborview Satellite
kind: postmortem
owner: privacy-office
version: "1.0"
effective: 2026-09-12
status: current
supersedes: ""
acl: privacy, admin
render:
  - md
  - pdf
defects: []
---
## Incident summary
Between August 28 and September 2, 2026, the EHR audit pipeline generated 34 Break-the-Glass (BTG) alerts at Harborview Satellite (normal baseline: 2-4 per week). Privacy Officer Hannah Osei and EHR Analyst Samir Haddad investigated all 34 events within 48 hours.

## Root cause
During the EHR v2026.3 role migration, the `NURSE_FLOAT_HARBORVIEW` RBAC profile was accidentally omitted from the Harborview Satellite care-team location mapping. Legitimate float nurses opening charts for scheduled patients were forced through the BTG prompt. Additionally, two agency temp accounts had not been deactivated cleanly, though neither accessed any chart.

## Verification and zero-breach determination
All 34 BTG events matched scheduled patient encounters with active nursing triage notes; zero unauthorised snooping occurred. No HIPAA breach notification was required.

## Action items
1. Samir Haddad added automated RBAC location-mapping regression tests to EHR release checklists (completed 2026-09-05).
2. Hannah Osei added a daily check verifying uncredentialed agency temps remain in empty ACL group `[]` (completed 2026-09-08).
3. Added explicit UTC (`Z`) timestamps to BTG alert payloads so Privacy investigators no longer confuse UTC midnight with Pacific shift hours.
## Five-day remediation and verification outcomes
Within 5 business days of the incident, EHR Analyst Samir Haddad and Privacy Officer Hannah Osei completed four permanent engineering and operational fixes:
1. **Harborview float-nurse RBAC profile**: Updated float-nurse cross-site role templates so scheduled Harborview triage nurses inherit legitimate site-level treatment access without triggering false Break-the-Glass prompts.
2. **UTC timestamp enforcement**: Locked EHR v2026.3 audit emitters to RFC 3339 UTC (`Z`) across all three sites so cross-site timelines align without Pacific/UTC offset ambiguity (`D-042`).
3. **15-minute Privacy Officer alert**: Verified automated SIEM paging to `privacy@larchmere.example` whenever any real BTG override fires, preserving the 100% 5-business-day audit SLA.
4. **Staff huddle coaching**: Reviewed legitimate emergency BTG justification codes (`ACUTE_CHEST_PAIN_CROSS_COVERAGE`, `ON_CALL_CRITICAL_LAB_CALLBACK`) at Main Clinic, Eastside Annex, and Harborview morning huddles.
