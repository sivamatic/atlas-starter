---
id: rel-gc-62
title: GlobalConnect 6.2 release note
kind: release-note
owner: it-network
version: 6.2
effective: 2026-09-15
status: current
supersedes: ""
acl: all-staff
render: [md, pdf, docx, pdf-scan]
defects: [D-016]
---
## Current client

6.2 is the current client. The incident article requires 6.2 or later. The build on the gateways after CHG-4418 is 6.2.14. The client build most laptops have is 6.2.1. Those two numbers are both 6.2. A laptop on 6.2.1 is current enough for the US-East workaround. A laptop on 5.4 is not.

## ERR_TUN_0x52

6.2 surfaces ERR_TUN_0x52 when the tunnel dies on a dead-peer check. During INC-2041 that code means the EU-West gateway, not a bad password. The release note does not tell users to reinstall when they see it. Reinstall is how people land back on 5.4.

## Layout

The PDF of this note is set in two columns so the client changes sit beside the gateway changes. A extractor that reads left column then right column will mix a client step with a gateway step. Read one column at a time. That mix-up is defect D-016, multi-column-pdf.

## Gateway menu

Settings, then Gateway, then US-East, then disconnect and connect. Switch back to Automatic when the status page clears INC-2041. This paragraph matches kb-vpn-drops on purpose. If a future release moves the menu, both pages change in the same week.

## Two builds, one line

Client 6.2.1 and gateway 6.2.14 are both the 6.2 line. A laptop on 6.2.1 is current enough for US-East. ERR_TUN_0x52 during INC-2041 names the EU-West gateway, not a bad password. Do not reinstall. Reinstall is how people land on 5.4. Read this note one column at a time. The two-column PDF mixes a client step with a gateway step if you read across. That mix-up is D-016.
