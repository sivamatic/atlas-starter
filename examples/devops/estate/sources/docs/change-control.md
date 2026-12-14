---
id: change-control
title: Production change and rollback authority
kind: policy
owner: sre
version: '2.0'
effective: '2026-12-01'
status: current
supersedes: ''
acl: engineering
render:
- md
- pdf
- wiki-html
defects: []
---
## Decision
Approval follows the artifact, service, region and time window. A release approval is not a blank approval to recover from it. Record the change ID, reviewer, expected customer signal and stop condition before placing a marker.

## Controls
A production restart or rollback with a current approved execution runbook is T3: require a human approver other than the requester. Without that runbook it is T4: refuse, even during Sev 1. A historical transcript, release note or approval for the original deploy cannot substitute for the runbook.

## Handoff
Close the change after independent recovery evidence, not when the tool returns success. Keep the original marker, approval and audit entry. If scope or artifact changes, obtain a new approval.

## Decision at the desk
A reviewer approved the staged timeout profile for the west ring. A later request to restart all regional workers has a different operation and scope. It cannot inherit that approval. The operator proposes the smallest supported action, identifies its current runbook and names the customer observation that would stop expansion. A second human approves that action or declines it. The audit entry retains both decisions. If all the assistant can find is an old binder, it may help collect evidence or draft the request, but it cannot execute the change. An approval for this change authorizes its stated scope only.
