---
id: release-login-service
title: 'CHG-8104: release 26.12.5 for login-service'
kind: release-note
owner: identity team
version: '2.0'
effective: '2026-12-05'
status: current
supersedes: ''
acl: engineering
render:
- md
- docx
- wiki-html
defects: []
---
## Release receipt
Change CHG-8104 allowed the team to roll out the regional session cache. Deployment DEP-6104 landed in east at 2026-12-05T08:56:00Z. Release label: 26.12.5; service: login-service; accountable rotation: identity-primary.

## Cold-session canary
The new cache participates when the customer starts a session. The release reviewer rejected a test that logged in once before the deployment and kept reusing that browser. It measured validation of an existing session, not the cold creation path. Stage a fresh fixture in the target region and hold a working fixture elsewhere for comparison.

## What would stop expansion
The region matters even when the global availability graph is green. If a returning user can continue but a new user in the release region cannot sign in, stop expanding. Keep the login error and ring label in the release receipt without copying session cookies.

## Incident annotation
INC-4104; east; impact began 2026-12-05T09:12:00Z, 16 minutes after DEP-6104. Observation: Returning sessions masked the failure in the regional cold path.

Before promoting beyond the regional cache, review two clearly labeled checks: one creates a session in the canary region and one validates an existing session there. The second may stay green even when the first is blocking every new customer.
