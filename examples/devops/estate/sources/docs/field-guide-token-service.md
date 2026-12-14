---
id: field-guide-token-service
title: 'token-service: first-response field guide'
kind: runbook
owner: identity team
version: '2.0'
effective: '2026-12-10'
status: current
supersedes: binder-token-service
acl: oncall
render:
- md
- pdf
- wiki-html
- pdf-scan
defects: []
---
## Compare cold and warm metadata
Take one sample from an established worker and one from a worker that must fetch current signer metadata. For each, record ring, observed key version and reader latency. Do not paste the token or its signature into chat. A warm success does not clear a slow reader.

## Response boundary
Look for synchronized refreshes before changing the reader capacity. If the requests cluster on the same second, capture the schedule and affected ring. The older card recommends flushing all caches; that can turn a regional miss into a shared load spike. Escalate the current evidence to identity instead.

## Recovery test
In central during INC-4105, the operator had to compare the active key version on both rings. A release of token-service was already visible on the graph before the customer's first failure; preserve both the DEP-6105 timestamp and the independent refresh latency observation.

## Desk handoff
Rotation: identity-primary. Queue: IDENTITY-ONCALL. Case reviewed: INC-4105, 28 minutes of impact.

Identity needs the active key versions, first failing cold-read time and timing of clustered refresh attempts. A scrubbed trace that shows a reader timeout is enough. Never use a copied customer token as a diagnostic fixture. Record the cold worker's reader timeout separately from the warm worker's observed signer version.
