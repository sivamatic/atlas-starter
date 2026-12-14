---
id: slo-status-publisher
title: 'status-publisher: good events and the rolling budget'
kind: policy
owner: platform team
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
The status-publisher objective is 99.9% good eligible events over a rolling 28-day window. For 100,000 eligible status-publisher operations this permits 100 bad events. This charter measures the ability to read an incident update; the budget unit is an operation, not a minute.

## Verified publication
Count an approved public notice revision when it becomes readable to a fresh public session. An unapproved editor draft is deliberately excluded. A saved draft or an internal queue receipt cannot be used as evidence that the approved notice reached its audience. Use the observed public revision and timestamp to distinguish delivery delay from a late editorial approval.

## Worked window
From 15 November through 12 December 2026 inclusive, status-publisher recorded 4,119,922 eligible operations and 3,819 bad ones over 28 completed UTC days. The unrounded allowance was 4,119.922 events. Subtract the observed failures and report 300.92 remaining. The status-publisher balance is positive. There is no budget freeze from this window, but SRE-TRIAGE still requires the normal change approval.

## Decision evidence
Source: slo_measurements. Named query: `budget_remaining(service_id='status-publisher', start_day='2026-11-15', end_day='2026-12-12')`. Selected partition: status-publisher, 28 completed UTC days.

The status team cannot earn good events by saving extra drafts. Check the approval revision before including a notice in either counter; otherwise editor training activity can hide real public delivery failures.
