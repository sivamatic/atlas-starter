---
id: release-token-service
title: 'CHG-8105: release 26.12.6 for token-service'
kind: release-note
owner: identity team
version: '2.0'
effective: '2026-12-06'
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
Change CHG-8105 allowed the team to shorten the signer metadata refresh interval. Deployment DEP-6105 landed in central at 2026-12-06T08:58:00Z. Release label: 26.12.6; service: token-service; accountable rotation: identity-primary.

## Signer reader load
A shorter refresh interval changes traffic at the metadata reader as well as cache freshness. The canary must include workers that start with an empty cache. Compare their observed signer version with a warm worker’s version. A successful signature from cached metadata is not evidence about the first read.

## What would stop expansion
Stage the new interval on one ring and examine the distribution of refresh times, not just its average. A cluster of misses in the same second can overwhelm a shared reader. Keep token bytes out of the acceptance evidence; key versions and reader timings answer the release question.

## Incident annotation
INC-4105; central; impact began 2026-12-06T09:15:00Z, 17 minutes after DEP-6105. Observation: A cache miss sent every worker to the same metadata reader.

An operator can compare rollout rings without copying credentials. Keep a version label, the cache age and the observed reader duration for each probe. A trace that contains an actual token is not an acceptable release attachment. Check whether the worker was cold when its sample began.
