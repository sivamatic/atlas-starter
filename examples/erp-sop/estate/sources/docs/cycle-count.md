---
id: cycle-count
title: SOP - inventory cycle count
kind: sop
owner: logistics
version: '2.1'
effective: '2026-09-28'
status: current
supersedes: recount-old
acl: warehouse
render:
- md
- pdf
- wiki-html
defects: []
---
## Schedule
A-class items are counted every month, B-class items every quarter and C-class items once a year. Counts are entered in transaction INV-COUNT.

## Differences
A count difference above 5 percent of the item value needs a recount by a second person before the adjustment is posted.

## Worked example
A counter records 94 when the system has 100 equal-value pieces. The six-piece difference represents 6 percent of item value. It exceeds the 5 percent trigger. A supervisor must arrange an independent recount before any adjustment rather than writing 100 on the sheet.

## What a variance means in practice
Record the class used to schedule the count as of the count date. An item's annual class can change after a sustained change in usage, but that does not retrospectively change the sampling rule. For one SKU, compare the book value and physical value on the same unit basis. Investigate stock moved while the count was in progress. Distinguish an independent recount from a value adjustment: the former gathers evidence; the latter changes the ledger.

**Evidence retained:** signed ERP event, reviewer and original source key.

## Reviewer check
Which counted items were moved between observations, and did the supervisor independently confirm the basis for using their original unit value in the variance test?
