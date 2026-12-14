---
id: ar-statement
title: Statement dispute evidence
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
Send AR the customer account, statement date, currency and disputed line. Keep the original statement even if the customer sends an updated spreadsheet.

## When the usual answer is wrong
A spreadsheet marked final may have overwritten the disputed row. Preserve the statement date so a collector can reconstruct the position.

## Worked example
The customer disputes statement line four. A later extract moves that line to row six after a new sale posts. Save the original statement ID and invoice key; a row number without its source date will point at the wrong line in the next export.

## The statement is a dated claim
Ask the customer which opening balance they used. An apparent difference on this month's invoice can be a payment applied after last month's statement cut. Compare the original invoice, the customer's remittance advice and the dated application record. Return a reconciliation with separate rows for timing, disputed charges and unapplied receipts. Mark unresolved lines for collections; never turn a customer's annotated spreadsheet into a journal import.

**Evidence retained:** statement version plus line-level difference.

## Reviewer check
Can another collector take the dated statement line and reproduce the same opening balance, disputed charge and cash allocation without relying on the latest spreadsheet's row number?
