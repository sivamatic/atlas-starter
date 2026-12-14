---
id: receipt-next-day
title: Old receiving night-shift notice
kind: sop
owner: logistics
version: '1.0'
effective: '2024-06-01'
status: superseded
supersedes: ''
acl: warehouse, procurement
render:
- md
- docx
defects:
- D-004
---
## Decision at the desk
Night staff formerly posted the next day after the scanner was collected.

## When the usual answer is wrong
A driver signature confirms a vehicle arrived; it does not move the material into an available bin. Use the current receipt SOP instead.

## Worked example
A carrier signs at 23:40 and the office opens at 07:00. The operating date on the gate slip is the arrival date. Preserve the later scanner timestamp as a second field rather than replacing the original event time with the time of data entry.

## Archived shift rule during scanner collection
The old upload process created a delay between physical arrival and ERP entry. It did not change the day material crossed the gate. Retain both timestamps if a prior-period question requires the old workflow to be explained. Current receiving questions must use the active goods-receipt SOP. A night-shift lead cannot grant a new cutoff exception merely by forwarding this archived notice to the next rotation.

**Evidence retained:** actual arrival and scanner upload times.

## Reviewer check
Can the historical entry still be tied to the gate slip for the prior shift, and has anyone mistaken its delayed upload date for the approved date of physical arrival?
