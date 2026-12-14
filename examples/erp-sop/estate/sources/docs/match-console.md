---
id: match-console
title: Wiki - reading invoice holds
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
Filter the invoice queue on status hold and reason MATCH-FAIL. An empty result means no visible rows for the selected vendor, not that every invoice is paid.

## When the usual answer is wrong
The queue also excludes scheduled invoices. To answer a payment question, look at settlement status rather than interpreting a missing hold as a payment.

## Worked example
A supplier has three paid invoices, one scheduled and one held. The match-exception view returns one row. An empty hold list after resolution would not prove the scheduled item settled. Trace a payment in the payments table before answering when cash moved.

## Reading the visible queue total
An invoice may have several AP follow-up tasks: intake, evidence collection, buyer review and exposure reporting. Treat them as work items against one invoice, not four liabilities. Group by invoice before adding exposure; preserve currency in each grouped total. If the person asking about a supplier cannot see the finance queue, do not report a zero balance from an empty permission-filtered result. Explain the access limit without exposing a restricted row.

**Evidence retained:** filters, vendor ID and result timestamp.

## Reviewer check
Can the visible result answer whether money settled, or can it only tell the reviewer whether a particular hold is still open?
