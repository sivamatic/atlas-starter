---
id: kb-vpn
title: VPN drops and the EU-West workaround
kind: kb
owner: it-network
version: '3.4'
effective: 2026-10-28
status: current
supersedes: ''
acl: all-staff
---

# VPN drops and the EU-West workaround

## What you are seeing

Since 27 October 2026 the GlobalConnect VPN client may disconnect every few minutes, or pages load slowly while it says connected. That pattern is incident INC-2041. It affects the EU-West gateway only. US-East is not affected.

The client often shows ERR_TUN_0x52 at the moment of the drop. That code means the tunnel died. It does not mean your password is wrong.

## Workaround during INC-2041

Open GlobalConnect, choose Settings, then Gateway, and pick US-East. Disconnect and connect again. Your session stays on US-East until you change it back. Expect slightly slower pages from Europe; that is normal while the workaround is in place.

## When to contact the service desk

If US-East also drops, or the client will not start, write to servicedesk@meridian.example with the time of the drop and the error code. Do not reinstall the client unless the service desk asks you to.
