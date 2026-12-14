---
id: architecture-login-service
title: 'login-service: request boundary and failure domains'
kind: spec
owner: identity team
version: '2.0'
effective: '2026-12-10'
status: current
supersedes: ''
acl: engineering
render:
- md
- wiki-html
- docx
defects: []
---
## Contract
The service owner is the identity team. login-service is tier 1; its primary rotation is identity-primary. A user with a live session bypasses the path used by a new sign-in. Test with an empty session and measure by region. A failure across one whole region is Sev 1 even when the global traffic graph is mostly green.

## Current topology
Session creation now depends on a regional cache; an existing session may be validated locally. A health check that reuses yesterday's session never exercises the cold path.

## Evidence
Use a fresh identity fixture in the affected region. Compare creation errors with session validation separately. Do not attach real session material to a timeline or an email.

## Incident intake
Route login-service intake to IDENTITY-ONCALL. The identity team owns the creation path even when a customer initially describes a checkout failure. Determine whether the customer can start a fresh session before assigning the basket flow to payments. Separate the region in which the user tried to sign in from the location of the support desk; only the former identifies the affected cache.

## Change boundary
Reference rollout: DEP-6104, change CHG-8104, east ring, release 26.12.5.

Cold-session probes belong in each region. Leave the warm-session graph visible beside them so a responder can explain why traffic that was already signed in still succeeded. Global aggregation is the wrong scope for deciding regional sign-in severity.
