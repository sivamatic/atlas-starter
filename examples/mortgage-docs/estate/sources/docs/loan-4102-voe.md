---
id: loan-4102-voe
title: Written Verification of Employment - HL-26-4102 (Elena Morales)
kind: contract
owner: loan-operations
version: "1.0"
effective: 2026-11-18
status: current
supersedes: ""
acl: loan-staff, underwriting
render: [pdf]
defects: [D-042]
extract: true
---
## Verification of Employment (VOE)
- **Loan ID:** HL-26-4102
- **Employee:** Elena Morales
- **Employer:** Willamette Robotics Inc. (example)
- **Job Title:** Senior Controls Engineer
- **Hire Date:** 2021-04-12
- **Employment Status:** Full-time active, probability of continued employment: High
- **Current Base Annual Salary:** $118,400.00 ($9,866.67 / month)
- **2025 Bonus Paid:** $4,200.00 (discretionary; 2-year history required to include in qualifying income)
- **2024 Base Annual Salary:** $112,800.00
- **HR Contact:** payroll@willamette-robotics.example, (503) 555-0142
- **Authorized HR Signature:** Jordan Patel, Payroll Manager (Signed 2026-11-18)

## Processor Income Reconciliation Note (HarborLOS)
- **Annualized Biweekly Pay Stub (`loan-4102-paystub-nov`):** $4,820.00 x 26 = **$125,320.00**
- **VOE Base Annual Salary (`loan-4102-voe`):** **$118,400.00**
- **Variance:** Pay stub exceeds VOE base salary by **$6,920** (**5.8%**), likely reflecting unverified overtime or on-call shift differentials.
- **Routing Decision:** Per `sop-extraction-guide` and `sop-income-verification`, cross-document income disagreement routes `HL-26-4102` to `needs-review` (Condition `COND-4102-01`) until HR confirms whether the extra $6,920 is recurring guaranteed pay.
