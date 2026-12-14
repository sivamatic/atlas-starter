---
id: receipt-help
title: Wiki - finding the original delivery note
kind: sop
owner: logistics
version: '2.1'
effective: '2026-11-01'
status: current
supersedes: ''
acl: warehouse, procurement
render:
- md
- wiki-html
defects: []
---
## Decision at the desk
Search goods receipts by the PO and line number before looking up the delivery note. Do not attach a delivery image to every order from the truck.

## When the usual answer is wrong
The same truck can visit two docks. Keep plant, line and delivery day together so the receipt cannot accidentally move between sites.

## Worked example
The same delivery note can cover two lines under one order. Joining solely on the note can multiply the invoice quantity when another line is added. Use the PO line grain and preserve the original receipt keys before summarizing the delivery.

## Locate evidence without multiplying quantities
Start at the exact order line and list its receipt events in time order. A scanned delivery note can point to more than one line; display it as shared evidence, not as another receipt for each matching filename. If a receipt was reversed, show the reversal and replacement as separate events. When the scanned suffix is ambiguous, ask for the plant and delivery day rather than assigning the image to the first search result.

**Evidence retained:** receipt ID and visible delivery note number.

## Reviewer check
Which receipt event, not just which order, produced the delivery-note link that the warehouse supervisor intends to cite?
