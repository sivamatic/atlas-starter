---
id: accrual-review
title: Accrual review - receipts not invoiced
kind: sop
owner: accounts-payable
version: '2.1'
effective: '2026-11-01'
status: current
supersedes: ''
acl: finance
render:
- md
- docx
defects:
- D-007
---
## Decision at the desk
For goods received but not invoiced, retain the receipt and calculate the open value at PO unit price. Working day 2 is the accrual deadline.

## When the usual answer is wrong
One analyst annotated the file GRNI/JV/CC. It means goods received not invoiced, journal voucher and cost center, not three separate liabilities.

## Worked example
Forty pieces arrived at a PO price of 12.50 each. No invoice matched those goods at cutoff. The provisional basis is 500 in the order currency. If a later invoice covers only 25 pieces, the remaining 15 must stay visible for next month's review.

## What the reviewer signs on day two
Separate three populations: no receipt, receipt without invoice and receipt with a parked invoice. A draft requisition alone cannot support a goods accrual. A parked invoice might already have a separate manual accrual; look for the receipt key in the previous workpaper before proposing another one. Record the expected reversal period. Keep the buyer's estimate and the posted journal in different columns so the controller can tell which balance is still provisional.

**Evidence retained:** receipt line, journal voucher and cost center.

## Reviewer check
Which receipt line has an actual uninvoiced quantity at cutoff, and which unposted amount is only a provisional estimate supplied by the purchasing sponsor?
