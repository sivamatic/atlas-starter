---
id: release-payment-gateway
title: 'CHG-8103: release 26.12.4 for payment-gateway'
kind: release-note
owner: payments team
version: '2.0'
effective: '2026-12-04'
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
Change CHG-8103 allowed the team to reduce the standby connector concurrency cap. Deployment DEP-6103 landed in west at 2026-12-04T08:54:00Z. Release label: 26.12.4; service: payment-gateway; accountable rotation: payments-primary.

## Standby concurrency cap
This rollout changes how much work may enter the standby connector. Test a delayed settlement batch alongside normal authorizations. The relevant counters are queue age, distinct logical payments and unknown outcomes. Comparing request throughput alone rewards repeated client attempts without showing whether a payment eventually settled.

## What would stop expansion
The integration owner asked the canary reviewer to follow one delayed reference through reconciliation. If the originating client times out and the processor later accepts the reference, keep the outcome unknown until the ledger resolves it. A blind replay under a new reference is not part of this release.

## Incident annotation
INC-4103; west; impact began 2026-12-04T09:09:00Z, 15 minutes after DEP-6103. Observation: The standby connector queued attempts behind a slow settlement batch.

Compare the unknown-outcome bucket before and after the standby cap changes. Apparent growth in authorization volume is not enough to call the rollout successful; a surge of retries from the same few delayed payments can produce that pattern. The release reviewer needs a resolved outcome, not another retry count.
