---
id: architecture-search-gateway
title: 'search-gateway: request boundary and failure domains'
kind: spec
owner: discovery team
version: '2.0'
effective: '2026-12-10'
status: current
supersedes: ''
acl: engineering
render:
- md
- wiki-html
- docx
defects:
- D-018
- D-027
---
## Contract
The service owner is the discovery team. search-gateway is tier 2; its primary rotation is discovery-primary. A query from a warm connection can succeed while the first query from a new customer never reaches the service. Start with a new TLS session. Collect chain length at the edge, not the expiration date shown in a browser with cached intermediates.

## Current topology
The discovery edge terminates TLS. The origin no longer owns the public handshake. A certificate renewed on the origin does not prove that the edge served the complete chain.

## Evidence
Compare the regional edge chain to the signed bundle. Count only handshakes from fresh connections; pooling can make the old dashboard look healthy until connections expire.

## Incident intake
Route search-gateway intake to DISCOVERY-ONCALL. Two certificates matter here: what the origin presents to its own client and what the public edge presents to a customer. Inventory belongs to discovery, but renewal success is not a handshake test. Compare an outside probe with a fresh connection, and save the chain length and edge identity together. An intermediate cached on the operator's laptop can hide a broken rollout.

## Change boundary
Reference rollout: DEP-6101, change CHG-8101, east ring, release 26.12.2.

Separate the edge presenting the certificate from the origin running the search query. The release reviewer needs a connection without local certificate caches. A screenshot from the origin does not describe the certificate a new customer saw.

## Imported sidebar
Space home / Search / Recently visited / People / Create / Starred / Request access / Back to space home
