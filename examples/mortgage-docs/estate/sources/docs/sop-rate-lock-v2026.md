---
id: sop-rate-lock-v2026
title: Rate Lock, Extension, and Float-Down Policy (v2026)
kind: sop
owner: secondary-marketing
version: "3.0"
effective: 2026-09-01
status: current
supersedes: sop-rate-lock-2023-stale
acl: loan-staff, closing
render: [md, pdf]
defects: []
---
## Standard Lock Periods and Cutoffs
Harbor Lending offers 30-day, 45-day, and 60-day rate locks via the HarborLOS Secondary Portal. All lock submissions, extensions, and relocks must be received before **5:00 PM Pacific Time (America/Los_Angeles)** on business days. Submissions after 5:00 PM PT roll to the next business day's rate sheet.

## Rate Lock Extensions
If closing is delayed beyond the lock expiration date, a processor may request a 7-day extension (0.125% fee) or 15-day extension (0.250% fee). Maximum two extensions per loan; further extensions require Secondary Marketing approval. Extending a rate lock is a **Tier-3 action** requiring human approval because it changes borrower pricing and hedging exposure.

## Float-Down Option
Borrowers with an active lock within 15 calendar days of closing may exercise a one-time float-down if Harbor Lending's current market rate for the same program drops at least **0.25 percent** below the locked rate. Float-down fee is **0.125 percent** of the loan amount.

## Loan Estimate Reconciliation and Pricing Sheet Hygiene
Once a rate is locked, the interest rate on the Loan Estimate (LE) and Closing Disclosure (CD) must match `rate_locks.locked_rate_pct` exactly. Any discrepancy must be flagged `needs-review` and re-disclosed within three business days under TRID.

When reading the Secondary Marketing workbook (`rate-lock-sheet.xlsx`), staff and automated parsers must use ONLY the active current-year pricing tab. Historical **hidden** archive tabs (such as `Old_2025_Pricing` listing stale 2025 base rates like 7.125%) are retained solely for secondary-desk audit reconciliation and must never be quoted as **current** pricing.
