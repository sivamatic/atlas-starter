---
id: rb-vpn-gateway
title: VPN gateway runbook
kind: runbook
owner: it-network
version: "5.1"
effective: 2026-10-27
status: current
supersedes: ""
acl: it-staff
render: [pdf]
defects: [D-007, D-008, D-016]
---
## Scope

This runbook covers the GlobalConnect gateways vpn-euw-01, vpn-euw-02 and vpn-use-01. Incident INC2041 is open against vpn-euw-02 since firmware 6.2.14 was installed.

## Drain before any change

Move sessions off the node first. Set the node to drain in the console and wait until the session count is below 20. Never restart a node with more than 20 live sessions.

## Firmware rollback

Do not roll back 6.2.14 on vpn-euw-02 unless the network lead, Chris Okonkwo, approves it in the incident channel. The maintenance window starts 22:00 and ends 23:30.

## After the change

Check the session count every 5 minutes for 30 minutes. Post the result in the incident channel and update INC-2041.
