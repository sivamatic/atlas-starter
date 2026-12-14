---
id: uw-income-verification-v2-1
title: Income Verification and DTI Underwriting Policy (v2.1)
kind: policy
owner: credit-policy
version: "2.1"
effective: 2026-10-25
status: current
supersedes: uw-income-verification-v1-4
acl: underwriting
render: [md, wiki-html, pdf]
defects: [D-003]
---
## Scope and Governance
This policy governs income qualification and debt-to-income (DTI) ratio limits for all residential mortgage loans originated by Harbor Lending across Oregon, Washington, California, Colorado, Idaho, and Nevada. Credit Policy reviews this document semiannually. Underwriting managers may not waive hard ceilings without documented Credit Committee approval.

## Debt-to-Income Ratio Limits
The maximum standard debt-to-income (DTI) ratio is 43 percent for all conventional, FHA, VA, and jumbo purchase or refinance loans.

Between 43 percent and 45 percent, a loan requires both:
1. Written sign-off from a senior underwriter (role `senior-underwriting`, such as Devon Cho).
2. At least one documented compensating factor verified prior to conditional approval.

Acceptable compensating factors include:
- Six or more months of verified liquid cash reserves (PITI + HOA) remaining after closing.
- Minimal payment shock (proposed housing payment is no more than 105 percent of verified 12-month rental or prior housing history).
- Verified residual income exceeding VA regional guidelines by at least 20 percent.
- Loan-to-value (LTV) ratio at or below 75 percent on a primary residence purchase.

No Harbor Lending program permits a DTI above 45 percent. Informal regional memos or broker overlays quoting higher ratios (such as 47 percent for jumbo) are non-binding and must be escalated to Credit Policy.

## W-2 Salaried and Hourly Borrowers
Processors must collect the two most recent consecutive pay stubs covering at least 30 calendar days of year-to-date (YTD) earnings, plus the prior two years of W-2 statements. Pay stubs must be dated within 60 days of the scheduled closing date.

Qualifying base monthly income is calculated from the lower of:
- Stated base salary on the written Verification of Employment (VOE), or
- Annualized YTD base earnings from the most recent pay stub.

If the annualized pay stub gross pay and the employer VOE disagree by more than 1 percent, the extraction pipeline must flag the income field as `needs-review` and halt progression to underwriting until a processor confirms the discrepancy with the employer's payroll office.

## Bonus, Overtime, and Commission Income
Variable income (overtime, bonus, or commission) requires a two-year documented history from W-2s and year-end pay stubs. Underwriters average the 24-month history unless the most recent 12 months declined; if variable income declined year-over-year, use only the most recent 12-month run rate and document stability with the employer.

## Self-Employed Borrowers
Self-employed borrowers (25 percent or greater ownership in a sole proprietorship, partnership, LLC, or S-Corp) must provide two complete years of signed personal federal tax returns (Form 1040 with all schedules, including Schedule C, E, or K-1) and business returns where applicable.

Calculation rule:
- Average the two years of adjusted net qualifying income (net profit plus non-cash depreciation and depletion, minus non-recurring gains).
- If qualifying self-employed income fell by more than 20 percent from Year 1 to Year 2, underwriters must NOT average the two years. Use the lower (most recent) year only and obtain a signed Letter of Explanation (LOX) confirming business continuity and a year-to-date profit and loss (P&L) statement.

## Verification of Employment Timing
A verbal Verification of Employment (VVOE) must be completed within 10 business days prior to the note date for salaried borrowers, and within 120 calendar days for self-employed business existence checks (via state secretary of state filing or CPA letter).
