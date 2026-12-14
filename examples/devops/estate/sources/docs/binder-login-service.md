---
id: binder-login-service
title: 'login-service: retired binder card'
kind: runbook
owner: identity team
version: '1.0'
effective: '2026-08-03'
status: stale
supersedes: ''
acl: oncall
render:
- md
- wiki-html
defects:
- D-009
---
## Old shift instruction
Reuse the shared signed-in probe to certify regional login.

## Signed-in probe
The old acceptance probe stayed signed in across releases. It was good evidence that an existing session still validated and poor evidence that a new session could be created. With a regional session cache, those paths can fail independently.

## Archive disposition
An operator reading the original login-service binder would see the instruction above without the 26.12.5 release context. The corresponding change was CHG-8104 in east, under identity-primary.

## How to recognize a misplaced copy
Superseding guide: field-guide-login-service. Verification missing from this card: test a fresh sign-in in each region. Associated case: INC-4104.

Move screenshots from the persistent browser probe into the old identity test folder. They still explain why some dashboards stayed green, but they cannot demonstrate a successful fresh sign-in. The archive index should say whether cookies survived the test; without that condition the old result and the new regional test appear comparable when they are not.

## Index entry
Owner: identity team. Archive under identity-primary with DEP-6104. The east case file carries the signed CHG-8104 receipt, not authority to execute the binder instruction. Record whether a session cookie existed before the first probe; it distinguishes validation from creation.
