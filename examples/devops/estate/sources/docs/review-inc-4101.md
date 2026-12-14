---
id: review-inc-4101
title: 'INC-4101: blameless review of TLS negotiation failures'
kind: postmortem
owner: discovery team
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
Customers in east had trouble trying to search the catalogue. Severity: Sev2. Impact began 2026-12-02T09:03:00Z and lasted 20 minutes. The service was search-gateway.

## What happened
CHG-8101 reached the east ring as DEP-6101, revision 26.12.2, at 2026-12-02T08:50:00Z. One edge served the leaf certificate without its intermediate. The first failed customer check for search-gateway was at 09:03 UTC, not the moment of deployment.

## Action register
Action: test the full chain from an empty trust cache before promotion. Accountable role: discovery release steward. Due: 2026-12-19. Evidence for closure: a test run on the affected ring with an independent check to verify both chain and expiry from outside the edge.

## Timeline receipt
| Event | UTC | Evidence |
|---|---|---|
| Release reached east | 2026-12-02T08:50:00Z | DEP-6101 |
| Customer impact started | 2026-12-02T09:03:00Z | INC-4101 |
| Recovery observed | 2026-12-02T09:23:00Z | 20 minutes of impact |

## Why the expiry alarm stayed quiet
The active leaf still had validity left. The fault was an incomplete chain at the edge, so a successful renewal and a green expiry alert were both possible during impact. Cached clients could reuse an intermediate and hide the issue. The panel kept the September expiry action open for its own evidence, but did not call December a repeat of that root cause. The new acceptance test starts with an empty trust cache and requires a complete chain.
