---
id: match-2024
title: Invoice tolerance - retired release
kind: sop
owner: accounts-payable
version: '1.0'
effective: '2024-06-01'
status: superseded
supersedes: ''
acl: finance
render:
- md
- wiki-html
defects:
- D-003
---
## Decision at the desk
The archived tolerance for unit price was 3 percent.

## When the usual answer is wrong
This was never a quantity tolerance. A short receipt could not be cleared by adding the missing pieces to a later invoice.

## Worked example
An archived invoice at 102.50 per unit matched a PO at 100 under the old profile because the difference was 2.5 percent. Under the signed current rule it would be parked. Historical acceptance is evidence of the old configuration, not a precedent for the new run.

## Interpreting historic match outcomes
A posted invoice from the previous profile can be valid on its own posting date even if today's screen would reject it. Record the applied profile and the effective date when reconstructing an old exception. Compare price using the PO line unit, not the order gross. If the invoice also has a quantity difference, analyze that separately. The retired price allowance never authorized receipt of goods that were not physically delivered.

**Evidence retained:** retired match profile and cutover date.

## Reviewer check
Which posting-date configuration actually evaluated the old invoice, and does the historical register distinguish a permitted price difference from a separately parked receipt or quantity exception?
