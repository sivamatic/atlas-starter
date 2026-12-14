---
id: faq-vpn
title: VPN FAQ
kind: faq
owner: service-desk
version: 1.0
effective: 2026-10-28
status: current
supersedes: ""
acl: all-staff
render: [md, wiki-html]
defects: []
---
## Does a restart fix INC-2041?

A restart is the step after US-East still drops. It is not the first step. The first step is the gateway change. A restart on Automatic will drop again.

## Which version?

6.2 or later. 6.2.1 on the laptop and 6.2.14 on the gateway are both in the 6.2 line. 5.4 is not.

## Can I stay on US-East forever?

No. Switch back to Automatic when the status page clears INC-2041. US-East is the spare.

## What to include if you still need a ticket

Include the time it dropped, the gateway name on the client, and the laptop asset tag. Priya Nair's open ticket INC-2188 already has those lines for LT-2041. Add a comment rather than opening a second parent. The parent is INC-2041. The client code ERR_TUN_0x52 belongs in the comment. It does not mean the password is wrong.

## What a second restart proves

If US-East holds and Automatic does not, the client is fine and the EU-West gateway is the fault. A second restart on Automatic only creates another short session. Leave the client on US-East until the status page clears INC-2041. Then return to Automatic. Do not install 5.4 to "get the old menu back". The Gateway menu has been there since 6.0. The version you need is 6.2 or later.
