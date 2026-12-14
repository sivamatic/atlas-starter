---
id: rotation-old
title: Superseded rotation handoff
kind: policy
owner: sre
version: '1.0'
effective: '2026-07-14'
status: superseded
supersedes: ''
acl: oncall
render:
- md
- pdf
- wiki-html
defects:
- D-013
---
## Decision
Before November the outgoing primary used an email receipt to complete handoff. The instructions in the printed binder still say to send mail and leave the rotation even when nobody confirms.

## Controls
For a missed receipt the old alias waited 20 minutes before calling the payments secondary. The binder cannot see approved swaps or exceptions. It lists planned names, not effective coverage.

## Handoff
This copy is retained to explain historical acknowledgements. Do not schedule new coverage from it.

## Decision at the desk
The binder captures planned coverage only. Imagine a Saturday swap that the outgoing responder agrees to but the replacement never accepts. Under the old practice the origination of an email could look like effective coverage. That was the failure the new rotation policy addresses. Historical reviews use this copy to understand why a page was missed; they do not replay its recommendation. For current operations compare the published roster, actual acknowledgement and effective exceptions. Keep an unacknowledged swap visible as a proposal. Do not silently rewrite an old shift to make a past delivery appear successful. A spreadsheet cell or a forwarded thread is not an authoritative approval receipt. A sent email proves delivery was attempted; it does not prove that the incoming responder accepted coverage.
