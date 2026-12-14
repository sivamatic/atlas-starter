---
id: escalation-current
title: Executive escalation and decision receipt
kind: policy
owner: sre
version: '2.0'
effective: '2026-12-01'
status: current
supersedes: escalation-old
acl: incident-managers
render:
- md
- pdf
- wiki-html
defects: []
---
## Decision
Use the Sev 1 bridge card. If impact lasts longer than 60 minutes, page the duty director. Get human approval before the page; a draft is not a page.

## Controls
Start the escalation clock at verified impact, not at the minute the director joins. The scribe records who approved the page, the target role, the delivery receipt and what decision was requested.

## Handoff
When ownership transfers, read back the next decision and its deadline. Record negative decisions too: declining a rollback matters to the next commander.

## Decision at the desk
At minute 58, a deployment has completed but the independent customer check still fails. Prepare the briefing with impact, start, current mitigation, decision needed and next named owner. If impact continues past the deadline, use the authorized bridge procedure after human confirmation. The pager acknowledgement is not evidence that the director made a decision. Record the reply separately and read it back at manager handoff. If customer impact stops just before the deadline, record the recovery evidence with an offset-bearing time; do not simply erase the prepared page. Reconcile any conflicting clock on the next timeline review. Keep the first delivery receipt with the decision log so the incoming commander can distinguish an unanswered page from one that was never delivered.
