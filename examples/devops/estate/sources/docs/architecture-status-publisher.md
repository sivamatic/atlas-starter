---
id: architecture-status-publisher
title: 'status-publisher: request boundary and failure domains'
kind: spec
owner: platform team
version: '2.0'
effective: '2026-12-10'
status: current
supersedes: ''
acl: engineering
render:
- md
- wiki-html
- docx
defects: []
---
## Contract
The service owner is the platform team. status-publisher is tier 2; its primary rotation is platform-primary. A submitted draft is not a delivered customer notice. Read the public revision from a clean session and compare its number with the approved revision. The editor preview and the public status page do not share an acknowledgement.

## Current topology
Drafts and published revisions use separate queues. There is a human approval boundary between them. The editor may display a new draft while the customer still sees the previous public notice.

## Evidence
Get the approval receipt and the read-back timestamp. Do not paste customer addresses or unapproved cause language into the public body. If the public revision is old, keep the incident open.

## Incident intake
Route status-publisher intake to SRE-TRIAGE. The public cache serves the last approved revision. The editor and the publishing worker each have their own acknowledgement. Neither acknowledgement alone establishes what an anonymous reader sees. The communications team needs an approval receipt and an independent read-back linked by revision; a time match between two unrelated messages is not a delivery guarantee.

## Change boundary
Reference rollout: DEP-6107, change CHG-8107, east ring, release 26.12.8.

A draft-worker success should never advance the observed public revision. Compare the approval receipt with the value a fresh session reads. If they differ, the investigation needs a publisher or cache trace, not another edit in the draft window.
