---
id: slo-orders-db
title: 'orders-db: good events and the rolling budget'
kind: policy
owner: data platform team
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
The orders-db objective is 99.95% good eligible events over a rolling 28-day window. For 100,000 eligible orders-db operations this permits 50 bad events. This charter measures the ability to read the latest order; the budget unit is an operation, not a minute.

## Fresh read boundary
Count completed order reads, not primary commit acknowledgements. A successful response containing an older order watermark fails the freshness contract when the customer asked for the latest order. A replica-lag gauge explains why reads may be bad; it is not itself a count of bad customer operations. Separate reads redirected to a healthy replica from responses still served by the lagging one.

## Worked window
From 15 November through 12 December 2026 inclusive, orders-db recorded 4,578,571 eligible operations and 2,807 bad ones over 28 completed UTC days. The unrounded allowance was 2,289.2855 events. Subtract the observed failures and report -517.71 remaining. The data platform team owes a recovery review; negative balance pauses discretionary orders-db changes.

## Decision evidence
Source: slo_measurements. Named query: `budget_remaining(service_id='orders-db', start_day='2026-11-15', end_day='2026-12-12')`. Selected partition: orders-db, 28 completed UTC days.

The ledger's bad-read count and the maximum replay lag have different units. An operator cannot convert seconds of lag into a number of failed reads without knowing which customer requests used that replica.
