---
id: rb-exchange
title: Mail queue runbook
kind: runbook
owner: it-endpoint
version: 1.1
effective: 2026-07-11
status: current
supersedes: ""
acl: "it-staff, it-endpoint"
render: [md, pdf]
defects: []
---
## Queue

A stuck outbound queue is a mail incident, not a VPN incident. Check the queue depth before you declare email degraded on the status page. The status page on 28 October says email is ok. Do not flip it because one mailbox is full.

## One mailbox

A full mailbox is the user's quota. Shared mailboxes have a higher quota and a named owner. ap-invoices@meridian.example is owned by finance. The desk does not raise the quota from a chat message. The owner approves.

## Phones

Outlook reset on a phone keeps mail on the server. If a user says reset deleted mail, look at the server before you restore a backup. The backup is 24 hours behind and will wipe the morning's mail if you restore it over a healthy mailbox.

## Using rb-exchange

Shared mailboxes have a higher quota and a named owner. ## One mailbox A full mailbox is the user's quota. The backup is 24 hours behind and will wipe the morning's mail if you restore it over a healthy mailbox.

## Quota and the status page

ap-invoices@meridian.example is owned by finance. The desk does not raise that quota from a chat line. A full personal mailbox is the user's quota, not an email outage. The status page on 28 October says email is ok. One stuck mailbox does not flip that line. If someone says an Outlook reset deleted mail, check the server first. A backup restore is 24 hours behind and will wipe the morning's mail if the mailbox was healthy.
