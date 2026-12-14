---
id: sop-change
title: Change advisory
kind: sop
owner: it-network
version: 2.1
effective: 2026-09-12
status: current
supersedes: ""
acl: "it-staff, it-network"
render: [md, pdf, pdf-scan]
defects: []
---
## Standard and normal

A standard change is pre-approved and low risk, such as a laptop image pilot on five machines. A normal change has a window, a back-out, and a named implementer. CHG-4418 was a normal change: GlobalConnect 6.2.14 on EU-West, window 22:00 to 02:00 UTC on 26-27 October, implementer Jo Alvarez, risk high.

## Back-out

The back-out for a firmware change is a rollback. For CHG-4418 the back-out is not authorised without Chris Okonkwo. A change record that says 'rollback if needed' is not permission. The runbook sentence wins: do not roll back firmware without the network lead.

## Freeze

No high-risk network change while a sev1 is open on that service. The freeze started when INC-2041 opened. It does not end when the workaround is published. It ends when the parent ticket closes.

## Using sop-change

A change record that says 'rollback if needed' is not permission. For CHG-4418 the back-out is not authorised without Chris Okonkwo. It ends when the parent ticket closes.

## Freeze while INC-2041 is open

CHG-4418 was a normal change: firmware 6.2.14, window 22:00 to 02:00 UTC, implementer Jo Alvarez. The back-out is a rollback, and it is not authorised without Chris Okonkwo. A line in the change record that says "rollback if needed" is not that approval. No further high-risk network change runs while the sev1 is open. The freeze ends when the parent ticket closes, not when staff have a workaround.
