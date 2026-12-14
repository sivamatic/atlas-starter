---
id: triage-checklist
title: ICM triage checklist for a new incident
kind: policy
owner: incident-management
version: '2.0'
effective: '2026-10-30'
status: current
supersedes: ''
acl: engineering
render:
- md
- wiki-html
defects: []
---
## First ten minutes
Confirm the impact from a dashboard, not only from the alert. Set the severity from the severity matrix, then write a one-line impact statement: who is affected, what fails, since when.

## Duplicates and correlation
Before you create a new incident, search open incidents for the same service from the last 2 hours. If one exists, link the new alert to it as a duplicate instead of opening a second incident.

## Downgrade and mitigation
Lower the severity only after the impact has stopped for 30 minutes. Mitigate first and find the root cause later: a rollback or a failover is better than a long debug session during a Sev 1.

## Useful handoff
The first responder records the service, region, affected operation and last known good check. A screenshot without its time range is not enough. When a matching open incident exists, append the alert reference and its evidence without rewriting the earlier impact statement. If the new report changes the known scope, record the correction as a new decision. Distinguish the moment impact stopped from the later moment the team was allowed to downgrade.

## Time bounds
Use the observed impact start for the incident and the delivery time for connector retries. A late alert is not necessarily a new outage.
