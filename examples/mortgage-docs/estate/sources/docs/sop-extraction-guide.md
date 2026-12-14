---
id: sop-extraction-guide
title: Field Extraction Guide for Loan Documents
kind: form-guide
owner: loan-operations
version: "1.8"
effective: 2026-11-03
status: current
supersedes: ""
acl: loan-staff
render: [md, wiki-html, pdf]
defects: [D-010, D-012]
---
## Purpose
Harbor Lending uses automated OCR and structured extraction to pull key underwriting fields from borrower loan documents before processor review. Every extracted field must conform to the canonical JSON schema and pass confidence and cross-document checks.

## Required Fields per Document Type
- **Loan Estimate (LE):** borrower name, loan amount, interest rate, loan term, and property address (plus issue date and lock status).
- **Closing Disclosure (CD):** borrower name, loan amount, interest rate, loan term, property address, total closing costs, and cash to close.
- **Pay Stub:** employer name, pay period (start and end dates), gross pay, net pay, YTD gross pay, and pay date.
- **W-2 Wage Statement:** employee name, employer name, employer EIN, tax year, Box 1 wages, and federal tax withheld.
- **Bank Statement:** institution name, account holder name, last 4 digits of account number, statement period, opening balance, total deposits, total withdrawals, closing balance, and any single deposit exceeding 50 percent of gross monthly qualifying income.
- **Appraisal Summary:** property address, purchase price, appraised value, effective date, comparable sales count, and AMC name.
- **Purchase Agreement:** buyer name(s), seller name(s), property address, purchase price, earnest money deposit, seller concessions, and target closing date.
- **Letter of Explanation (LOX):** borrower name, loan ID, topic (employment gap, large deposit, credit inquiry, occupancy), and explanation summary.

## Low Confidence and Cross-Document Disagreement Rule
If the extraction confidence for any field is below **0.85**, OR if two documents in the same loan file disagree on the same field (for example, pay stub annualized gross pay disagrees with VOE base salary, or LE interest rate disagrees with the rate lock sheet):
1. Mark the field `needs-review` immediately.
2. Do NOT send the file to underwriting.
3. A loan processor must manually confirm the value against the original source document image and record their user ID, source document ID, and page number in the audit trail.

Atlas must never guess, interpolate, or silently overwrite a `needs-review` field.

## OCR Error Patterns to Watch
Low-contrast and skewed scans frequently substitute digits with visually similar characters: `0` -> `O`, `1` -> `l` or `I`, `5` -> `S`, `8` -> `B`. Processors must inspect all currency amounts and account/SSN fields whenever OCR confidence falls below 0.90.
