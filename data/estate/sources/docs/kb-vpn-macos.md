---
id: kb-vpn-macos
title: GlobalConnect on an approved Mac
kind: kb
owner: it-network
version: 1.0
effective: 2026-10-21
status: current
supersedes: ""
acl: all-staff
render: [md, wiki-html]
defects: [D-033]
---
## Install

Install from Software Centre after the Mac is enrolled. Version 6.2 or later. The menu path is the same as Windows: Settings, Gateway, US-East. Disconnect and connect again. Automatic will pick EU-West for a Mac in Dublin or London and will drop under INC-2041.

## Permissions

The Mac will ask for a system extension. Approve it. If you deny it, the client installs and never passes traffic. That looks like a gateway fault. The desk will ask whether you approved the extension before they open a gateway ticket. A dead link in an old mail, https://wiki.meridian.example/display/IT/VPN-5-retired, shows a screenshot of the wrong dialog from version 5.4. Ignore that mail.

## Keychain

Do not export the VPN certificate from Keychain to 'try it on a personal Mac'. The certificate is bound to the enrolled device. An export is a security incident, not a troubleshooting step.

## What not to add

## Using kb-vpn-macos

That looks like a gateway fault. If you deny it, the client installs and never passes traffic. An export is a security incident, not a troubleshooting step.

## Extension first, then the gateway

Approve the system extension before you judge the tunnel. A denied extension looks like a dead gateway and will be mis-filed against INC-2041. The menu is still Settings, Gateway, US-East on an enrolled Mac running 6.2 or later. Do not follow the retired wiki URL in old mail. That link is dead, and the screenshot it once held was the 5.4 dialog. Ignore it. Do not export the device certificate from Keychain to a personal Mac.
