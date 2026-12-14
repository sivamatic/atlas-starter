---
id: close-evidence
title: Evidence naming for close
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
Name the evidence with period, cost center and control reference. Store a read-only copy after controller signoff.

## When the usual answer is wrong
A link to a live query can change when someone posts a late receipt. Record the extraction timestamp and the exact period filter beside the export.

## Worked example
A saved query returns 18 items at review time and 19 after a newly entered receipt. A link alone does not establish which result the controller signed. Keep the frozen extract and its period, parameters and capture time beside the approval.

## Keep the signoff reproducible
Include the source environment and extraction clock in the evidence record. Two files can share a filename and different results if one came from a reporting replica after refresh. Save the workbook or result as reviewed rather than relying on a link to the latest report. If a correction is required after signoff, issue a new version referencing the original signoff. Do not overwrite the old evidence and leave the first reviewer's signature attached to different figures.

**Evidence retained:** signed snapshot and extraction parameters.

## Reviewer check
Open the retained snapshot, not the current query, and confirm the period, row count and control total the named reviewer actually approved.
