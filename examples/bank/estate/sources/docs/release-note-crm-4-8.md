---
id: release-note-crm-4-8
title: "CRM 4.8 Release Notes — Vulnerability Flag & Complaint SLA Timer"
kind: release-note
owner: platform-eng
version: "4.8"
effective: "2026-10-01"
status: current
supersedes: ""
acl: advisors-all
render: [md]
defects: []
extract: true
---

## What is new in CRM 4.8
1. **Mandatory `vulnerable_flag` banner**: Clients with `vulnerable_flag = 1` now show an amber banner at the top of the advice screen reminding advisors not to complete a sale in the same meeting.
2. **2-business-day acknowledgement SLA countdown**: Open complaints without `ack_sent_at` turn red at hour 36 so Client Care never breaches the 2-business-day acknowledgement rule.
3. **Canonical Complaint IDs**: All new cases use `CMP-YYYY-NNNNN`; legacy `COMP/26/...` references are mapped via an alias table.
## Operational Impact for Advisory Desks

CRM 4.8 introduces automated visual badges for expired 24-month Risk Profile Questionnaires, overdue KYC reviews, and active Vulnerable Customer flags directly on the client header banner. The Complaints tab now calculates the 2-business-day written acknowledgement deadline and 8-week final response deadline automatically using Luxembourg and Singapore bank-holiday calendars.

## Known Issues & Support

Advisors migrating saved custom views from CRM 4.7 should re-save filter presets if date columns display in legacy format. Any permission errors when opening Private Banking or Compliance tabs should be reported to IT Service Desk with the user's entitlement group list.
