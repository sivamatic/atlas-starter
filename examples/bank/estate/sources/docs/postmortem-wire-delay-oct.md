---
id: postmortem-wire-delay-oct
title: "Postmortem: SEPA Outbound Batch Delay (14 October 2026)"
kind: postmortem
owner: payments-ops
version: "1.0"
effective: "2026-10-21"
status: current
supersedes: ""
acl: advisors-all
render: [md]
defects: []
extract: true
---

## Incident summary
On 14 October 2026 between 14:10 CET and 16:45 CET, 312 retail SEPA Credit Transfers queued for settlement were delayed by 1 business day due to an expired TLS certificate on the Luxembourg TARGET2 gateway connector. Zero funds were lost and SEPA Instant remained unaffected.

## Customer remediation
Payments Ops proactively refunded 18 late-payment fees (total 640 EUR) for affected clients. Advisors receiving enquiries about 14 October SEPA delays should log a `wire_delay` complaint if the client expresses dissatisfaction (`complaints`) and escalate any documented third-party late fee for automatic reimbursement.
## Root Cause & Remediation Actions

Post-incident engineering analysis confirmed that a malformed ISO 20022 character-set header in a batch payment file caused the downstream SEPA gateway to park 412 outbound retail transfers in manual repair status for four hours. Operations cleared the backlog by 18:45 CET the same day with same-day value dating preserved.

## Preventive Controls

Payments Engineering deployed automated schema pre-validation prior to gateway submission and added real-time queue-depth alerting at 50 parked items. Affected clients who incurred third-party late fees may submit documentary evidence for goodwill reimbursement under the standard Complaints Handling procedure.
