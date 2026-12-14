---
id: slo-report-worker
title: 'report-worker: good events and the rolling budget'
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
The report-worker objective is 99.5% good eligible events over a rolling 28-day window. For 100,000 eligible report-worker operations this permits 500 bad events. This charter measures the ability to download an order report; the budget unit is an operation, not a minute.

## Downloadable report
One accepted interactive report is an eligible operation. Queue acceptance is only the start: the requested report must become downloadable within the service deadline. Backfill jobs and probes belong in separate diagnostic series. When a retry resumes the same customer job, follow the original job identity through completion rather than counting a new success for each attempt.

## Worked window
From 15 November through 12 December 2026 inclusive, report-worker recorded 4,304,565 eligible operations and 17,321 bad ones over 28 completed UTC days. The unrounded allowance was 21,522.825 events. Subtract the observed failures and report 4,201.83 remaining. The report-worker balance is positive. There is no budget freeze from this window, but DATA-ONCALL still requires the normal change approval.

## Decision evidence
Source: slo_measurements. Named query: `budget_remaining(service_id='report-worker', start_day='2026-11-15', end_day='2026-12-12')`. Selected partition: report-worker, 28 completed UTC days.

Report oldest waiting age by customer in the operational dashboard. The budget denominator still counts completed eligible jobs under the charter, not the number of customers shown in that dashboard.
