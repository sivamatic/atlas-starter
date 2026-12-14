---
id: release-status-publisher
title: 'CHG-8107: release 26.12.8 for status-publisher'
kind: release-note
owner: platform team
version: '2.0'
effective: '2026-12-08'
status: current
supersedes: ''
acl: engineering
render:
- md
- docx
- wiki-html
defects: []
---
## Release receipt
Change CHG-8107 allowed the team to move draft rendering to a separate queue. Deployment DEP-6107 landed in east at 2026-12-08T09:02:00Z. Release label: 26.12.8; service: status-publisher; accountable rotation: platform-primary.

## Separate draft and publish queues
This rollout separates draft rendering from public delivery. Use two different revisions in the test. Save one without approval and confirm that it remains absent from the public page. Approve the other, then read the public revision from a clean session. A successful negative test is as important as the positive publication receipt.

## What would stop expansion
Retain the editor acknowledgement for troubleshooting, not for signing off delivery. A public read that still shows the previous revision is an unresolved publication delay. Do not enqueue a second notice until the release reviewer can distinguish a stalled worker from a stale public cache.

## Incident annotation
INC-4107; east; impact began 2026-12-08T09:21:00Z, 19 minutes after DEP-6107. Observation: A draft acknowledgement was counted as a public write.

A second successful draft save could leave the public page unchanged again. For release evidence, the useful observation is a new public session reading the approved revision after the worker ran. Keep the approval receipt available to distinguish a delivery delay from missing authorization.
