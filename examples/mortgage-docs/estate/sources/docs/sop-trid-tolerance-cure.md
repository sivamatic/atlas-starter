---
id: sop-trid-tolerance-cure
title: TRID Timing and Fee Tolerance Cure Procedure
kind: sop
owner: closing-ops
version: "2.1"
effective: 2026-10-18
status: current
supersedes: ""
acl: loan-staff, closing, compliance
render: [md, pdf]
defects: []
---
## Mandatory Disclosure Timelines
- **Loan Estimate (LE):** Deliver within 3 business days of receiving a 6-piece application (name, income, SSN, property address, estimated value, loan amount).
- **Closing Disclosure (CD):** Borrower must receive the CD at least **3 business days** prior to consummation.
- **Re-disclosure Reset:** An APR increase > 0.125% (fixed), a loan product change, or adding a prepayment penalty triggers a new 3-business-day waiting period.

## Fee Tolerance Buckets
1. **Zero Tolerance (0%):** Lender origination charges, points, transfer taxes, and fees for required services where borrower could not shop.
2. **10% Cumulative Tolerance:** Recording fees and required third-party services where borrower shopped from Harbor Lending's written provider list.
3. **Unlimited Tolerance:** Prepaid interest, property insurance, escrow impounds, and services where borrower chose an unlisted provider.

## Valid Changed Circumstances (COC)
A revised Loan Estimate may reset fee tolerances ONLY when delivered within **3 business days** of receiving information establishing a valid Changed Circumstance under 12 CFR 1026.19(e)(3)(iv):
- Borrower-requested change to loan amount, program, or rate lock (such as locking a previously floating rate).
- Extraordinary event or newly discovered property fact (e.g., appraisal reveals mandatory second appraisal or flood zone requirement).
- Borrower credit/income change affecting eligibility or pricing adjustments.

## Tolerance Cure Process
If final CD fees exceed LE tolerances without a valid documented Changed Circumstance (for example, an underwriting fee increasing by $150 in the Zero Tolerance bucket), Closing Ops must:
1. Apply a **lender credit cure** on Page 2 (Section J) of the Closing Disclosure before consummation and note `"Tolerance Cure — Zero Tolerance"` on the CD disclosure sheet.
2. If an overage is discovered post-closing during QC audit, mail a refund check and corrected Closing Disclosure to the borrower within **60 calendar days** of consummation and log the cure in `fee-tolerance-audit.csv` for Compliance (`felix`) review.
