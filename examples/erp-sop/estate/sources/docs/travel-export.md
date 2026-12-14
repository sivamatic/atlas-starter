---
id: travel-export
title: Expense card statement import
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
- D-046
---
## Decision at the desk
One statement prints 03/04 without a locale label. Obtain the issuer locale before assigning a posting day.

## When the usual answer is wrong
Do not sort raw date strings to decide whether a claim missed month end. Keep the raw value and normalize only after confirming the declaration.

## Worked example
A foreign statement labels a transaction 04/05, while the trip itinerary crosses April and May. Both interpretations could be plausible. Obtain the issuer locale and then preserve the original string next to the normalized date in the evidence workbook.

## Transaction date versus posting date
The issuer may report both the merchant transaction date and the later posting date. Do not silently use one for the other when calculating a submission deadline. Identify the field named on the claim and retain the raw statement alongside the normalized value. If an issuer cannot confirm an ambiguous date, flag the row for the expense reviewer. Guessing from a spreadsheet's sort order can move the claim into the wrong reporting period.

**Evidence retained:** issuer locale, raw string and ISO date.

## Reviewer check
Can the normalized expense date be traced to the issuer's declared locale and the intended transaction field rather than a guessed statement convention?
