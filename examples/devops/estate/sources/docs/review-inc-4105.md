---
id: review-inc-4105
title: 'INC-4105: blameless review of refresh latency'
kind: postmortem
owner: identity team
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
Customers in central had trouble trying to refresh a session. Severity: Sev2. Impact began 2026-12-06T09:15:00Z and lasted 28 minutes. The service was token-service.

## What happened
CHG-8105 reached the central ring as DEP-6105, revision 26.12.6, at 2026-12-06T08:58:00Z. A cache miss sent every worker to the same metadata reader. The first failed customer check for token-service was at 09:15 UTC, not the moment of deployment.

## Action register
Action: jitter the metadata refresh schedule in the canary test. Accountable role: identity platform steward. Due: 2026-12-23. Evidence for closure: a test run on the affected ring with an independent check to compare the active key version on both rings.

## Timeline receipt
| Event | UTC | Evidence |
|---|---|---|
| Release reached central | 2026-12-06T08:58:00Z | DEP-6105 |
| Customer impact started | 2026-12-06T09:15:00Z | INC-4105 |
| Recovery observed | 2026-12-06T09:43:00Z | 28 minutes of impact |

## A false lead the review retained
A successful refresh using cached metadata first made the team suspect the caller. The second sample started a worker without a warm cache; its request reached the shared metadata reader alongside the other refreshes. The panel kept the early hypothesis and the later evidence as separate entries. Reviewers do not need token contents to compare key versions. The next canary test must exercise cold and warm cache paths without logging session material.
