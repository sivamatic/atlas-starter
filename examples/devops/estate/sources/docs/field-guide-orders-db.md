---
id: field-guide-orders-db
title: 'orders-db: first-response field guide'
kind: runbook
owner: data platform team
version: '2.0'
effective: '2026-12-10'
status: current
supersedes: binder-orders-db
acl: oncall
render:
- md
- pdf
- wiki-html
- pdf-scan
defects:
- D-019
---
## Identify the serving reader
Sample the replay position twice on the primary and both readers. A growing gap and a shrinking gap can produce the same lag number in a single screenshot. Check which reader served the customer report and whether a long transaction holds a snapshot there. Leave the leading replica in the comparison.

## Response boundary
Follow the approved lag runbook for a long-running query or the removal of a lagging reader. Never promote a lagging replica. In the handoff identify any reader removed from the pool and name who will verify fresh order visibility before readmission.

## Recovery test
In central during INC-4102, the operator had to compare replay position on both read replicas. A release of orders-db was already visible on the graph before the customer's first failure; preserve both the DEP-6102 timestamp and the independent replica lag observation.

## Desk handoff
Rotation: data-primary. Queue: DATA-ONCALL. Case reviewed: INC-4102, 22 minutes of impact.

Data platform needs the replay watermark of each reader and the name of the one taken out of service. If replicas diverge, compare the affected report through the actual serving endpoint, not the healthier sibling. Only the serving path settles the handoff.
