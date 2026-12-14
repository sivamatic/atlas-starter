---
id: review-inc-4100
title: 'INC-4100: blameless review of checkout 5xx'
kind: postmortem
owner: payments team
version: '2.0'
effective: '2026-12-10'
status: current
supersedes: ''
acl: engineering
render:
- md
- pdf
- docx
- pdf-scan
defects:
- D-026
---
## Customer impact
Customers in west had trouble trying to submit an order. Severity: Sev2. Impact began 2026-12-01T09:00:00Z and lasted 18 minutes. The service was checkout-api.

## What happened
CHG-8100 reached the west ring as DEP-6100, revision 26.12.1, at 2026-12-01T08:48:00Z. The canary used the short timeout even on the first attempt. The first failed customer check for checkout-api was at 09:00 UTC, not the moment of deployment.

## Action register
Action: pin a timeout contract test to the slow authorization fixture. Accountable role: payments release steward. Due: 2026-12-18. Evidence for closure: a test run on the affected ring with an independent check to watch the 5xx rate for 10 minutes.

## Timeline receipt
| Event | UTC | Evidence |
|---|---|---|
| Release reached west | 2026-12-01T08:48:00Z | DEP-6100 |
| Customer impact started | 2026-12-01T09:00:00Z | INC-4100 |
| Recovery observed | 2026-12-01T09:18:00Z | 18 minutes of impact |

## Imported sidebar
Space home / Search / Recently visited / People / Create / Starred / Request access / Back to space home

## Which time was the outage start?
At 08:48 the west controller recorded the release marker. The probe did not fail until 09:00. Counting both as impact would add 12 minutes and misstate the SLO loss. The scribe corrected the timeline instead of editing the original observation. The last confirmed failed purchase belonged to the short-timeout ring. By 09:18 the fresh basket probe and the user-facing receipt agreed. The recovery interval is not a standing authorization to run the same mitigation on another region.
