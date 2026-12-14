---
id: slo-token-service
title: 'token-service: good events and the rolling budget'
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
The token-service objective is 99.99% good eligible events over a rolling 28-day window. For 100,000 eligible token-service operations this permits 10 bad events. This charter measures the ability to refresh a session; the budget unit is an operation, not a minute.

## Refresh boundary
Use valid customer refresh attempts, not the number of signer-metadata fetches. Many workers may fetch metadata to serve one wave of refresh traffic. A valid refresh that misses its deadline is bad, while an invalid or expired credential denied as designed is not a signer outage. Keep key versions in diagnostics but never preserve the credential in the SLI ledger.

## Worked window
From 15 November through 12 December 2026 inclusive, token-service recorded 3,986,793 eligible operations and 1,043 bad ones over 28 completed UTC days. The unrounded allowance was 398.6793 events. Subtract the observed failures and report -644.32 remaining. The identity team owes a recovery review; negative balance pauses discretionary token-service changes.

## Decision evidence
Source: slo_measurements. Named query: `budget_remaining(service_id='token-service', start_day='2026-11-15', end_day='2026-12-12')`. Selected partition: token-service, 28 completed UTC days.

Track reader load as an explanation for correlated failures, not an extra source of customer events. Counting each metadata retry in the denominator would change the target simply by changing the client's retry policy.
