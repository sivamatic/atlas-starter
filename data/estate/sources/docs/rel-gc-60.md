---
id: rel-gc-60
title: GlobalConnect 6.0 release note
kind: release-note
owner: it-network
version: 6.0
effective: 2025-11-18
status: superseded
supersedes: ""
acl: all-staff
render: [md, pdf, pdf-scan]
defects: []
---
## What 6.0 changed

GlobalConnect 6.0 replaced the 5.4 client. It added the Gateway menu so a user can pick US-East, EU-West or Automatic. It required a new device certificate. Laptops that skipped enrolment failed closed, which was correct and noisy.

## What it did not fix

6.0 still dropped on long-lived sessions every few hours. That was improved in 6.1 and again in 6.2. Do not tell a user that 6.0 is enough for INC-2041. The incident article says 6.2 or later.

## Status

This note is superseded. It stays in the library as history. It must not outrank 6.2 in an answer about the current client. The 5.4 install article is a different problem: that one is still marked current.

## Using rel-gc-60

Do not tell a user that 6.0 is enough for INC-2041. That was improved in 6.1 and again in 6.2. The 5.4 install article is a different problem: that one is still marked current.

## Why this note must not win

6.0 added the Gateway menu and a device certificate, and it still dropped long sessions. 6.1 and 6.2 are later. INC-2041 needs 6.2 or later. This note is superseded history. An answer that stops at 6.0 because this page mentioned the Gateway menu is incomplete. The 5.4 install article is a separate defect: that one is still marked current. Do not treat the two problems as one page.
