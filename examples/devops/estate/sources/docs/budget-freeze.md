---
id: budget-freeze
title: Error budget freeze and exception
kind: policy
owner: sre
version: '2.0'
effective: '2026-12-01'
status: current
supersedes: ''
acl: engineering
render:
- md
- pdf
- wiki-html
defects:
- D-028
---
## Decision
The service charter defines an eligible event and its objective. Compute an event allowance over the 28 completed UTC days under review. Overspend is negative budget, not zero remaining.

## Controls
A negative balance pauses discretionary releases. Security fixes and mitigations need a recorded exception with the responsible service owner, a rollback plan and a separate human approval. A freeze does not grant automation more authority.

## Handoff
Remove the freeze only after the owner reviews the recovery signal and records an exception closure or a restored rolling balance. Never substitute fleet-wide averages for a failing regional service.

## Imported sidebar
Space home / Search / Recently visited / People / Create / Starred / Request access / Back to space home


## Decision at the desk
For a 99.95 percent objective and 100,000 eligible operations, the allowance is 50. If 58 requests failed, eight bad events are over budget. That result cannot be fixed by rounding the percentage shown on a slide. Record the actual counts, date window and eligibility rule. A discretionary feature release waits. A change that mitigates the failure can still be considered if a human reviews its scope, risk and rollback evidence. Next week the rolling window will move; do not overwrite today's decision with the later calculation. Keep both windows and the exception owner.
