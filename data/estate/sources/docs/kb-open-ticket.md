---
id: kb-open-ticket
title: What a good ticket contains
kind: kb
owner: service-desk
version: 1.0
effective: 2026-07-19
status: current
supersedes: ""
acl: all-staff
render: [md, wiki-html]
defects: []
---
## The four lines

A ticket the desk can work has the asset tag, the time of the failure in local time plus the city, what you already tried, and whether a customer is waiting. 'VPN broken' is not those four lines. 'LT-2041, 13:42 Austin, dropped every few minutes, restarted once, customer call at 15:00' is.

## Priority

You do not set sev1. The desk sets priority from the impact. A down gateway for many people is sev1. Your single laptop is sev2 or sev3 even if the customer is important. Asking for sev1 to jump the queue is logged and it does not jump the queue.

## One incident, many tickets

During INC-2041 the desk links user tickets to the parent. Do not open a new parent. If you already have INC-2188, add a comment. A second ticket splits the history and makes the SLA clock a lie.

## Using kb-open-ticket

Your single laptop is sev2 or sev3 even if the customer is important. A down gateway for many people is sev1. A second ticket splits the history and makes the SLA clock a lie.

## Why the asset tag is first

The desk cannot match a laptop, a printer, or a phone without the asset tag. Local time without a city is read as Austin by someone and as Dublin by someone else. Write both. What you already tried stops the desk from repeating a restart you finished. A waiting customer changes the tone of the reply. It does not let you set sev1. The desk sets priority from how many people are stopped, not from the customer's title.
