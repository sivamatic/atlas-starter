---
id: duplicate-check
title: Duplicate invoice decision tree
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
Search by vendor ID, normalized invoice number, currency and gross amount before posting. Keep the original value alongside the search key.

## When the usual answer is wrong
A suffix can mean a revised copy, not a second liability. Compare the line detail and cancellation reference before clearing a possible duplicate.

## Worked example
A document marked REPRINT carries the original vendor number and gross but a different scan time. The scan time is useful lineage, not part of the commercial key. A second received file does not create another delivery, liability or payment.

## False positives deserve review as well
A supplier may issue two different invoices for the same amount on successive shipments. Do not collapse them solely because the vendor, currency and gross agree. Check the original invoice number, the PO line and the delivery evidence for each. Conversely a filename or a different PDF creation date is weak evidence of a separate obligation. Keep the candidate pair and the reason for retaining or suppressing the second posting.

**Evidence retained:** side-by-side candidate evidence.

## Reviewer check
Would the candidate still appear to be a duplicate if the reviewer compared the delivery evidence and discarded the filenames, upload timestamps and order of attachments?
