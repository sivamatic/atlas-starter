---
id: sop-early-closure-fixed-saver
title: "SOP: Processing Early Closure of a Fixed Saver"
kind: sop
owner: retail-ops
version: "2.1"
effective: "2026-09-05"
status: current
supersedes: ""
acl: advisors-all
render: [md, pdf]
defects: []
---

## Eligibility check
Confirm the account is an active `FIX-12M` Fixed Saver. Partial early withdrawals are strictly prohibited; the client must close the full balance.

## Penalty calculation
Calculate the 90-day interest penalty as:
`Penalty = Principal * (Contracted_Rate / 100) * (90 / 365)`
For example, on a 50,000 EUR deposit at 3.65% AER, the 90-day interest penalty is `50,000 * 0.0365 * (90 / 365) = 450.00 EUR`.

## Execution and approval
1. Read the exact euro penalty and net payout amount to the client and confirm whether principal will be reduced if fewer than 90 days of interest have accrued.
2. If the client requests a hardship or bereavement waiver, submit a `fee_waivers` request (T3 approval required by desk head up to 2,500 EUR).
3. Otherwise obtain signed or recorded-call confirmation, close the Fixed Saver and sweep net proceeds to the client's Corvane current account within 1 business day.

## Worked Client Example (Early Closure Calculation)

Suppose an EU retail client (such as Martin Keller, `CUST-00104`) holds a 40,000 EUR Fixed Saver opened at 3.40% AER and requests full early closure after 60 days. Under the 90-day interest penalty rule (`principal * AER * 90 / 365`), the penalty equals `40,000 * 0.0340 * 90 / 365 = 335.34 EUR`. Because accrued interest after 60 days is 223.56 EUR, the remaining 111.78 EUR is deducted from principal unless a Desk Head medical-hardship waiver is approved. Advisors must read the exact 335.34 EUR figure to the client on a recorded line before submitting the closure request.
