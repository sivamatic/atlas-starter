---
id: cutoff-memo
title: Local cutoff wording - binder note
kind: sop
owner: accounts-payable
version: '1.0'
effective: '2024-06-01'
status: stale
supersedes: ''
acl: finance
render:
- md
- wiki-html
defects:
- D-014
---
## Decision at the desk
The binder says submit at six. It fails to name the plant time zone.

## When the usual answer is wrong
A line posted by another site can have a different business date at the same instant. Ask the controller to identify the plant calendar before using this note.

## Worked example
An email saying six may mean morning to the midnight shift and evening to the day shift. It also lacks an offset. Record the plant and a fully qualified timestamp before comparing event time with the ledger lock; do not invent a zone for the sender.

## Three clocks that can differ
The supplier can timestamp dispatch in its own zone; the gate records physical arrival in plant-local time; the ERP records the upload in server time. Retain all three when they differ. Compare the relevant operating event with the signed calendar, not the clock shown on a forwarded email. This binder note has no authority to alter a period boundary. Ask financial controlling for the explicit reporting date when a transfer straddles midnight.

**Evidence retained:** plant calendar and timestamp with offset.

## Reviewer check
If the server date and gate date disagree by one day, state which business event the policy measures before assigning a period.
