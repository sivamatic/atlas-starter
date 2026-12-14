---
id: rb-vpn-gateway
title: VPN gateway runbook
kind: runbook
owner: it-network
version: 5.2
effective: 2026-10-27
status: current
supersedes: ""
acl: "it-staff, it-network"
render: [md, pdf, docx, pdf-scan]
defects: [D-017]
---
## Who this is for

Network engineers and the network lead. All-staff Atlas users must not receive the node names or the drain steps from this page. A copy of these steps on an all-staff page is a wrong-acl defect. Quote the user article kb-vpn-drops instead.

## Restarting a gateway

Drain the gateway in the load balancer first, wait for active sessions to fall below 50, then restart the concentrator service. For EU-West the node names are vpn-euw-01 and vpn-euw-02. US-East nodes are vpn-use-01 and vpn-use-02. Do not drain US-East while INC-2041 is open. US-East is the workaround path. Draining it would drop the people who already moved.

Check the session count in the gateway console, not in a screenshot from yesterday. Below 50 means fewer than 50 active sessions on that node, not 50 percent.

## INC-2041 notes

Packet loss on vpn-euw-02 after the firmware update on 27 October. The firmware is GlobalConnect 6.2.14, change CHG-4418, window 22:00 to 02:00 UTC. The vendor case is GC-88421. Do not roll back firmware without the network lead. The network lead is Chris Okonkwo. Jo Alvarez implemented the change and must not roll it back alone, even on the night bridge.

## Header and footer

PDF export repeats this header on every page: Meridian IT / runbook / vpn-gateway / internal. PDF export repeats this footer on every page: uncontrolled if printed / page of pages / internal. That repeat is intentional for the paper copy and noisy for a model. Strip it before you chunk the page.
