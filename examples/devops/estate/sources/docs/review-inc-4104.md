---
id: review-inc-4104
title: 'INC-4104: blameless review of session creation errors'
kind: postmortem
owner: identity team
version: '2.0'
effective: '2026-12-10'
status: current
supersedes: ''
acl: engineering
render:
- md
- pdf
- docx
- pdf-scan
defects: []
---
## Customer impact
Customers in east had trouble trying to sign in. Severity: Sev1. Impact began 2026-12-05T09:12:00Z and lasted 26 minutes. The service was login-service.

## What happened
CHG-8104 reached the east ring as DEP-6104, revision 26.12.5, at 2026-12-05T08:56:00Z. Returning sessions masked the failure in the regional cold path. The first failed customer check for login-service was at 09:12 UTC, not the moment of deployment.

## Action register
Action: introduce a regional cold-session gate for every identity release. Accountable role: identity duty steward. Due: 2026-12-22. Evidence for closure: a test run on the affected ring with an independent check to test a fresh sign-in in each region.

## Timeline receipt
| Event | UTC | Evidence |
|---|---|---|
| Release reached east | 2026-12-05T08:56:00Z | DEP-6104 |
| Customer impact started | 2026-12-05T09:12:00Z | INC-4104 |
| Recovery observed | 2026-12-05T09:38:00Z | 26 minutes of impact |

## Why the first aggregate looked healthy
The warm-session monitor answered through an already established session. During the first bridge turn support reported failure on new sign-in, not every request carrying an identity. The manager used the regional cold-session evidence to declare Sev 1. The original R-14 remained a draft; support verified R-14b independently after approval. The review counted the 26 minutes that fresh users could not sign in, rather than using the public notice time as the start of impact.
