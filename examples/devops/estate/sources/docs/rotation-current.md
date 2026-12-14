---
id: rotation-current
title: Rotation handoff and exceptions
kind: policy
owner: sre
version: '2.0'
effective: '2026-12-01'
status: current
supersedes: rotation-old
acl: oncall
render:
- md
- pdf
- wiki-html
defects: []
---
## Decision
Use the shift row for the UTC instant and service. Check the effective exception register for swaps before sending any page. A roster screenshot or yesterday's email is not coverage evidence.

## Controls
The incoming primary acknowledges the handoff; until then the outgoing primary remains responsible and contacts the secondary. The handoff includes open incidents, the next promised customer update and any active budget freeze.

## Handoff
A payments page without acknowledgement at ten minutes goes to the payments secondary. Note the distinction: the general Sev 2 acknowledgement target is 15 minutes; the payments fallback starts earlier.

## Decision at the desk
At shift change, the desk sees a planned primary on the roster and a withdrawn swap on a hidden sheet. The outgoing responder does not hand the pager to the withdrawn alias. They identify the service, time in UTC and planned owner, then check whether an accepted exception is effective at that instant. The next responder repeats the still-open customer impact, next status deadline and pending change. The outgoing responder records acknowledgement and time. If nobody answers, escalate the coverage gap through the secondary rather than leaving a ticket with no accountable owner. A pending cover request is not an effective swap at the start of a shift.
