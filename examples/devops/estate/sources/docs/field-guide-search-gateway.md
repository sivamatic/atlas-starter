---
id: field-guide-search-gateway
title: 'search-gateway: first-response field guide'
kind: runbook
owner: discovery team
version: '2.0'
effective: '2026-12-10'
status: current
supersedes: binder-search-gateway
acl: oncall
render:
- md
- pdf
- wiki-html
- pdf-scan
defects:
- D-017
---
## Open a fresh connection
Probe the edge where the customer first failed. An already-open connection and a fresh TLS negotiation are different experiments. Record the chain length and validity the new connection sees, then compare the affected edge with a known good edge. Do not use the expiry alarm by itself to close a chain incident.

## Response boundary
If a fresh handshake fails but a pooled search succeeds, tell discovery exactly that. A valid origin certificate does not restore a missing intermediate at the edge. Capture the signed bundle revision before asking for a change; the following check belongs to diagnosis, not authority to replace certificates.

## Recovery test
In east during INC-4101, the operator had to verify both chain and expiry from outside the edge. A release of search-gateway was already visible on the graph before the customer's first failure; preserve both the DEP-6101 timestamp and the independent TLS negotiation failures observation.

## Desk handoff
Rotation: discovery-primary. Queue: DISCOVERY-ONCALL. Case reviewed: INC-4101, 20 minutes of impact.

Send discovery the regional edge name, chain length and a fresh-connection result. Distinguish the September renewal-job outage from December's intermediate-chain incident; the expiry time can remain healthy in the latter. Identify whether the client reused a session before declaring the chain good.
