---
title: Field extraction guide for loan documents
acl: loan-staff
owner: loan-operations
updated: 2026-11-03
---
## Fields per document
From the loan estimate, extract borrower name, loan amount, interest rate, loan term and property address. From a pay stub, extract employer, pay period and gross pay.

## Low confidence fields
If the extraction confidence for a field is below 0.85, or two documents disagree on the same field, mark the field needs-review and do not send it to underwriting. A person must confirm it against the source document.
