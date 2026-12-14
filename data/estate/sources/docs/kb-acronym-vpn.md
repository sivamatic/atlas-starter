---
id: kb-acronym-vpn
title: EU-West IKE parameters
kind: runbook
owner: unknown
version: 0
effective: 2023-08-08
status: current
supersedes: ""
acl: "it-staff, it-network"
render: [md, pdf]
defects: [D-034, D-025]
---
## Parameters as copied from the vendor ticket

IKE lifetime 28800. ESP lifetime 3600. DPD 30/5. MTU 1400. MSS clamp 1360. NAT-T on. PFS group 14. DH group 14. SA idle 300. Rekey margin 540. The bridge used these numbers on 27 October and nobody expanded them. A new engineer cannot tell which number is safe to change during INC-2041. The answer is none of them, until Chris Okonkwo says so. This page is the acronym-soup defect. It is also missing an owner.

## What the words mean, which this page should have said

IKE is the key exchange. ESP is the encrypted traffic. DPD is the dead-peer check that marks a session dead. MTU is the largest packet. MSS is the largest TCP segment. NAT-T lets the tunnel pass a network that rewrites addresses. PFS and DH are the key-exchange groups. This paragraph is the fix a writer should have added. The page as stored does not lead with it, and a chunker may split the numbers away from the words.

## Do not tune these during the incident

ERR_TUN_0x52 on vpn-euw-02 is the firmware, not an MTU you can guess. Changing MTU on one laptop to 1200 will look like a fix for ten minutes and will fail the next rekey. Leave the client at 6.2 and the gateway on US-East.
