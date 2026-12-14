---
id: slo-login-service
title: 'login-service: good events and the rolling budget'
kind: policy
owner: identity team
version: '2.0'
effective: '2026-12-10'
status: current
supersedes: ''
acl: engineering
render:
- md
- wiki-html
- pdf
defects: []
---
## Objective
The login-service objective is 99.99% good eligible events over a rolling 28-day window. For 100,000 eligible login-service operations this permits 10 bad events. This charter measures the ability to sign in; the budget unit is an operation, not a minute.

## Regional creation path
Measure eligible new sign-ins at session creation. Correctly rejected invalid credentials do not demonstrate an availability failure. Exclude synthetic health polls and look at existing-session validation on a separate chart; a high volume of warm validations can conceal an outage for new sign-ins in a less busy region. Use the region breakdown to assess severity even when the global budget is still positive.

## Worked window
From 15 November through 12 December 2026 inclusive, login-service recorded 4,262,257 eligible operations and 1,597 bad ones over 28 completed UTC days. The unrounded allowance was 426.2257 events. Subtract the observed failures and report -1,170.77 remaining. The identity team owes a recovery review; negative balance pauses discretionary login-service changes.

## Decision evidence
Source: slo_measurements. Named query: `budget_remaining(service_id='login-service', start_day='2026-11-15', end_day='2026-12-12')`. Selected partition: login-service, 28 completed UTC days.

The incident commander can declare a full regional sign-in outage without waiting for the monthly target to fail. The rolling balance governs release discretion; it does not determine the urgency of restoring fresh sessions.
