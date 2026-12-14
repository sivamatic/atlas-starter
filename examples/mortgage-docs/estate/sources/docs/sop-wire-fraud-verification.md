---
id: sop-wire-fraud-verification
title: Wire Fraud Prevention and Closing Callback SOP
kind: sop
owner: closing-ops
version: "1.9"
effective: 2026-11-05
status: current
supersedes: ""
acl: loan-staff, closing
render: [md, pdf]
defects: []
---
## Mandatory Callback Rule
Before releasing any closing wire, the Closing Specialist (`tessa` or designated closer) must independently verify the title/escrow company's ABA routing number, escrow account number, and exact wire amount by placing an outbound voice call to a verified phone number from Harbor Lending's approved Title Registry — **never** a phone number copied from an emailed PDF wire instruction or a broker email signature.

## Dual-Control Release and Audit Logging
1. Record the callback date, UTC timestamp, title-company contact name, verified registry phone number, and confirmation code in the HarborLOS Funding Tab before queuing the Fedwire transfer.
2. All wires exceeding $50,000 require second-person dual-control release by a Closing Manager prior to the **2:00 PM Pacific Time** Fedwire cutoff.
3. Retain the signed Closing Protection Letter (CPL) and callback log in the immutable loan folder for post-closing QC audit (`qc-audit-manual-v2-0`).

## Business Email Compromise (BEC) Red Flags
Halt wire release immediately and escalate to Information Security and Compliance (`felix`) if any of the following occur:
- Last-minute emailed changes to wire instructions within 48 hours of closing.
- Sender domain differing by one character or look-alike glyph (e.g., `cascade-tit1e.example` vs. `cascade-title.example`).
- Urgent pressure from an external party to bypass the outbound callback or dual-control approval before the 2:00 PM PT Fedwire cutoff.
