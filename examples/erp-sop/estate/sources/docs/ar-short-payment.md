---
id: ar-short-payment
title: Customer short-payment routing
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
Leave a short payment unapplied until AR identifies the deduction against a customer invoice. Do not post a vendor credit into the customer ledger.

## When the usual answer is wrong
An email footer may mention the parent's account. The customer on the remittance must match the invoice or the collector obtains written allocation.

## Worked example
A customer transfers 980 against a 1,000 invoice. The 20 difference may be a deduction, an error or another invoice allocation. Ask the customer to identify it. A similarly valued 20 vendor credit is a different counterparty and cannot close the short payment.

## Unallocated cash is not a price concession
The collector asks for the customer's remittance reference and the reason for the deduction. Cash application records what was received; sales decides whether the price was disputed and credit control authorizes a write-off when applicable. Do not have the same worksheet quietly do all three jobs. If the customer later pays the missing amount, link that second receipt without rewriting the value date of the first payment.

**Evidence retained:** customer allocation and residual amount.

## Reviewer check
Can the collector trace the difference to an identified customer invoice, or does the account merely contain another open item with a similar amount?
