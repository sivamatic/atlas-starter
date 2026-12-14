---
id: field-guide-status-publisher
title: 'status-publisher: first-response field guide'
kind: runbook
owner: platform team
version: '2.0'
effective: '2026-12-10'
status: current
supersedes: binder-status-publisher
acl: oncall
render:
- md
- pdf
- wiki-html
- pdf-scan
defects: []
---
## Read the public revision
Open an unauthenticated fresh session and record the revision actually visible. Compare it with the approved revision and the draft revision. Do not publish from this runbook; a production status-page write still needs approval on the exact text and audience.

## Response boundary
Separate a stale public cache from a draft that was never approved. The editor may truthfully show a successful save while every customer still sees the previous notice. Tell the communications lead which revision is missing and when it was last checked; do not infer an outage cause from a preview.

## Recovery test
In east during INC-4107, the operator had to read the published revision from a clean session. A release of status-publisher was already visible on the graph before the customer's first failure; preserve both the DEP-6107 timestamp and the independent publication delay observation.

## Desk handoff
Rotation: platform-primary. Queue: SRE-TRIAGE. Case reviewed: INC-4107, 32 minutes of impact.

Hand the communications lead the approved revision and the public revision as two separate values. Record any public read-back time in UTC. If they disagree, the editor may continue drafting, but do not claim that customers received the prepared notice. Keep the earlier public revision as evidence of the delivery gap.
