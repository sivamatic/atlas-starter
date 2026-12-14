---
id: supplier-stop
title: Supplier stop flag handoff
kind: sop
owner: finance-controls
version: '2.1'
effective: '2026-11-01'
status: current
supersedes: ''
acl: finance-controls
render:
- md
- wiki-html
defects: []
---
## Decision at the desk
Record a controls case before lifting a supplier stop. A purchase order approval does not override a vendor master block.

## When the usual answer is wrong
A verified contact may confirm the delivery but cannot approve their own bank edit. Keep the identity check separate from purchasing approval.

## Worked example
A buyer confirms an urgent production need while a supplier stop is open. The need may be real; it is not evidence that the stop reason has been resolved. Record the expedite request separately and let the independent controls reviewer decide on the stop.

## A stop and a payment hold are different controls
The vendor stop belongs to the master record and may affect multiple transactions. An invoice hold concerns a specific liability. Resolving a short delivery does not lift a supplier-wide fraud stop, and clearing a master issue does not prove that every invoice matches. The controls reviewer identifies which restriction was examined and records the case outcome against that scope. Purchasing can request status without receiving restricted verification details.

**Evidence retained:** controls case, stop reason and independent clearance.

## Reviewer check
Would closing this invoice case inadvertently appear to clear every order and payment belonging to a supplier whose master remains stopped?
