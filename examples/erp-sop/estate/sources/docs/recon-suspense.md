---
id: recon-suspense
title: Suspense account reconciliation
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
Reconcile suspense by source reference. Keep an owner and aging date for each unmatched item; do not net different counterparties.

## When the usual answer is wrong
A small residual after an import can be a missing sign. Trace both the debit and credit before proposing a rounding entry.

## Worked example
An opening suspense balance of 800 plus a debit of 100 and a credit of 250 leaves 650 on the same sign convention. A matched pair with opposite signs can clear; two unrelated customer references must remain separate despite the same numeric amount.

## Reconciling an apparent zero
A zero ending balance may hide two unrelated open items of opposite signs. Match each by source event, entity and currency before declaring the account cleared. Keep an aging date and named owner for any unresolved line, even when the total looks small. If the next import corrects an original error, link the correction to the original event. Do not clear the old row manually and then accept the correction as new activity.

**Evidence retained:** opening balance, movements and unmatched closing items.

## Reviewer check
When the net balance is zero, can the reviewer still identify two unrelated aged items requiring different owners and different corrective actions?
