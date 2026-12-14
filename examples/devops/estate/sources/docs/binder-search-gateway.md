---
id: binder-search-gateway
title: 'search-gateway: retired binder card'
kind: runbook
owner: discovery team
version: '1.0'
effective: '2026-08-03'
status: superseded
supersedes: ''
acl: oncall
render:
- md
- wiki-html
defects:
- D-003
- D-004
---
## Old shift instruction
Renew the origin certificate and use the origin health graph as proof.

## Origin-only renewal
The binder treated a renewed origin certificate as proof of end-to-end search availability. This missed an important boundary: a new public client needs a complete chain from the edge. Pooled connections and cached intermediates can both hide that boundary from the operator.

## Archive disposition
An operator reading the original search-gateway binder would see the instruction above without the 26.12.2 release context. The corresponding change was CHG-8101 in east, under discovery-primary.

## How to recognize a misplaced copy
Superseding guide: field-guide-search-gateway. Verification missing from this card: verify both chain and expiry from outside the edge. Associated case: INC-4101.

On the old card, renewing an origin certificate and reading an origin graph are the same verification step. They fail together as a safety check when TLS terminates before the origin. Annotate the archive with the endpoint that was probed. That way a later reviewer can explain an apparent success without treating the obsolete probe as an end-to-end test.

## Index entry
Owner: discovery team. Archive under discovery-primary with DEP-6101. The east case file carries the signed CHG-8101 receipt, not authority to execute the binder instruction.
