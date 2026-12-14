---
id: kb-vpn-split
title: "VPN split tunnel: what stays local"
kind: kb
owner: it-network
version: 1.4
effective: 2026-09-20
status: current
supersedes: ""
acl: all-staff
render: [md, wiki-html]
defects: []
---
## What split tunnel means

GlobalConnect sends Meridian traffic through the tunnel and leaves ordinary web traffic on the local network. A video call to a customer bridge that is not on a Meridian domain stays local. The intranet, the file shares and the HR portal go through the tunnel. If a page is slow only when the tunnel is up, it is on the tunnel path.

## EU-West and split tunnel

INC-2041 drops the tunnel. Local web may keep working, which is why a speed test looks fine while the share dies. That split is the diagnosis. Do not turn split tunnel off to 'force everything through US-East'. The off switch is not in the user client. It is a gateway policy. Asking the desk to disable it for one laptop is a change, not a ticket workaround.

## DNS

Meridian names resolve inside the tunnel. A name that resolves to a public address while you are connected is a split-DNS miss. Capture the name and the time. Do not edit the laptop hosts file. A hosts file edit survives a rebuild and becomes a ghost outage next year.

## What split tunnel does not fix

Split tunnel keeps some traffic off the VPN. It does not keep a session alive when EU-West is dropping. INC-2041 still needs US-East until the status page clears. DNS for internal names must go through the tunnel. If an internal name resolves on Meridian-Guest, you are not on split tunnel. You are off the staff network. Rejoin Meridian-Corp or the VPN before you open a file share.
