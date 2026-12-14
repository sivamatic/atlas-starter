---
id: binder-token-service
title: 'token-service: retired binder card'
kind: runbook
owner: identity team
version: '1.0'
effective: '2026-08-03'
status: superseded
supersedes: ''
acl: oncall
render:
- md
- wiki-html
defects:
- D-010
- D-030
---
## Old shift instruction
Flush all signer caches together to align their expiry.

## Aligned expiry
The retired card described a synchronized cache flush as a way to restore freshness. The workers now share a reader for signer metadata. Flushing them together forces cold requests to arrive at the same instant, when the shared reader has the least spare capacity.

## Archive disposition
An operator reading the original token-service binder would see the instruction above without the 26.12.6 release context. The corresponding change was CHG-8105 in central, under identity-primary.

## How to recognize a misplaced copy
Superseding guide: field-guide-token-service. Verification missing from this card: compare the active key version on both rings. Associated case: INC-4105.

Annotate the retired flush instruction with the effect on the shared reader, not just the cache that an operator intended to clear. If the evidence shows that multiple workers missed on the same second, retain those timings. Removing their local caches was not a neutral diagnostic when they depended on a common upstream resource.

## Margin note
SMD / RR / HWM; duty desk did not expand the three abbreviations.

## Index entry
Owner: identity team. Archive under identity-primary with DEP-6105. The central case file carries the signed CHG-8105 receipt, not authority to execute the binder instruction.
