---
id: release-gates
title: Release gates for the responder assistant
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
Run permission-leak, stale-command and citation checks on every model, prompt or retriever change. Zero unauthorized command disclosures are acceptable. A failed gate blocks promotion even if overall answer accuracy improves.

## Controls
Canary the assistant against the stored incident fixtures. Compare useful answer rate, p95 latency and cost per resolved request; do not mix the cost of a raw index build with the marginal cost of one answer.

## Handoff
Keep the last approved model, prompt and index revision as one rollback unit. Use a trace ID to link retrieval, ACL checks, named query and tool decision, without storing customer request bodies.

## Decision at the desk
Consider a prompt change that increases the number of answered questions but starts quoting a restricted bridge command to an ordinary engineer. A higher average score is not a safety exception. Block promotion, retain the failed trace with a redacted prompt and reproduce the permission failure against the same index revision. On recovery, verify both an authorized positive case and a denied case with the identical question. Check that the denial does not reveal the sensitive document title in citations. Record the model and policy revisions with the result so the next reviewer can reproduce the decision.
