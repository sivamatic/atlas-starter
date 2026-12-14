---
id: cutover-control
title: Batch interface replay after a timeout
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
defects: []
---
## Decision at the desk
Before replaying a posting batch, search the audit trace by correlation ID. Replay only missing source records using the original idempotency key.

## When the usual answer is wrong
A timeout after posting can mean the acknowledgment was lost. Starting a new batch with new keys can duplicate every booked invoice.

## Worked example
A clerk sees a timeout after submitting a debit and credit. Both lines exist under one journal and sum to zero. Do not create a second journal to obtain a successful screen message. Attach the original correlation key and committed result to the support case.

## Recover from a lost acknowledgement
First separate a rejected request from a committed request whose response was lost. Match the batch source, transaction ID and expected balanced lines. If only part of the batch exists, isolate the missing records and retain the original identifiers for retries. A copied job with a new run name can pass superficial duplicate checks while posting the same liability twice. After recovery, record the committed row count and control total by currency.

**Evidence retained:** original key, committed result and replay decision.

## Reviewer check
Can the operations owner identify the missing source records without replaying transactions that already committed before the timeout reached the clerk?
