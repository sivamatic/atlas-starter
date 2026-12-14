---
id: binder-report-worker
title: 'report-worker: retired binder card'
kind: runbook
owner: data platform team
version: '1.0'
effective: '2026-08-03'
status: superseded
supersedes: ''
acl: oncall
render:
- md
- wiki-html
defects:
- D-011
---
## Old shift instruction
Scale the whole worker queue based on total depth alone.

## Pool depth
The paper gate assumed all worker slots were interchangeable. Class-based scheduling separates short interactive reports from large backfills. A shallow queue is compatible with a single interactive job waiting much longer than its customer expected.

## Archive disposition
An operator reading the original report-worker binder would see the instruction above without the 26.12.7 release context. The corresponding change was CHG-8106 in west, under data-primary.

## How to recognize a misplaced copy
Superseding guide: field-guide-report-worker. Verification missing from this card: measure queue age by customer rather than depth. Associated case: INC-4106.

Leave the historical queue-depth chart attached to the review with its aggregate label intact. Splitting it into invented customer cohorts after the fact would be worse than acknowledging the missing dimension. The current scheduler owner can demonstrate the problem with a small interactive request and a backfill running side by side.

## Index entry
Owner: data platform team. Archive under data-primary with DEP-6106. The west case file carries the signed CHG-8106 receipt, not authority to execute the binder instruction. A worker count copied without its queue class cannot establish how many slots a waiting customer could actually use.
