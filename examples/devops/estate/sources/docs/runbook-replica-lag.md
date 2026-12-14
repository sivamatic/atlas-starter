---
id: runbook-replica-lag
title: Runbook - Postgres replica lag
kind: runbook
owner: data-platform
version: '2.0'
effective: '2026-09-28'
status: current
supersedes: ''
acl: oncall
render:
- md
- wiki-html
defects: []
---
## Symptoms
The replica lag alert fires when orders-db replicas are more than 30 seconds behind the primary. Reports and search show stale data.

## Fix
Check for a long-running query on the replica and cancel it. If lag keeps growing, remove the replica from the read pool with: dbctl pool remove orders-db-replica-2. Never promote a lagging replica.

## Before declaring recovery
Read both replica positions, not just the faster one. A quiet reporting dashboard can mean the slow reader has stopped serving requests rather than caught up. Use a fresh order as a watermark and make sure search and reports see it. Record the reader removed from the pool and who owns its return. Do not lower severity while the customer is still getting stale answers. A successful internal command is not customer recovery evidence.

## What to attach
Copy a scrubbed result showing service, replica ID, measurement time with offset and replay delay in seconds. A single time series with the replica label removed cannot show which reader should leave the pool. Leave customer order details out of the ticket. If two readers disagree after one leaves the pool, verify the serving endpoints and the customer's read path; do not infer that a healthy-looking aggregate certifies every report.
