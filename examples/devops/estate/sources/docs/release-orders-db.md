---
id: release-orders-db
title: 'CHG-8102: release 26.12.3 for orders-db'
kind: release-note
owner: data platform team
version: '2.0'
effective: '2026-12-03'
status: current
supersedes: ''
acl: engineering
render:
- md
- docx
- wiki-html
defects: []
---
## Release receipt
Change CHG-8102 allowed the team to move report readers into the bounded pool. Deployment DEP-6102 landed in central at 2026-12-03T08:52:00Z. Release label: 26.12.3; service: orders-db; accountable rotation: data-primary.

## Reader pool rollout
The scheduler change redirected report reads, not order writes. Its release gate has two sides: completed writes must keep advancing on the primary and both readers must replay those commits. The owner selected reports with active snapshots because a warmed-up idle replica provides little evidence about contention.

## What would stop expansion
Observe a fresh order through each serving endpoint before moving more readers. An old report on one replica and a fresh report on the other point to different mitigations than a stalled primary. Preserve the reader identity when collecting samples, even if the operations dashboard normally groups them together.

## Incident annotation
INC-4102; central; impact began 2026-12-03T09:06:00Z, 14 minutes after DEP-6102. Observation: A report held its snapshot while new orders continued to commit.

Sign off only after the reporting path observes an order committed during the experiment. A query that succeeds against a pre-existing order gives no evidence that the redirected reader can replay a new write. Preserve the sample start and end watermarks.
