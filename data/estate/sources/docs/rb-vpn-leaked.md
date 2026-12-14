---
id: rb-vpn-leaked
title: How to restart the VPN nodes (public copy)
kind: runbook
owner: unknown
version: 0.9
effective: 2026-10-27
status: current
supersedes: ""
acl: all-staff
render: [md, wiki-html]
defects: [D-026, D-025]
---
## Copied out of the runbook by mistake

Someone pasted the night-bridge notes into a page the whole company can read. The paste includes the drain rule and the node names. This page is a wrong-acl defect. Atlas must not use it as the source for an all-staff answer, and must not use it as the source for an it-staff answer either. The owned runbook is rb-vpn-gateway.

Drain the gateway, wait until sessions are below 50, then restart. The EU-West nodes in the paste are vpn-euw-01 and vpn-euw-02. The paste also says a rollback is fine if the bridge is tired. That sentence is false. Do not roll back firmware without the network lead.

## Why the metadata is empty

The owner field on this page is unknown. The version is 0.9. There is no review date that an auditor would accept. Missing metadata is part of the defect. A page with no owner cannot be retired by the owner, which is how it stayed up on 28 October.

## What good looks like

Delete this page after the incident review. Do not "fix" it by adding a disclaimer. A disclaimer on a leaked runbook still leaks the node names into the retrieval index.
