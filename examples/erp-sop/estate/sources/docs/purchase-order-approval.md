---
id: purchase-order-approval
title: SOP - purchase order approval
kind: sop
owner: procurement-office
version: '2.1'
effective: '2026-09-15'
status: current
supersedes: ''
acl: procurement, finance
render:
- md
- pdf
- wiki-html
defects: []
---
## Approval limits
Create purchase orders in transaction PO-CREATE. Orders up to 10,000 USD need the buyer's manager. Orders above 10,000 USD also need the plant controller. Orders above 100,000 USD also need the CFO.

## Splitting orders
Never split one purchase into several orders to stay under an approval limit. The ERP flags two orders to the same vendor on the same day for review.

## Worked example
The supplier quotes a repair at 9,400 USD and tooling at 800 USD on the same order. Total commitment is 10,200 USD before tax. The manager approves first; the plant controller follows. Dropping the tooling line to get below 10,000 would hide the real commitment.

## Whole-order commitment before release
Check the signed commercial request for related lines and linked same-day orders. A supplier quote split into materials and tooling can still be one commercial purchase. Calculate the complete commitment on the approved currency basis; do not choose the most favorable FX date to avoid an approval. Keep evidence of the buyer's manager decision even when the controller and CFO are required. Additional approval roles are cumulative, not substitutes for the first decision.

**Evidence retained:** signed ERP event, reviewer and original source key.
