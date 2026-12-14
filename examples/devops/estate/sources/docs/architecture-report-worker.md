---
id: architecture-report-worker
title: 'report-worker: request boundary and failure domains'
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
defects: []
---
## Contract
The service owner is the data platform team. report-worker is tier 2; its primary rotation is data-primary. A background export has a finish deadline, not a request latency. Report the age of the oldest interactive job alongside completed jobs. Queue depth alone hides starvation when a few large backfills fill every slot.

## Current topology
The fair-share scheduler separates backfills from interactive work by class. A free backfill slot cannot serve an interactive job when the class assignment is wrong.

## Evidence
Track a small report from enqueue to download. If the result has not appeared, record its class and age, not its contents. Compare the tail with the age of the oldest interactive request.

## Incident intake
Route report-worker intake to DATA-ONCALL. Inside the scheduler, job class controls which work may occupy a slot. At the customer boundary the only useful completion is a downloadable result for that request. Keep the enqueue time and the first readable result time for a small interactive fixture. A backend counter that combines interactive work with backfills is not the contract the customer experiences.

## Change boundary
Reference rollout: DEP-6106, change CHG-8106, west ring, release 26.12.7.

Keep the scheduler class in the incident record. A backfill can finish during an interactive outage; success in the wrong class will send the investigation back to capacity instead of the fairness rule that controls the waiting job.
