---
id: KB-101
title: VPN troubleshooting for staff
kind: kb
owner: Jo Alvarez
version: "2.1"
effective: 2026-03-03
status: current
supersedes: KB-100
acl: all-staff
render: [md, wiki-html, pdf]
defects: []
---
## Symptoms
GlobalConnect shows "Reconnecting" every few minutes, usually on the EU-West gateway. Calls drop and file uploads
stop half way.

## What to do now
1. Open GlobalConnect and choose **Settings > Gateway**.
2. Pick **US-East** instead of EU-West. You do not need to restart your laptop.
3. If it still drops, check that you run GlobalConnect **6.2** or later (Help > About).

## Why this happens
Incident INC-2041: packet loss on the EU-West gateway after a firmware update on 2 March 2026. The network team
expects a fix this week. See [the remote access policy](POL-210) for who may use the VPN.

| Gateway | Region | Status |
|---|---|---|
| vpn-euw-01 | EU-West | degraded |
| vpn-use-01 | US-East | ok |

## Still stuck?
Raise a ticket in the IT portal with the words "VPN drops" and your GlobalConnect version. Do not send your
password to anyone, including IT.
