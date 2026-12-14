---
id: supplier-alias
title: Repair supplier statement aliases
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
- D-016
---
## Decision at the desk
Preserve the raw supplier string; the old shop used â‚¬ for the euro symbol. Map aliases only after a vendor ID and currency agree.

## When the usual answer is wrong
Two branches may share a trading name but remit in different currencies. Do not merge their statements just because the first word agrees.

## Worked example
For example, retain the supplier's incoming display label, the normalized legal name and the mapping authority as three fields. Never treat a successful character repair as proof of identity. An alias still requires a verified link to the vendor master key.

## Testing a proposed alias mapping
Check the legal registration, the currency of trade and the historical order references, not just similarity of spelling. Keep the original label on the statement even if the display version repairs damaged characters. A newly approved alias may improve search without merging two vendor accounts. Ask a second reviewer to test a known nonmatch, such as a different branch with a similar name, before applying the mapping to historical balances.

**Evidence retained:** approved alias and raw statement key.

## Reviewer check
Would a different branch trading under a similar label be incorrectly combined under the proposed repair? Keep that failed candidate for later review.
