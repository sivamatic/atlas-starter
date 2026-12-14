---
id: intercompany
title: Intercompany balance confirmation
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
Both entity owners agree intercompany balances by working day 3. Record the currency on each side before comparing.

## When the usual answer is wrong
A local-currency difference may disappear in reporting currency while the underlying trade still disagrees. Investigate the original-currency balance first.

## Worked example
Entity A reports 1,000 EUR receivable; entity B confirms 1,000 EUR payable. Confirm the original currency first, then compare translation assumptions. A reporting-currency difference may call for an FX entry rather than a change to the original trade balance.

## Do not clear by reporting balance alone
Agree the two entity IDs, the trade reference and the document currency before comparing signed amounts. Differences can come from timing, a missing counter-entry or a different exchange quotation. Classify them separately so the owner can correct the right ledger. A translation difference should not cause either entity to rewrite the underlying trade amount. Save both confirmations with the same cutoff and identify which entity owns an unresolved difference.

**Evidence retained:** counterparty confirmation and paired balances.

## Reviewer check
Ask the partner to show the same trade in its original currency and on the same cutoff date. A response containing only translated balances does not answer either question.
