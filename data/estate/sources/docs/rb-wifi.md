---
id: rb-wifi
title: Wi-Fi controller runbook
kind: runbook
owner: it-network
version: 1.2
effective: 2026-09-14
status: current
supersedes: ""
acl: "it-staff, it-network"
render: [md, pdf]
defects: []
---
## Controllers

Austin and Dublin each have a controller pair. Staff SSID is Meridian-Corp. Guest SSID is Meridian-Guest. Guest has no shared password. Vouchers are issued by the desk tool, not by a controller CLI command a new engineer invents.

## A floor is down

If one floor cannot see Meridian-Corp and VPN from a hotspot works, the fault is local Wi-Fi, not INC-2041. Restart the floor access point only after the controller shows it is the one that stopped beaconing. Do not reboot the controller pair during a VPN bridge. The bridge laptops in the office are on that Wi-Fi.

## Password cache

A password changed in the last day fails on Meridian-Corp until the user signs out of Windows and back in. That is a client cache, not a controller fault. Do not reset the user's password a second time to 'refresh the controller'.

## Using rb-wifi

Do not reboot the controller pair during a VPN bridge. Restart the floor access point only after the controller shows it is the one that stopped beaconing. Do not reset the user's password a second time to 'refresh the controller'.

## Controller versus cache

A whole floor down is a controller or an access-point fault. One laptop that fails only after a password change is the cache on that laptop. Sign-out fixes the cache. It does not fix a dead controller. Do not push a new staff PSK to the controllers because a 2024 page still shows Welcome2024. Guest access is vouchers. The controller change is a normal change with a window, not a bridge improvisation.
