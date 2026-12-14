---
id: field-guide-login-service
title: 'login-service: first-response field guide'
kind: runbook
owner: identity team
version: '2.0'
effective: '2026-12-10'
status: current
supersedes: binder-login-service
acl: oncall
render:
- md
- pdf
- wiki-html
- pdf-scan
defects: []
---
## Use a new session
Reproduce in the customer's region with an empty session. Keep a working signed-in browser as a control, but do not reuse it for the cold test. Report new-session creation separately from session validation. If all sign-in fails throughout a region, use the Sev1 path even when global success stays high.

## Response boundary
Route the report to identity with the failed operation and the affected region. Share only the fixture name and sanitized error type. A customer support report about checkout may still belong here if the customer never passed sign-in. Do not page payments merely because checkout was the destination.

## Recovery test
In east during INC-4104, the operator had to test a fresh sign-in in each region. A release of login-service was already visible on the graph before the customer's first failure; preserve both the DEP-6104 timestamp and the independent session creation errors observation.

## Desk handoff
Rotation: identity-primary. Queue: IDENTITY-ONCALL. Case reviewed: INC-4104, 26 minutes of impact.

Tell the bridge which region lost *new* sign-in. Customer support may see an order screen while the user is still outside the authenticated checkout path. Keep the affected operation in the initial public draft and leave unconfirmed causes out.
