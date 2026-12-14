---
id: payment-file
title: Treasury payment proposal review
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
Freeze the proposal list before treasury approval. Compare its currency control totals to the payment register; a blank settlement date means not settled.

## When the usual answer is wrong
A scheduled item must not become paid when a remittance draft is printed. Match the return file to the proposal reference and invoice key.

## Worked example
The control sheet lists three USD invoices at 120, 80 and 300. Their USD control total is 500. A fourth invoice at 90 EUR belongs in a separate control total. A single combined total of 590 cannot reconcile either settlement currency.

## Reject an incomplete bank acknowledgment
Check the payee count as well as the control amount for each currency. Two omitted low-value items and one duplicated item can leave a plausible-looking total. Compare the accepted file reference and individual returned items with the frozen proposal. If the return shows only partial acceptance, mark only the confirmed payments settled. Keep the remainder scheduled or on hold as appropriate; never settle the whole batch because a single acknowledgment arrived.

**Evidence retained:** bank acceptance reference and run control totals.

## Reviewer check
Compare the run reference on the signed proposal with the returned file before relying on an aggregate acceptance count.
