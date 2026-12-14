---
id: binder-status-publisher
title: 'status-publisher: retired binder card'
kind: runbook
owner: platform team
version: '1.0'
effective: '2026-08-03'
status: superseded
supersedes: ''
acl: oncall
render:
- md
- wiki-html
defects:
- D-012
---
## Old shift instruction
Close on the editor acknowledgement; the preview is the public state.

## Preview receipt
The former editor used one success message for save and publish. Draft and public revisions now have separate queues and separate approval states. The text can be approved in the editor and still not be visible to a public reader.

## Archive disposition
An operator reading the original status-publisher binder would see the instruction above without the 26.12.8 release context. The corresponding change was CHG-8107 in east, under platform-primary.

## How to recognize a misplaced copy
Superseding guide: field-guide-status-publisher. Verification missing from this card: read the published revision from a clean session. Associated case: INC-4107.

Keep the old preview screenshot only alongside the editor revision and the audience that could see it. An operator signed in as an editor can see content that was never published. A customer challenge must be settled using an independently readable public revision rather than a screenshot of a successful save.

## Index entry
Owner: platform team. Archive under platform-primary with DEP-6107. The east case file carries the signed CHG-8107 receipt, not authority to execute the binder instruction. The old editor screenshot needs its revision number and capture time to be useful historical evidence.
