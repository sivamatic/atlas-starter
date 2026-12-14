---
id: incident-severity
title: Incident severity levels
kind: policy
owner: sre
version: '2.0'
effective: '2026-08-11'
status: current
supersedes: ''
acl: engineering
render:
- md
- wiki-html
defects: []
---
## Levels
SEV1: customers cannot check out or log in, or data is at risk. SEV2: a major feature is degraded for many customers. SEV3: a minor feature is degraded or a workaround exists.

## Communication
For SEV1 and SEV2, the incident commander posts an update in the incident channel every 30 minutes and updates the public status page. SEV3 needs a ticket, not a status page update.

## Scope and examples
Use the detailed ICM matrix for region-specific routing and Sev 4 questions. A working shortcut for one feature is not a workaround for an entirely unavailable checkout. Write what the customer cannot do, where and since when. Separate the internal update from publication: a channel note is not a status-page receipt. If support can only confirm a partial cohort, say so and keep measuring; do not describe the whole platform as down.

## Reviewing a proposed downgrade
The commander asks whether the last failed customer operation preceded or followed the mitigation. If nobody can place it on an offset-bearing clock, keep the severity open and order an independent check. The 30-minute impact-free requirement belongs to downgrade, not the first public notice. Communicating a narrower affected cohort does not by itself change the severity. When the severity does change, record the old and new levels, the evidence and the decision time.
