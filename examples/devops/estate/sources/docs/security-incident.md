---
id: security-incident
title: Security incident intake (security only)
kind: policy
owner: security-team
version: '2.0'
effective: '2026-10-18'
status: current
supersedes: ''
acl: security
render:
- md
- wiki-html
defects: []
---
## Intake
A suspected breach is never routed through the normal queues. Page the security on-call directly and mark the incident restricted, so only the security group can read the timeline.

## Evidence
Do not restart or reimage an affected host before security has taken a disk snapshot.

## Restricted timeline
A page receipt proves that security was contacted; it is not permission to share the evidence. Keep the restricted timeline separate from the general availability investigation. Record who collected each artifact, its digest, capture time and evidence hold. Preserve the original and do analysis on an authorized working copy. Give other teams an approved impact statement rather than a copy of the restricted case. Release routine retention only after the security owner clears the hold.

## Parallel availability investigation
A separate team can still investigate an availability symptom, but it does not inherit the security timeline. Give it only the service health observation that security cleared for that audience. A request to restart a host for availability must pause at the evidence boundary. Write down what portion of the fleet remains available for safe testing. A later reviewer should be able to tell why evidence was preserved, which facts were shared and who made each decision.
