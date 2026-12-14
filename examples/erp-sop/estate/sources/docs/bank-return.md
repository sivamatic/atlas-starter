---
id: bank-return
title: Payment return triage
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
Post a return to the original payment reference and route it to treasury; do not pay a new account from the return message.

## When the usual answer is wrong
A statement may show a debit and a same-day reversal. Keep the two events separate; reconcile the net movement only after linking both records.

## Worked example
The statement has a payment of 550 and a later return of 550 in the same currency. Net cash is zero; activity is not zero. Retain the original payment and the linked return so the control owner can explain why the liability remains open.

## Cash and payables may disagree for a day
One reconciliation traces the debit and return on the cash statement; another asks whether the supplier liability is open again. Do not infer the second answer from the first. Treasury confirms the return reason and reference. AP checks the original cleared document and records any approved reversal against that item. If the file identifies only a batch, obtain the settlement detail before assigning the entire return to a single invoice.

**Evidence retained:** paired debit and reversal evidence.

## Reviewer check
Does the return identify the individual payment, or has someone assumed that all payments in the original proposal failed because one transfer came back?
