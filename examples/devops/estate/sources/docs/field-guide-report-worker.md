---
id: field-guide-report-worker
title: 'report-worker: first-response field guide'
kind: runbook
owner: data platform team
version: '2.0'
effective: '2026-12-10'
status: current
supersedes: binder-report-worker
acl: oncall
render:
- md
- pdf
- wiki-html
- pdf-scan
defects: []
---
## Measure a small job
Find the oldest interactive request for the affected customer. Compare its enqueue time with its class assignment and the oldest backfill request. Submit one approved synthetic short report and wait until it is downloadable. Merely seeing a dispatch receipt is not a successful customer operation.

## Response boundary
The scheduler owner needs the job class, age and customer cohort, not exported order contents. A shrinking queue may mean only that large backfills are completing. When an interactive report finishes, check the next waiting customer before reporting general recovery.

## Recovery test
In west during INC-4106, the operator had to measure queue age by customer rather than depth. A release of report-worker was already visible on the graph before the customer's first failure; preserve both the DEP-6106 timestamp and the independent oldest queued job age observation.

## Desk handoff
Rotation: data-primary. Queue: DATA-ONCALL. Case reviewed: INC-4106, 30 minutes of impact.

At shift change, give the next responder one waiting interactive job and its age, together with the oldest backfill. Ask for the next observed download, not a promise that a slot will free up. Do not copy the report body. Retain the enqueue timestamp even after the job starts running.
