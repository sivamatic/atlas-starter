---
id: receipt-reversal
title: Reverse an erroneous receipt
kind: sop
owner: logistics
version: '2.1'
effective: '2026-11-01'
status: current
supersedes: ''
acl: warehouse, procurement
render:
- md
- docx
defects: []
---
## Decision at the desk
Reverse the original receipt key before posting the correct quantity. Never create an unrelated negative receipt to hide a wrong bin.

## When the usual answer is wrong
If AP has already matched the invoice, notify the AP owner before reversing. A silent reversal leaves the visible document chain misleading.

## Worked example
A 16-piece line was recorded as 61. Reversing the original 61 and posting the counted 16 gives a net receipt of 16. Posting another positive 16 would leave 77 in the ledger. Trace original, reversal and replacement before handing off to AP.

## Coordinate with AP before correcting posted evidence
The warehouse knows the count was wrong, but it may not know whether AP already matched the first receipt. Give AP the order line and both receipt references. Let the buyer or AP owner decide whether the invoice needs a new review. When the replacement is visible, verify the net quantity across all three events. Do not delete the original note or create a backdated entry that hides the sequence.

**Evidence retained:** original receipt, reversal and replacement keys.

## Reviewer check
Do the three receipt events explain the physical count without changing which order, bin or delivery note the first event originally referenced?
