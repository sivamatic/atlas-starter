---
id: field-guide-payment-gateway
title: 'payment-gateway: first-response field guide'
kind: runbook
owner: payments team
version: '2.0'
effective: '2026-12-10'
status: current
supersedes: binder-payment-gateway
acl: oncall
render:
- md
- pdf
- wiki-html
- pdf-scan
defects:
- D-021
---
## Classify the outcome
Separate a decline, an authorization and a timeout with an unknown outcome. For unknowns, look up the original logical payment reference in reconciliation. Ask for the aggregate bucket rather than card details. A burst of extra HTTP calls can come from the same few delayed references.

## Response boundary
Do not turn an ambiguous outcome into a second charge. Compare the active connector queue with the standby queue while the settlement batch is running. Give the payments team the number of unresolved references and the oldest age. Keep estimates about processor faults out of the public update.

## Recovery test
In west during INC-4103, the operator had to reconcile unknown outcomes before retry. A release of payment-gateway was already visible on the graph before the customer's first failure; preserve both the DEP-6103 timestamp and the independent authorization deadline misses observation.

## Desk handoff
Rotation: payments-primary. Queue: PAY-ONCALL. Case reviewed: INC-4103, 24 minutes of impact.

Record the unresolved reference count and the oldest outstanding age with the payments primary. Avoid communicating a definitive decline while the processor's delayed acknowledgement could still change the recorded outcome. Include whether reconciliation finished before the desk accepted the handoff; an unknown outcome is still open work.
