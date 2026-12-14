---
id: binder-payment-gateway
title: 'payment-gateway: retired binder card'
kind: runbook
owner: payments team
version: '1.0'
effective: '2026-08-03'
status: superseded
supersedes: ''
acl: oncall
render:
- md
- wiki-html
defects:
- D-007
- D-008
---
## Old shift instruction
Retry on a different connector with a fresh payment reference.

## Fresh reference assumption
The earlier procedure treated a client deadline as proof that no authorization occurred. Under delayed settlement the connector can accept a payment after that deadline. Issuing a new reference can produce two distinct logical payments instead of safely retrying the original.

## Archive disposition
An operator reading the original payment-gateway binder would see the instruction above without the 26.12.4 release context. The corresponding change was CHG-8103 in west, under payments-primary.

## How to recognize a misplaced copy
Superseding guide: field-guide-payment-gateway. Verification missing from this card: reconcile unknown outcomes before retry. Associated case: INC-4103.

Mark any example on the paper card that allocates a fresh reference as archival only. The customer may have seen an error even when the processor accepted the first attempt. An incident timeline that drops the original reference makes it impossible to distinguish an innocent retry from a new charge during settlement review.

## Index entry
Owner: payments team. Archive under payments-primary with DEP-6103. The west case file carries the signed CHG-8103 receipt, not authority to execute the binder instruction. Keep the settlement deadline and the client timeout as separate fields in the archival evidence.
