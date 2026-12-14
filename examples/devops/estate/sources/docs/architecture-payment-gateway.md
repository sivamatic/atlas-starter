---
id: architecture-payment-gateway
title: 'payment-gateway: request boundary and failure domains'
kind: spec
owner: payments team
version: '2.0'
effective: '2026-12-10'
status: current
supersedes: ''
acl: engineering
render:
- md
- wiki-html
- docx
defects:
- D-022
---
## Contract
The service owner is the payments team. payment-gateway is tier 1; its primary rotation is payments-primary. A request can time out at our edge after the processor has accepted it. Separate rejected payments from unknown outcomes. For an unknown outcome, the reconciliation result matters more than a successful retry.

## Current topology
Payment traffic uses bounded active and standby connectors. They do not have independent settlement histories. The same logical payment must retain its reference when it crosses a connector boundary.

## Evidence
Ask support for the aggregate outcome bucket, not a customer's card details. Compare queued attempts with distinct payment references. High attempt volume is not proof of extra revenue or duplicate charges.

## Incident intake
Route payment-gateway intake to PAY-ONCALL. The gateway boundary includes a downstream processor acknowledgement, but the client deadline is ours. A late acknowledgement can settle an outcome the shopping session never saw. Keep the reference stable across a connector switch. If support asks whether money moved twice, check reconciliation by distinct reference; do not infer a duplicate charge from the number of HTTP attempts.

## Change boundary
Reference rollout: DEP-6103, change CHG-8103, west ring, release 26.12.4.

Keep the settlement reference separate from the network attempt. When a client times out, reconcile using the original reference before sending any instruction to retry. Connector failover alone does not establish that the processor rejected the attempt.
