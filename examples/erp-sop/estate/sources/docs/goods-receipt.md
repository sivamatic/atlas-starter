---
id: goods-receipt
title: SOP - goods receipt at the warehouse
kind: sop
owner: logistics
version: '2.1'
effective: '2026-10-02'
status: current
supersedes: receipt-next-day
acl: warehouse, procurement
render:
- md
- pdf
- wiki-html
defects: []
---
## Posting a goods receipt
Post the goods receipt in transaction GR-POST on the day the delivery arrives. Count the pallets against the delivery note before you post.

## Damaged deliveries
If a delivery arrives damaged, post it to the blocked stock location QA-HOLD and photograph the damage. Quality inspects blocked stock within 2 working days.

## Worked example
An order line requests 60 pieces. The first truck unloads 37 and the second unloads 23. The first receipt is for 37, not 60. The two receipt keys together support the final full count without erasing the time gap between deliveries.

## What to do when one delivery is incomplete
Post the actual count on the correct PO line rather than the quantity a driver expected to deliver. If the second carton arrives later, make another receipt tied to the same open line. Keep the delivery note and photos under the receipt ID. Do not backfill the first receipt to the ordered count just to help an invoice match. The dock confirms physical receipt; AP determines what can be paid.

**Evidence retained:** signed ERP event, reviewer and original source key.

## Reviewer check
Could the next shift distinguish an accepted receipt from an unverified packing list on the evidence attached to the line?
