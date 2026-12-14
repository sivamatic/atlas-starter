---
id: architecture-token-service
title: 'token-service: request boundary and failure domains'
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
The service owner is the identity team. token-service is tier 1; its primary rotation is identity-primary. An active session may survive more than one signer refresh. Sample token refresh separately from first login. Bucket by signer version rather than by user, and never copy the token bytes into a graph label.

## Current topology
Workers read signer metadata from regional caches. The metadata reader is shared across rings. A low average latency can hide a burst in which every worker misses at the same time.

## Evidence
Compare cache age, refresh rate and reader latency at the same boundary. A good signature from a warm cache is not evidence that a worker starting now can load current metadata.

## Incident intake
Route token-service intake to IDENTITY-ONCALL. Validation of a live session, issuance of a new session and refresh of an existing token are separate operations. Record the signer version and the ring, not the credential. A shared metadata reader sits outside either worker ring. A deployment to just one ring can change load on the shared reader and alter the comparison ring without changing its release.

## Change boundary
Reference rollout: DEP-6105, change CHG-8105, central ring, release 26.12.6.

Inspect refresh cadence at the shared metadata reader. Later worker-ring promotions can change the total request burst without changing the reader release. Document the version carried by the worker rather than assuming it from a deployment label.
