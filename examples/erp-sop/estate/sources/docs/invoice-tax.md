---
id: invoice-tax
title: Tax line verification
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
Calculate tax from the net invoice amount and the stated rate. Round once to the nearest minor unit, half up. An invoice currency is never inferred from the address.

## When the usual answer is wrong
The supplier may trade in GBP from a EUR billing office. Gross equals net plus tax in the document currency; reject cross-currency addition.

## Worked example
Two lines net to 103.00 GBP. At a stated rate of 20 percent the tax is 20.60 GBP and the gross is 123.60 GBP. Store 10,300, 2,060 and 12,360 minor units; do not strip the decimal point and then round a second time.

## What to do with a one-cent difference
Recompute the line extensions before checking tax. A discrepancy on net can make an otherwise valid rate look wrong. Confirm the document-level rounding convention, then compare the calculated tax and gross with the printed amounts. Do not change the currency or shift a stray cent into quantity to force agreement. AP keeps the original printed figures and its independent calculation together while the supplier clarifies any unresolved difference.

**Evidence retained:** currency, taxable basis and recomputed tax.

## Reviewer check
Does the independent recomputation begin with printed line extensions rather than the tax amount the reviewer is trying to validate?
