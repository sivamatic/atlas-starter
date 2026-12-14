---
id: runbook-btg-audit-review
title: Runbook - Investigating EHR Break-the-Glass (BTG) audit alerts
kind: runbook
owner: privacy-office
version: "2026.2"
effective: 2026-09-30
status: current
supersedes: ""
acl: staff, clinical
render:
  - wiki-html
  - md
defects:
  - D-036
---
## Alert ingestion
Every EHR Break-the-Glass event writes a JSON record to the immutable `ehr_audit` log stream (`event_type: break_the_glass`) and pages the Privacy Officer within 15 minutes. Note: audit log timestamps from the EHR backend are emitted in UTC (`Z`), whereas clinic shift rotas are in Pacific time (`America/Los_Angeles`).

## 5-business-day investigation checklist
1. Pull the staff member's shift schedule and assigned patient panel for the date of the BTG event.
2. Verify whether an active encounter, phone triage call, or cross-coverage emergency justified opening the restricted chart.
3. Check for high-risk indicators: surname match with the staff member, access outside scheduled shift hours (00:00-05:00 local time), or viewing > 5 restricted charts in 10 minutes.
4. Interview the staff member's supervisor if no treatment relationship is evident.
5. Document findings in the Privacy Case Log; if unauthorised access is confirmed, trigger the HIPAA 4-factor breach assessment (`pol-breach-notification-2026`).
## Weekly 5-business-day audit procedure (`privacy` / `admin`)
Every Monday by 10:00 Pacific, Privacy Officer Hannah Osei pulls the prior week's Break-the-Glass (`break_the_glass`) events from the UTC-normalised EHR audit vault and reconciles 100% of entries within **5 business days**:
1. **Encounter match**: Confirm the accessed MRN had an active same-day scheduled visit, walk-in triage encounter, on-call panic-lab callback, or documented cross-coverage handoff with the accessing clinician.
2. **Justification code review**: Verify the free-text clinical reason matches one of Larchmere's approved emergency codes (`ACUTE_CHEST_PAIN_CROSS_COVERAGE`, `ON_CALL_CRITICAL_LAB_CALLBACK`, `EMERGENCY_BEHAVIOURAL_HANDOFF`, `UNASSIGNED_WALKIN_URGENT_CARE`).
3. **Unexplained access escalation**: Any chart view lacking a treatment relationship (especially employee, VIP, or family charts) triggers immediate Tier 3 investigation, manager interview, and HIPAA 4-factor breach risk assessment.
