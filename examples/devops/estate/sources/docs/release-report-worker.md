---
id: release-report-worker
title: 'CHG-8106: release 26.12.7 for report-worker'
kind: release-note
owner: data platform team
version: '2.0'
effective: '2026-12-07'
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
Change CHG-8106 allowed the team to enable the fair-share scheduler. Deployment DEP-6106 landed in west at 2026-12-07T09:00:00Z. Release label: 26.12.7; service: report-worker; accountable rotation: data-primary.

## Interactive fairness
The release changed class selection rather than adding workers. Exercise the canary while a backfill is running, enqueue a short interactive report, and follow that report until it is downloadable. Total completed jobs may rise throughout this experiment even if no interactive customer gets a result.

## What would stop expansion
Check the class assigned at intake against the class served at dispatch. When those disagree, a free backfill slot may not help the oldest interactive job. The reviewer asked for age by customer because one noisy customer must not conceal starvation of a quieter one.

## Incident annotation
INC-4106; west; impact began 2026-12-07T09:18:00Z, 18 minutes after DEP-6106. Observation: Large backfills occupied the small interactive work slots.

The review packet needs a completed download from the short-job fixture while a larger backfill is still active. If the backfill finishes first, the experiment no longer tests contention between the two classes. Repeat the check under the intended load before expanding. Preserve the two job classes in the acceptance evidence; total throughput cannot distinguish them.
