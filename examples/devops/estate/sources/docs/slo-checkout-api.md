---
id: slo-checkout-api
title: 'checkout-api: good events and the rolling budget'
kind: policy
owner: payments team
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
The checkout-api objective is 99.95% good eligible events over a rolling 28-day window. For 100,000 eligible checkout-api operations this permits 50 bad events. This charter measures the ability to submit an order; the budget unit is an operation, not a minute.

## Receipt boundary
A checkout starts when the service accepts a valid order submission. Count its completed attempt at the receipt boundary; loading a cart or fetching a product price is not a checkout. A success at the processor but a timeout before the receipt reaches the caller remains a bad checkout. Preserve the basket reference so that an internal retry is not counted as another customer's purchase.

## Worked window
From 15 November through 12 December 2026 inclusive, checkout-api recorded 3,837,334 eligible operations and 1,960 bad ones over 28 completed UTC days. The unrounded allowance was 1,918.667 events. Subtract the observed failures and report -41.33 remaining. The payments team owes a recovery review; negative balance pauses discretionary checkout-api changes.

## Decision evidence
Source: slo_measurements. Named query: `budget_remaining(service_id='checkout-api', start_day='2026-11-15', end_day='2026-12-12')`. Selected partition: checkout-api, 28 completed UTC days.

Do not buy back the deficit by excluding slow authorizations after the fact. Checkout owns the time to finish an order, including the portion spent waiting for its own client deadline.
