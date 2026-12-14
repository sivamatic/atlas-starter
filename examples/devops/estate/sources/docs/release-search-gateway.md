---
id: release-search-gateway
title: 'CHG-8101: release 26.12.2 for search-gateway'
kind: release-note
owner: discovery team
version: '2.0'
effective: '2026-12-02'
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
Change CHG-8101 allowed the team to rotate the staged certificate chain. Deployment DEP-6101 landed in east at 2026-12-02T08:50:00Z. Release label: 26.12.2; service: search-gateway; accountable rotation: discovery-primary.

## Empty-cache acceptance
The release artifact contained a staged chain. The change reviewer asked for a probe without cached intermediate certificates, directed to the actual regional edge. Record the certificate chain seen on the wire, not just its subject name. A leaf may have weeks of validity and still be unusable to a new client.

## What would stop expansion
Keep the old bundle available for comparison. Warm connections that survive a deployment cannot certify the new bundle. If the clean handshake and the pooled query disagree, hold the edge rollout while discovery inspects the served chain; do not treat a successful origin renewal as acceptance.

## Incident annotation
INC-4101; east; impact began 2026-12-02T09:03:00Z, 13 minutes after DEP-6101. Observation: One edge served the leaf certificate without its intermediate.

A reviewer opening the release receipt later should look for a trace from a fresh handshake at the named edge. A cached browser that displays search results is a useful control, but it does not demonstrate what was served on a new connection.
