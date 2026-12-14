---
id: late-journal
title: After-lock correction request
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
Use FI-REOPEN after the ledger lock. A financial controller must approve the reopen request before a late posting.

## When the usual answer is wrong
The journal preparer may calculate the adjustment while waiting, but an email titled approved is not a period unlock event.

## Worked example
A freight charge belongs to November but its signed evidence arrives after the period is locked. The preparer can calculate the amount and request a reopen. Do not assign a false earlier posting time simply because the supplier invoice carries a November date.

## Evidence needed for a reopen decision
Explain why the item belongs in the locked period and what would be misstated if it moved forward. Attach the proposed balanced lines, affected entity and original source evidence. Ask the controller to authorize that particular correction, not a blanket reopen for the whole team. Once the correction is posted, retain the journal reference and the subsequent lock event. The request, the approval and the actual posting are distinct events.

**Evidence retained:** reopen event and controller approval.

## Reviewer check
If the gate is reopened for a specific correction, which retained lock events demonstrate when that exception began, what was posted and when normal protection resumed?
