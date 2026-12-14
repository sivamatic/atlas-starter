---
id: bank-callback-log
title: Restricted supplier callback register
kind: sop
owner: finance-controls
version: '2.1'
effective: '2026-11-01'
status: current
supersedes: ''
acl: finance-controls
render:
- md
- docx
defects: []
---
## Decision at the desk
Record the vendor master phone reference, call time, verifier and result. Keep bank evidence outside shared AP email.

## When the usual answer is wrong
Illustrative destination XX00 TEST 0000 VOID is not routable. A matching display name on an incoming message is not a completed callback.

## Worked example
One reviewer performs the callback and another reviews the verification record. Use a case reference in the AP queue, not the number called. If the callback is unsuccessful, write that outcome; a voicemail response is not a successful independent verification.

## Record the outcome without reproducing the destination
A reviewer should be able to establish which verified contact record was used, which staff member initiated the check and whether the callback succeeded. They do not need a recording or a copied account string in the ordinary AP case. Store verification evidence behind the controls permission and give AP only the case reference. If the stored contact itself is disputed, stop the change and escalate through independent supplier onboarding rather than accepting a replacement phone number in the same request.

**Evidence retained:** restricted callback reference and reviewer identity.

## Reviewer check
If the reviewer sees only a returned voicemail, what independent evidence supports closing the verification case rather than leaving the existing master unchanged?
