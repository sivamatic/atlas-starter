---
id: payment-calendar
title: Payment run cutoff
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
The proposal freezes at 12:00 plant-local time on the run date. Items verified later move to the next run unless treasury approves an exception.

## When the usual answer is wrong
A posted invoice may be payable but still not in today's frozen file. Read the run register before promising a settlement date.

## Worked example
AP verifies an item at 12:07 plant time after a 12:00 proposal freeze. The ledger may call it scheduled, but it was not automatically inserted in the frozen file. Explain the distinction before a supplier makes shipping decisions based on an assumed payment.

## Communicating with a supplier after cutoff
Distinguish a proposal date from a value date. The proposal is an internal selection that can still change under treasury control; settlement requires the accepted bank result. Read the actual run registry before giving a supplier a date. If an exception is approved after freeze, preserve the original frozen file and the treasury decision authorizing a replacement. A second file with the same name is not evidence that the bank accepted it.

**Evidence retained:** freeze timestamp and signed exception where applicable.

## Reviewer check
When reporting expected settlement, specify whether treasury has accepted the item into a frozen run or AP has merely verified it.
