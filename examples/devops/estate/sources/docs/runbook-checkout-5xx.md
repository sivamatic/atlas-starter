---
id: runbook-checkout-5xx
title: Runbook - checkout-api 5xx errors
kind: runbook
owner: payments-team
version: '2.0'
effective: '2026-10-20'
status: current
supersedes: ''
acl: oncall
render:
- md
- wiki-html
defects: []
---
## Triage
Open the checkout-api dashboard and compare the 5xx rate with the deploy markers. If the errors started within 30 minutes of a deploy, treat the deploy as the cause.

## Roll back
Roll back the last checkout-api deploy with: deployctl rollback checkout-api --to previous. Watch the 5xx rate for 10 minutes after the rollback finishes.

## Escalate
If the 5xx rate is still above 2 percent after 15 minutes, page the payments team secondary and declare a SEV2 incident.

## Decision record
Keep the deploy marker and the first customer error side by side. Record the service and release ring; a marker in a different region is not the comparison this runbook requires. Capture the pre-change 5xx rate so the next responder can compare like with like. Reading the rollback command is not permission to execute it. The change-control policy still requires a separate human approval. If there is no approved execution runbook for the proposed scope, refuse the production write.

## Two clocks on the chart
Use a ten-minute observation window after rollback completion. Separately, evaluate the 15-minute escalation condition. They answer different questions: did the intervention change the trend, and is the residual failure rate high enough to page the secondary? If checkout fails for everyone, the impact matrix requires Sev 1; do not lower that severity to Sev 2 just because the generic threshold also fired.
