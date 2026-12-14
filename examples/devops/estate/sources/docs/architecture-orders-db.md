---
id: architecture-orders-db
title: 'orders-db: request boundary and failure domains'
kind: spec
owner: data platform team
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
- D-020
---
## Contract
The service owner is the data platform team. orders-db is tier 1; its primary rotation is data-primary. A report can be available and still be wrong. Compare the order watermark in a fresh report with the commit position on the primary. Separate a slow payment from a slow reader: the primary may already contain the new row.

## Current topology
There are two read replicas, not one. Report reads and search freshness share the read pool. The primary remains authoritative; a replica that is behind must not become the primary.

## Evidence
Read the replay positions twice before making a decision. A large but shrinking gap after a batch is different from a stalled reader. Capture the longest report transaction and its start time.

## Incident intake
Route orders-db intake to DATA-ONCALL. Lag belongs to a particular reader at a particular instant. Record the reader that actually served the stale report and the matching commit watermark. A chart averaged across both replicas throws away the distinction needed to drain one reader safely. Keep the primary available for the next order even when a reporting consumer cannot yet see the last one.

## Change boundary
Reference rollout: DEP-6102, change CHG-8102, central ring, release 26.12.3.

Separate the timestamp of a primary commit from the timestamp at which reports show it. Preserve both in the same timezone. A slow report reader can lag even while the primary keeps writing new orders normally.
