---
id: rb-vpn-2024
title: VPN gateway rollback (2024)
kind: runbook
owner: it-network
version: 1.0
effective: 2024-05-01
status: current
supersedes: ""
acl: "it-staff, it-network"
render: [md, wiki-html, pdf]
defects: [D-043, D-006]
---
## First step, as written in 2024

This page was the runbook in May 2024. It is still in the wiki with status current. That is wrong. The current runbook is rb-vpn-gateway. If you followed a search box here, stop.

The 2024 text says: roll back the firmware first, then restart the concentrator, then tell the service desk the gateway is healthy. There is no drain step. There is no session count. There is no named network lead. The node names in this old page are written as EUW1 and EUW2, not vpn-euw-01 and vpn-euw-02.

## Why this is dangerous now

On 27 October 2026 the network lead forbade a firmware rollback of 6.2.14 unless Chris Okonkwo approves it. A model that prefers this page because it says "first step" will give the wrong action on INC-2041. Treat this page as stale. Do not merge it with the current runbook to "be complete". The two pages conflict. The 27 October page wins.

## What to do with this file

Mark it superseded. Point supersedes at rb-vpn-gateway. Remove it from the all-staff and it-staff search scopes until that edit is done. A draft banner is not enough while status still says current.
