---
id: POL-210
title: Remote access and VPN policy
kind: policy
owner: Information Security
version: "3.0"
effective: 2026-01-15
status: current
supersedes: ""
acl: all-staff
render: [pdf, docx, eml-attachment]
defects: [D-003, D-004]
---
## Purpose
This policy says who may connect to Tailwind systems from outside the office, with which devices, and how the
connection must be protected. It applies to employees, contractors and temporary staff.

## Who may use the VPN
Employees with an active account may use GlobalConnect from a company laptop. Contractors may use it only after
onboarding is complete and their manager has approved access in the IT portal. Personal devices may not connect
to the VPN; use the web apps through single sign-on instead.

## Device requirements
| Requirement | Minimum | How it is checked |
|---|---|---|
| GlobalConnect client | 6.2 | Posture check at connect |
| Disk encryption | On | Posture check at connect |
| OS patches | Within 30 days | Monthly compliance report |
| MFA | Authenticator app | Sign-in policy |

## Session rules
Sessions end after 12 hours or 60 minutes idle. Split tunnelling is off. Do not share VPN sessions or
credentials. Report a lost laptop to the helpdesk within 1 hour.

## Exceptions
Exceptions need written approval from Information Security and are reviewed every 90 days.

## Review
Information Security reviews this policy every year. Next review: January 2027.
