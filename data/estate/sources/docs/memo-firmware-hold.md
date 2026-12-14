---
id: memo-firmware-hold
title: Hold on firmware rollback
kind: memo
owner: it-network
version: 1.0
effective: 2026-10-27
status: current
supersedes: ""
acl: "it-staff, it-network"
render: [md, pdf, pdf-scan]
defects: []
---
## The hold

Chris Okonkwo, network lead, has not approved a rollback of GlobalConnect 6.2.14 on vpn-euw-02. Do not roll back that firmware unless he signs the back-out. Jo Alvarez implemented CHG-4418 and will not roll it back alone. A 2024 runbook that says roll back first is not permission. The hold stands until the vendor case GC-88421 says the firmware is the fault and the lead signs the back-out.

## What the bridge may do

Drain is not authorised either, while US-East is the spare path and EU-West still carries some sessions. Restarting a node with more than 50 sessions is against the runbook. The runbook number is below 50. Measure it. Do not estimate it from the 26 October graph.

## Communications

Tell staff the workaround, not the hold. The hold is an it-staff fact. All-staff need the clicks and the version. They do not need the argument about rollback.

## What the hold is not

The hold is not a reason to ignore the session graph. If EU-West drops below 50 sessions, the bridge still does not restart vpn-euw-02 on a vendor sentence. The lead has to say yes in the change record. A Slack reaction is not that yes.

## Who may lift the hold

Only Chris Okonkwo can approve a rollback of 6.2.14. Jo Alvarez will not do it from the bridge because a vendor mail said "restart now". The session count must be below 50 before any restart, and that number is measured, not remembered from the 26 October graph. Staff hear the workaround. They do not hear this hold. GC-88421 is the vendor case. It is not, by itself, permission to roll back.
