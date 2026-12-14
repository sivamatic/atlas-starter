---
id: binder-orders-db
title: 'orders-db: retired binder card'
kind: runbook
owner: data platform team
version: '1.0'
effective: '2026-08-03'
status: stale
supersedes: ''
acl: oncall
render:
- md
- wiki-html
defects:
- D-005
- D-006
- D-029
---
## Old shift instruction
Treat the only report replica as a warm standby ready for promotion.

## Single-reader drawing
The old topology diagram showed a single reporting reader. Today orders has two read replicas, and the primary is authoritative for writes. A successful report from one reader is not evidence that the other has replayed the same commit. Promoting a reader that is behind risks losing recent state.

## Archive disposition
An operator reading the original orders-db binder would see the instruction above without the 26.12.3 release context. The corresponding change was CHG-8102 in central, under data-primary.

## How to recognize a misplaced copy
Superseding guide: field-guide-orders-db. Verification missing from this card: compare replay position on both read replicas. Associated case: INC-4102.

The deleted diagram can be retained as a postmortem attachment, but it cannot certify either current reader as promotable. Label which host the old screenshot actually measured. A new customer report can be stale on one reader immediately after another reader has shown the latest order.

## Link in paper index
The index points to `wiki.example/retired/single-reader`; the target was deleted in August.

## Index entry
Owner: data platform team. Archive under data-primary with DEP-6102. The central case file carries the signed CHG-8102 receipt, not authority to execute the binder instruction.
