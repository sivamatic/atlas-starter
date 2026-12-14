---
id: release-checkout-api
title: 'CHG-8100: release 26.12.1 for checkout-api'
kind: release-note
owner: payments team
version: '2.0'
effective: '2026-12-01'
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
Change CHG-8100 allowed the team to switch the gateway client timeout profile. Deployment DEP-6100 landed in west at 2026-12-01T08:48:00Z. Release label: 26.12.1; service: checkout-api; accountable rotation: payments-primary.

## Timeout profile split
The reviewer wanted the first authorization attempt and a follow-up attempt to use their distinct deadlines. The canary test therefore needs a deliberately slow first authorization as well as a fast success. Looking only at immediate successes would exercise neither deadline. Keep the order receipt tied to its original basket when comparing the two paths.

## What would stop expansion
A worker refresh was not the experiment. Read the selected profile from the west release ring and compare it with the unchanged population. A processor that answers eventually can still leave too little time for checkout to write the receipt. Stop expansion if the new ring alone produces gateway timeouts.

## Incident annotation
INC-4100; west; impact began 2026-12-01T09:00:00Z, 12 minutes after DEP-6100. Observation: The canary used the short timeout even on the first attempt.

The failed checkout left a useful pair of receipts: the gateway saw an authorization attempt, while checkout did not produce the expected timely order receipt. The payments steward can replay that boundary without reusing any customer's purchase data.
