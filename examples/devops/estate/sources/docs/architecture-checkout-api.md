---
id: architecture-checkout-api
title: 'checkout-api: request boundary and failure domains'
kind: spec
owner: payments team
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
- D-016
---
## Contract
The service owner is the payments team. checkout-api is tier 1; its primary rotation is payments-primary. A green cart page is not a completed purchase. Follow a fresh synthetic basket from submit through the order receipt. The failed cohort returned a gateway timeout before the receipt became visible. Do not count page views or background price refreshes as checkout attempts.

## Current topology
The gateway timeout used to live inside the checkout process. A worker restart picked it up at boot. The client now gets the timeout profile from the release ring; restarting every worker does not change the selected profile.

## Evidence
Inspect completion rate on the canary and on the unchanged ring. A clean authorization probe rules out a processor outage, but says nothing about the time left to write the order.

## Incident intake
Route checkout-api intake to PAY-ONCALL. Ownership changes at the order boundary. When an authorization succeeds but the receipt is absent, give payments the same basket reference and the times of both observations. Do not send an entire payment payload. The team needs enough evidence to tell a slow write from an ambiguous authorization. A retry counter by itself cannot tell those outcomes apart.

## Change boundary
Reference rollout: DEP-6100, change CHG-8100, west ring, release 26.12.1.

The change affects the payment call as seen by checkout. Even if a processor is healthy, a canary can fail to leave time for receipt persistence. Put the client deadline beside the final receipt on the same trace before attributing the error.
