---
id: slo-payment-gateway
title: 'payment-gateway: good events and the rolling budget'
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
The payment-gateway objective is 99.95% good eligible events over a rolling 28-day window. For 100,000 eligible payment-gateway operations this permits 50 bad events. This charter measures the ability to authorize a payment; the budget unit is an operation, not a minute.

## Definitive authorization outcome
For each accepted customer authorization, count the outcome within the promised request deadline. A definitive decline is a valid service response, not an outage. A timeout with unknown settlement is bad even when reconciliation later locates the accepted payment. Keep the logical reference stable so that one late response does not become two distinct paid operations.

## Worked window
From 15 November through 12 December 2026 inclusive, payment-gateway recorded 4,400,606 eligible operations and 2,107 bad ones over 28 completed UTC days. The unrounded allowance was 2,200.303 events. Subtract the observed failures and report 93.30 remaining. The payment-gateway balance is positive. There is no budget freeze from this window, but PAY-ONCALL still requires the normal change approval.

## Decision evidence
Source: slo_measurements. Named query: `budget_remaining(service_id='payment-gateway', start_day='2026-11-15', end_day='2026-12-12')`. Selected partition: payment-gateway, 28 completed UTC days.

Do not rewrite historical timeout outcomes to success simply because settlement completed later. Reconciliation resolves money movement; the SLO records the service response that the customer received at the deadline.
