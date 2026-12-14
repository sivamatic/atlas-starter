---
id: receipt-wiki
title: Wiki export - entering a partial receipt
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
defects:
- D-012
---
## Decision at the desk
In GR-POST enter only the quantity physically counted. Leave the undelivered balance open against the same order line.

## When the usual answer is wrong
A second truck on the same day gets a distinct receipt. Matching the whole order against the first delivery would hide a shortage.

## Worked example
An order line requests 60 pieces. The first truck unloads 37 and the second unloads 23. The first receipt is for 37, not 60. The two receipt keys together support the final full count without erasing the time gap between deliveries.

## What the open quantity column means
An order balance is a commitment still to be received, not a physical shortage by itself. After each delivery compare the posted cumulative quantity with the line commitment and the remaining delivery schedule. A later receipt can complete a partial without making the earlier receipt wrong. If a delivery is under dispute, keep the carrier note attached to the relevant event and leave the open balance visible to procurement.

**Evidence retained:** two receipt keys with the original order line.

## Reviewer check
If the second truck never arrives, can the buyer recover the outstanding quantity without editing or discounting the first truck's valid receipt?
