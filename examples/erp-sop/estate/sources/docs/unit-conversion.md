---
id: unit-conversion
title: Case and piece conversion at receiving
kind: sop
owner: logistics
version: '2.1'
effective: '2026-11-01'
status: current
supersedes: ''
acl: warehouse, procurement
render:
- md
- docx
defects:
- D-013
---
## Decision at the desk
Use the packing factor on the approved SKU. A case of 12 is not 12 cases; convert to the PO unit before counting a shortage.

## When the usual answer is wrong
A mixed pallet may carry open cases. Count the loose pieces separately, then add sealed cases times the approved case size.

## Worked example
Four sealed cases at 12 pieces plus one loose piece equals 49 pieces. The handwritten total five is a count of physical packages, not ordered units. Ask the receiver which number they wrote before recording either a short receipt or an overdelivery.

## Do not reuse one item's packing factor for another
Two products can arrive from the same vendor in cartons that look alike but contain different numbers of units. Verify the approved multiplier on the specific SKU and preserve the counted physical packaging evidence. If a pallet contains a broken case, add loose pieces after converting sealed cases. Return the final quantity in the unit on the PO line. A variance in package count alone is not proof of missing goods.

**Evidence retained:** SKU, UOM, pack size and physical count.

## Reviewer check
Check whether the count was recorded before or after open cases were converted to loose pieces on this SKU.
