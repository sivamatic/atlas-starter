---
id: fx-translation
title: Month-end FX source hierarchy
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
Use the controller-approved rate sheet for reporting translation. Each rate means USD per one unit of document currency.

## When the usual answer is wrong
Multiply EUR by USD per EUR; dividing by the rate reverses the quotation. Keep the date, currency pair and quote direction in the workpaper.

## Worked example
A EUR 1,500 balance at 1.08 USD per EUR is USD 1,620. The rate is a quotation, not an amount due to the supplier. Keep the EUR liability alongside its reporting equivalent so AP never pays the translated number as if it were euros.

## Review quote direction and timing separately
Write the translation as a calculation with named units. The document-currency unit should cancel and the result should carry the reporting currency. Check whether the quoted day is the order date, invoice date or reporting cutoff; a valid rate for one purpose may be wrong for another. Keep the incoming source string if its date is ambiguous. A signed replacement quote supersedes the old quote rather than changing the currency of the underlying payable.

**Evidence retained:** dated quote and translation calculation.

## Reviewer check
If the translation is reversed using the same approved rate and allowed rounding, does the result return to the original document-currency balance?
