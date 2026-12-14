---
title: ICM triage checklist for a new incident
acl: engineering
owner: incident-management
updated: 2026-10-30
---
## First ten minutes
Confirm the impact from a dashboard, not only from the alert. Set the severity from the severity matrix, then write a one-line impact statement: who is affected, what fails, since when.

## Duplicates and correlation
Before you create a new incident, search open incidents for the same service from the last 2 hours. If one exists, link the new alert to it as a duplicate instead of opening a second incident.

## Downgrade and mitigation
Lower the severity only after the impact has stopped for 30 minutes. Mitigate first and find the root cause later: a rollback or a failover is better than a long debug session during a Sev 1.
