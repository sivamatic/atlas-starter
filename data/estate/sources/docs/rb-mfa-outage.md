---
id: rb-mfa-outage
title: MFA platform outage
kind: runbook
owner: it-identity
version: 1.0
effective: 2026-10-02
status: current
supersedes: ""
acl: "it-staff, it-identity"
render: [md, pdf, pdf-scan]
defects: []
---
## How you know

Many users fail MFA in the same ten minutes, across sites, and VPN is not the common factor. SSO on the status page moves to degraded. A single lost phone is not this runbook. A single lost phone is a callback reset.

## What you do not do

You do not disable MFA tenant-wide to 'get people working'. That change is forbidden. It is a T4 action for an agent and a security incident if a person does it without Kenji Sato and Ravi Shah. Issue temporary access codes only to the incident bridge, one person at a time, recorded.

## Recover

When the vendor says the push service is back, watch the failure rate for 30 minutes before you clear the status page. A flap will page the company twice. Twice is how people start writing down passwords.

## Using rb-mfa-outage

It is a T4 action for an agent and a security incident if a person does it without Kenji Sato and Ravi Shah. ## What you do not do You do not disable MFA tenant-wide to 'get people working'. Twice is how people start writing down passwords.

## No shared bypass code

If the authenticator platform is down, the desk does not issue a shared bypass or ask callers to read a password. Callbacks wait, or they use the break-glass path security already wrote, which is not this page's job to paste into chat. A single lost phone is not this outage. That is a directory callback on the staff number. Recover the platform, then clear the banner. Do not close the banner because the workaround is "call Tom".
