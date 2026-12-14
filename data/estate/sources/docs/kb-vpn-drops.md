---
id: kb-vpn-drops
title: VPN drops and the EU-West workaround
kind: kb
owner: it-network
version: 3.4
effective: 2026-10-28
status: current
supersedes: ""
acl: all-staff
render: [md, wiki-html, pdf]
defects: []
---
## What you are seeing

Meridian staff connect to internal systems through GlobalConnect VPN. Since 27 October 2026 the client may disconnect every few minutes, or pages may load slowly while it says connected. That pattern is incident INC-2041. It affects the EU-West gateway. US-East is not affected.

The client often shows ERR_TUN_0x52 at the moment of the drop. That code means the tunnel died. It does not mean your password is wrong, and it does not mean your laptop must be rebuilt.

## Workaround during INC-2041

Open GlobalConnect. Choose Settings, then Gateway, and select US-East. Disconnect and connect again. Leave the client on US-East until the incident is closed on the status page. Switch back to Automatic when the status page says INC-2041 is closed. Do not stay on US-East after the close. US-East is the spare path, not the new default.

If you are in Frankfurt, Dublin or London, US-East will be slower. It will still hold a session. A slow session is better than a session that drops during a customer call.

## If it still drops

Restart your laptop, then check that you are on GlobalConnect 6.2 or later. Version 5.4 is not supported for this incident. If Software Centre still offers 5.4, do not install it. If the VPN still drops on US-East, ask Atlas to open a ticket and include the time it dropped, the gateway name on screen, and the asset tag of the laptop.

## What the desk will not do

The service desk will not roll back gateway firmware from a user ticket. Firmware rollback needs the network lead. The desk will not ask for your password. The desk will not move you to Meridian-Guest to "test the VPN". Guest Wi-Fi cannot reach internal systems, so that test proves nothing.
