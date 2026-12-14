---
id: severity-matrix
title: ICM severity matrix
kind: policy
owner: incident-management
version: '2.0'
effective: '2026-11-02'
status: current
supersedes: ''
acl: engineering, support
render:
- md
- wiki-html
defects: []
---
## Sev 1
Sev 1 means a full outage of a tier 1 service, or customer data at risk. Examples: checkout fails for all customers, or sign-in fails in a whole region. The incident manager joins within 5 minutes.

## Sev 2
Sev 2 means a tier 1 service is degraded for many customers, or a tier 2 service is down. Examples: checkout latency above 5 seconds, or search is down. The owning team acknowledges within 15 minutes.

## Sev 3 and Sev 4
Sev 3 means one feature is degraded and a workaround exists. Sev 4 is a question or a cosmetic bug. Both go to the owning team queue during business hours, with no page.

## Classifying a report
Ask what operation failed and how much of the service is affected. A slow checkout is not the same as a complete loss of checkout. A partial sign-in failure in one region is at least Sev 2; failure of sign-in throughout that region is Sev 1. Keep a cosmetic issue out of the pager path even if a large customer filed it. The severity follows observed impact, not customer size, ticket count or the seniority of the reporter.

## Boundary case
A customer can still submit orders but waits six seconds on most attempts. This is a degraded major feature, not proof of total checkout loss. Confirm the affected cohort before assigning severity.
