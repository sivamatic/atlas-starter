---
id: review-inc-4106
title: 'INC-4106: blameless review of oldest queued job age'
kind: postmortem
owner: data platform team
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
defects: []
---
## Customer impact
Customers in west had trouble trying to download an order report. Severity: Sev2. Impact began 2026-12-07T09:18:00Z and lasted 30 minutes. The service was report-worker.

## What happened
CHG-8106 reached the west ring as DEP-6106, revision 26.12.7, at 2026-12-07T09:00:00Z. Large backfills occupied the small interactive work slots. The first failed customer check for report-worker was at 09:18 UTC, not the moment of deployment.

## Action register
Action: add an interactive fixture during a large backfill rehearsal. Accountable role: reporting duty steward. Due: 2026-12-24. Evidence for closure: a test run on the affected ring with an independent check to measure queue age by customer rather than depth.

## Timeline receipt
| Event | UTC | Evidence |
|---|---|---|
| Release reached west | 2026-12-07T09:00:00Z | DEP-6106 |
| Customer impact started | 2026-12-07T09:18:00Z | INC-4106 |
| Recovery observed | 2026-12-07T09:48:00Z | 30 minutes of impact |

## What recovery looked like to a small customer
The aggregate completed-jobs graph rose during the incident because large backfills were still running. That made adding more general workers an attractive but untested intervention. A tiny interactive fixture remained queued. The customer-impact check ended only after an interactive job became downloadable and the oldest interactive age fell. Future release evidence must identify the scheduler class and the age of the oldest waiting job; a total queue count is not enough.
