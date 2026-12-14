---
id: kb-windows-update
title: Windows update and the VPN client
kind: kb
owner: it-endpoint
version: 1.0
effective: 2026-10-05
status: current
supersedes: ""
acl: all-staff
render: [md, wiki-html]
defects: []
---
## The order

Install Windows updates before you open a VPN ticket about a new drop. A pending reboot holds the GlobalConnect driver in a half-updated state. The client then shows connected and passes no traffic. Restart, let the update finish, then test US-East if the date is inside INC-2041.

## Deferral

Staff laptops defer quality updates by 7 days. Feature updates defer by 30 days. You cannot click 'get the latest' to jump the deferral. The 14 October 2026 quality update is the one that emptied Outlook search on some Latitude 5450 units. That is the search article, not a reason to pause all updates.

## Do not

Do not disable the Windows Update service. Application control puts it back, and the attempt is logged. A laptop with the service disabled fails the next compliance check and loses VPN at the certificate step, which then looks like INC-2041.

## Using kb-windows-update

You cannot click 'get the latest' to jump the deferral. Feature updates defer by 30 days. A laptop with the service disabled fails the next compliance check and loses VPN at the certificate step, which then looks like INC-2041.

## Client after the update, not before

Let Windows update finish, reboot, then open GlobalConnect. Updating the VPN client in the middle of a Windows update leaves the tunnel driver half-registered. The desk sees that as a client fault, not as INC-2041. Deferral of feature updates is an endpoint policy, not a choice in Settings you make before a customer call. Do not uninstall 6.2 to "let Windows finish". Call the desk if the client is missing after the reboot.
