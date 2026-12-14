---
id: month-end-close
title: SOP - month-end close calendar
kind: sop
owner: financial-controlling
version: '2.1'
effective: '2026-11-01'
status: current
supersedes: ''
acl: finance
render:
- md
- pdf
- wiki-html
defects: []
---
## Close calendar
Accruals are posted by working day 2. Intercompany balances are agreed by working day 3. The ledger is locked at 18:00 on working day 4.

## Late postings
After the ledger is locked, a late posting needs a reopen request in transaction FI-REOPEN, approved by the financial controller.

## Worked example
A freight charge belongs to November but its signed evidence arrives after the period is locked. The preparer can calculate the amount and request a reopen. Do not assign a false earlier posting time simply because the supplier invoice carries a November date.

## Maintaining the controller's signoff record
Use the plant working-day calendar, not a fixed number of calendar days after month end. Show journal preparation, posting and lock as separate events. For intercompany agreement retain both entities' references and the agreed currency. When a deadline is missed, record the owner and unresolved amount instead of dating the evidence earlier. A correction after lock needs its own approved reopen request; an updated checklist cell cannot change the ledger.

**Evidence retained:** signed ERP event, reviewer and original source key.

## Reviewer check
Ask the close owner to identify the last completed gate and its evidence. A column labelled complete is not a substitute for the lock event.
