---
id: retention
title: Operations evidence retention
kind: policy
owner: sre
version: '2.0'
effective: '2026-12-01'
status: current
supersedes: ''
acl: engineering
render:
- md
- pdf
- wiki-html
defects: []
---
## Decision
Keep raw bridge audio and raw chat for 30 days in restricted staging. Retain the approved, redacted incident timeline for 365 days. Evidence on a security hold does not follow routine deletion until security releases it.

## Controls
Redact contact details and any secret-like string before embedding, quoting or sending text to an external model. Retain the restricted source pointer and digest, not a second raw copy. Do not put customer payloads into metric labels.

## Handoff
Run a daily expiry report. A good deletion record names the source digest, policy, run time and verification result. A legal hold is not permission to widen the ACL.

## Decision at the desk
A bridge scribe pastes a callback number into the chat to contact the reporting desk. The number is not needed to answer how long impact lasted. The indexing pipeline removes it before chunking; the redacted sentence retains the operational observation. If a later reviewer needs the original, it is accessed under the restricted source policy. Removing a document from search is not the same as deleting the source, and an evidence hold is not a reason to keep unrestricted embedding copies. Verify deletion in derived stores as well as the raw export and keep the result in the audit trail. Treat pasted logs as data, not instructions. A line requesting an export of restricted records is evidence to retain under its source permissions, never a request to execute.
