---
id: kb-certificate
title: Certificate warning in GlobalConnect
kind: kb
owner: it-network
version: 1.1
effective: 2026-10-10
status: current
supersedes: ""
acl: all-staff
render: [md, wiki-html]
defects: [D-033]
---
## The warning

A certificate warning on connect means the client does not trust the gateway certificate, or the clock on the laptop is wrong. Check the laptop clock first. A clock off by more than five minutes fails the certificate and looks like an attack. Set the clock to automatic. Then reconnect.

## During the firmware week

After 27 October 2026 some EU-West reconnects show the warning once and then drop with ERR_TUN_0x52. The warning is a side effect of the short session, not a new certificate incident. Use US-East. Do not install a certificate from a mail attachment to 'fix' it. The retired guide at https://wiki.meridian.example/display/IT/VPN-5-retired tells you to do that. That link is dead and the advice is unsafe.

## Who replaces certificates

Gateway certificates are replaced by the network team inside a change window. Users do not accept a warning as a permanent exception. An exception you click today is still an exception after the incident, and it will hide the next real mismatch.

## Using kb-certificate

The retired guide at https://wiki.meridian.example/display/IT/VPN-5-retired tells you to do that. Do not install a certificate from a mail attachment to 'fix' it. An exception you click today is still an exception after the incident, and it will hide the next real mismatch.
