---
id: slo-search-gateway
title: 'search-gateway: good events and the rolling budget'
kind: policy
owner: discovery team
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
The search-gateway objective is 99.9% good eligible events over a rolling 28-day window. For 100,000 eligible search-gateway operations this permits 100 bad events. This charter measures the ability to search the catalogue; the budget unit is an operation, not a minute.

## New TLS connection
For discovery, count an eligible search request at the customer-facing edge. A fresh client unable to negotiate the TLS chain cannot search and is a failure even if the origin answers a health check. Keep warm and cold connection diagnostics separate from the objective denominator. Maintenance probes used only to check a certificate are test traffic, not customer requests.

## Worked window
From 15 November through 12 December 2026 inclusive, search-gateway recorded 4,215,849 eligible operations and 5,309 bad ones over 28 completed UTC days. The unrounded allowance was 4,215.849 events. Subtract the observed failures and report -1,093.15 remaining. The discovery team owes a recovery review; negative balance pauses discretionary search-gateway changes.

## Decision evidence
Source: slo_measurements. Named query: `budget_remaining(service_id='search-gateway', start_day='2026-11-15', end_day='2026-12-12')`. Selected partition: search-gateway, 28 completed UTC days.

Report an empty fresh-connection sample as missing evidence, not perfect availability. The expiry alert from the September review still matters; it cannot measure December's failure to serve the intermediate.
