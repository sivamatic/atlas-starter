---
id: deposit-handling
title: Supplier deposit clearing
kind: sop
owner: accounts-payable
version: '2.1'
effective: '2026-11-01'
status: current
supersedes: ''
acl: finance
render:
- md
- wiki-html
defects: []
---
## Decision at the desk
Record a deposit as an advance against the vendor and PO. Apply it only when the matching invoice or contractual milestone arrives.

## When the usual answer is wrong
The invoice gross does not shrink because an advance exists. Show both the original liability and the applied deposit in the reconciliation.

## Worked example
Northwind made an advance of 200 on an order worth 1,000. The final invoice still records 1,000 gross. After a validated application of the advance the amount outstanding is 800. The advance voucher and the invoice must both remain traceable.

## Do not clear an advance across suppliers
The purchasing sponsor checks the contractual milestone; AP checks the vendor and PO on both the advance and the invoice. An invoice from a related legal entity is not the same supplier. If an advance was paid in a different currency, obtain the approved settlement calculation instead of subtracting the two bare numbers. Show any residual advance separately on the vendor reconciliation until the next milestone or refund is documented.

**Evidence retained:** advance voucher, application and remaining balance.

## Reviewer check
Does the correct legal vendor own both sides of the proposed application, and is the residual a payable, an unapplied advance or an unresolved currency difference?
