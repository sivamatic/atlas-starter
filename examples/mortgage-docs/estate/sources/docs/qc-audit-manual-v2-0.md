---
id: qc-audit-manual-v2-0
title: Post-Closing Quality Control Audit Manual (v2.0)
kind: policy
owner: quality-control
version: "2.0"
effective: 2026-11-06
status: current
supersedes: ""
acl: qc-audit
render: [md, wiki-html, pdf]
defects: [D-020]
---
## Monthly Audit Sample Selection
Quality Control audits a **random 10 percent** of all closed loans every calendar month, PLUS **100 percent of every closed loan that contains a manual override** of an extracted document field. Additional targeted samples (minimum 5 percent) are pulled for loans with DTI between 43 and 45 percent, self-employed borrowers, and loans with appraisal variances above 8 percent.

## Mandatory Audit Trail for Extracted Fields
For every extracted field on every loan document, the HarborLOS + Atlas audit trail must record five mandatory attributes:
1. **Source document ID** (e.g., `DOC-4102-01` or filename).
2. **Page number** within the source document where the value appears.
3. **Extracted value** (raw OCR/model value and normalized value).
4. **Confidence score** (0.00 to 1.00).
5. **Confirming person** (user ID of the human processor or underwriter who confirmed any `needs-review` field or entered a manual override).

Any manual override lacking a recorded confirming person or source page number is graded as a **Critical** QC finding and must be remediated before investor delivery.

## Finding Severity Classification
- **Critical:** Regulatory breach (TRID, ECOA, AIR), unverified income/assets affecting qualification, missing senior underwriter sign-off on DTI > 43%, missing second appraisal when triggered, or incomplete manual-override audit trail.
- **Major:** Document age > 60 days at closing without refresh, unsourced large deposit (>50% of monthly income) lacking LOX and paper trail, or LE-vs-CD tolerance cure missed.
- **Minor:** Typographical mismatch in employer address, missing blank page on a non-qualifying account statement, or duplicate file left in document tree.
- **Observation:** Process improvement note not affecting loan salability.

## Reporting and Remediation SLA
Every QC finding must be formally reported to the Loan Operations Lead within **30 calendar days** of the audit month close. Critical findings require a written root-cause corrective action plan within 5 business days and re-verification by QC before the finding can be closed.

## Re-Verification Procedures
During post-closing audit, QC independently orders:
- Re-verification of employment (VOE) directly with the employer's HR department (and independent business-existence check for self-employed borrowers).
- Tax transcript comparison via IRS Form 4506-C against the 1040/W-2 files in the loan folder.
- Desk review of appraisals with UCDP SSR scores > 2.5 or variance > 8 percent (and verification that a second appraisal was ordered whenever variance > 10% or comps < 3).
- Bank statement arithmetic audit (opening balance + deposits - withdrawals == closing balance) and `Page X of Y` completeness check on every page.
- Tri-merge credit report refresh comparison to verify no undisclosed debt was opened between application and funding.

## Pre-Funding Quality Control (PFQC) Scope
In addition to post-closing audits, Harbor Lending conducts Pre-Funding QC on **10 percent of active loans prior to Clear to Close**, prioritizing:
- First-time processors or underwriters in their initial 90 days.
- Non-conforming Jumbo loans and loans with DTI in the 43.01%–45.00% senior exception band.
- Self-employed borrowers with year-over-year revenue shifts exceeding 15 percent.
- Loans flagged by Atlas with two or more low-confidence (`< 0.85`) scanned documents or any suspected prompt-injection attempt in borrower/broker text.

Pre-Funding QC findings must be resolved before the Closing Disclosure is issued; unresolved Critical PFQC findings place an automated funding hold in HarborLOS.

## Defect Rate Calculation and Executive Escalation Thresholds
| Severity | Target Monthly Defect Rate | Escalation Trigger | Mandatory Action |
|---|---:|---:|---|
| Critical (Gross) | <= 1.00% | > 1.50% in any month | Root-cause review with VP Underwriting & Compliance within 5 business days |
| Critical (Net after cure) | <= 0.50% | > 0.75% in any month | Investor repurchase-reserve review + mandatory staff retraining |
| Major | <= 3.00% | > 5.00% in any month | SOP update + targeted 25% PFQC sampling on affected branch/processor |
| Minor | <= 8.00% | > 12.00% for 2 consecutive months | Document-intake checklist refresh |

## Worked Post-Closing Audit Calibration Cases
### Case 1 — Unlogged Manual OCR Override (`HL-26-4223`, Samantha Cho, Finding `QC-2026-118`)
- **Context:** Closed cash-out refinance ($380,000, 6.50%). October pay stub (`loan-4223-paystub-oct`) had 0.79 OCR confidence on gross pay ($4,615.38).
- **Finding:** Processor and underwriter confirmed the value via email (`email-4223-override-chat`) without logging `confirmed_by` or `source_page` in HarborLOS.
- **Grade:** **Critical** (`D-048` — missing mandatory 5-attribute audit trail).
- **Remediation:** Obtain signed post-closing attestation, backfill HarborLOS audit record, and enforce UI hard-block preventing `needs-review` clearance when any of the 5 attributes is NULL.

### Case 2 — Missed Second Appraisal Trigger (`HL-26-4159`, David & Hannah Okafor)
- **Context:** Purchase price $615,000; appraised value $695,000 (+13.01%, +$80,000) with only 2 comparable sales.
- **Finding:** Both mandatory second-appraisal triggers (> 10% variance AND < 3 comps) fired, yet no second appraisal order existed in `db.appraisals`.
- **Grade:** **Critical** (`D-046`). File held in PFQC until a second independent appraisal is completed through a different approved AMC.

### Case 3 — Declined Loan Fair Lending Escalation (`HL-26-4231`, Jordan Alvarez)
- **Context:** Application declined with verified DTI of **36.2%** (< 40.0% threshold).
- **QC Check:** Confirm Compliance (`felix`) logged second-level Fair Lending review in `v_fair_lending_declines` prior to releasing the 30-day ECOA Adverse Action Notice.

## Record Retention and Regulator Readiness
All QC audit workpapers, re-verification letters, 4506-C transcripts, override audit logs, and management corrective action plans are retained in immutable storage for a minimum of **5 years** (or longer where state law or GSE seller/servicer guides require) and must be producible within 48 hours of an audit request from Fannie Mae, Freddie Mac, HUD, CFPB, or state banking examiners.
