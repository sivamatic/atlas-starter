---
id: settlement-currency
title: Foreign currency settlement control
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
Keep document currency separate from reporting currency. Compare the payment amount with invoice gross in the same currency.

## When the usual answer is wrong
A GBP invoice and a USD general ledger entry can have similar numeric values. Never compare the bare amounts without a currency and rate direction.

## Worked example
A GBP 100 liability translated at 1.29 is USD 129 in reporting currency. An outgoing payment of GBP 100 settles it. Comparing 129 to 100 without the units would create a false shortage of 29 and could trigger a duplicate payment.

## Reconcile document and reporting views
Start from the amount the supplier was owed in its own currency. Compare it with the payment record in that currency. Translation into the reporting currency is a separate ledger calculation with a dated quote. If two trades settle in one transfer, identify their allocations before comparing totals. An FX movement between invoice and settlement dates can produce a reporting difference without creating a residual amount due to the supplier.

**Evidence retained:** source currency, settlement currency and translation reference.

## Reviewer check
Does the observed difference represent an actual open supplier amount or the reporting-currency effect of using two different dated exchange rates?
