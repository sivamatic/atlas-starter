---
id: sev1-bridge
title: Sev 1 bridge procedure (incident managers only)
kind: policy
owner: incident-management
version: '2.0'
effective: '2026-11-08'
status: current
supersedes: ''
acl: incident-managers
render:
- md
- wiki-html
defects: []
---
## Opening the bridge
Open the bridge with: icmctl bridge open --sev 1 --incident <id>. Invite the owning team, the communications lead and the support lead.

## Executive escalation
If a Sev 1 lasts longer than 60 minutes, page the duty director with: icmctl escalate --level director. Record every decision in the incident timeline.

## Bridge discipline
Start with one incident ID and one decision log. The scribe records the impact statement, current owner, first update deadline and the next decision. Repeat any uncertain timestamp with its timezone. Ask a second person to read back a consequential action before the operator runs it. Keep speculation and sensitive evidence out of the audience-facing summary. At handoff, the incoming manager repeats the outstanding decisions and accepts the role explicitly.

## Director handoff example
A manager takes over at minute 54 of confirmed impact. The executive clock does not reset. The incoming manager confirms the start time, the owning team's current mitigation and the delivery state of the last customer update. They prepare the director decision in advance, but a prepared page is not a delivered page. If the incident continues beyond 60 minutes, obtain approval and record the receipt. Record a recovery before the deadline as evidence rather than silently deleting the prepared decision.
