---
id: field-guide-checkout-api
title: 'checkout-api: first-response field guide'
kind: runbook
owner: payments team
version: '2.0'
effective: '2026-12-10'
status: current
supersedes: binder-checkout-api
acl: oncall
render:
- md
- pdf
- wiki-html
- pdf-scan
defects:
- D-015
---
## Start with the basket
Choose one failed checkout and find its order receipt, not just its cart view. Was there a committed order after the caller received a timeout? Keep its opaque basket reference in the private timeline. Use the same time range on the checkout graph and the deploy graph before assigning the failure to the latest marker.

## Response boundary
If the threshold stays above two percent after 15 minutes, contact the payments secondary under the checkout runbook. First assess scope: a complete loss of checkout is Sev1 rather than a routine Sev2 escalation. The timeout profile comes from the current release ring, so the old fleet-restart card is not a fix.

## Recovery test
In west during INC-4100, the operator had to watch the 5xx rate for 10 minutes. A release of checkout-api was already visible on the graph before the customer's first failure; preserve both the DEP-6100 timestamp and the independent checkout 5xx observation.

## Desk handoff
Rotation: payments-primary. Queue: PAY-ONCALL. Case reviewed: INC-4100, 18 minutes of impact.

Log the first order attempt and the receipt outcome under the same basket reference. If the receipt appears late, give support the customer-visible delay; do not advise a second purchase merely to make the dashboard turn green.
