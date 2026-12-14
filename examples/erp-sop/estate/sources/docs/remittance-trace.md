---
id: remittance-trace
title: Trace a payment advice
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
defects:
- D-015
---
## Decision at the desk
Find the paid invoice in the payment register by invoice ID. The old printer uses 00001 for NW-PO-00001; confirm the vendor before expanding the key.

## When the usual answer is wrong
Do not confuse an advice issue date with settlement. If the run reference is blank, ask treasury for the accepted return file.

## Worked example
A supplier says an order was paid because it received an advice on Tuesday. AP finds the document in the proposal but cannot find an accepted bank return. Record the status as unconfirmed, not settled, and give treasury the run reference rather than a copied amount.

## When the advice covers several invoices
Identify the accepted payment run and settlement currency, then follow the invoice allocation details. The same supplier may have multiple orders due on the same day. Matching on amount alone can attach the payment to the wrong invoice. For a legacy reference keep the abbreviated string beside the confirmed canonical key. If the bank result is missing, tell the requester what is known about the proposal without stating that settlement occurred.

**Evidence retained:** invoice-to-payment link and settlement date.

## Reviewer check
If the supplier quotes only the advice number, can treasury trace an accepted return file and its value date?
