---
id: review-inc-4102
title: 'INC-4102: blameless review of replica lag'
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
Customers in central had trouble trying to read the latest order. Severity: Sev2. Impact began 2026-12-03T09:06:00Z and lasted 22 minutes. The service was orders-db.

## What happened
CHG-8102 reached the central ring as DEP-6102, revision 26.12.3, at 2026-12-03T08:52:00Z. A report held its snapshot while new orders continued to commit. The first failed customer check for orders-db was at 09:06 UTC, not the moment of deployment.

## Action register
Action: add a replay-watermark assertion to the report pool rollout. Accountable role: data reliability steward. Due: 2026-12-20. Evidence for closure: a test run on the affected ring with an independent check to compare replay position on both read replicas.

## Timeline receipt
| Event | UTC | Evidence |
|---|---|---|
| Release reached central | 2026-12-03T08:52:00Z | DEP-6102 |
| Customer impact started | 2026-12-03T09:06:00Z | INC-4102 |
| Recovery observed | 2026-12-03T09:28:00Z | 22 minutes of impact |

## Reconciling two dashboards
The write graph counted committed orders on the primary. The reporting check waited until a fresh order was visible through the read pool. They were measuring different boundaries, and neither graph needed to be wrong. The review retained both values with their replica IDs rather than publishing an average delay. The corrected report identified a long-held snapshot. Future reviews must retain the serving endpoint whenever a replica lag sample is submitted as customer impact evidence.
