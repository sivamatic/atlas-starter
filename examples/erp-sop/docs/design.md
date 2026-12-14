# Design: ERP procedures assistant

All names, transactions, limits and companies here are fictional ("Northwind Manufacturing").

## Problem

Buyers, accounts payable clerks and warehouse staff follow standard operating procedures (SOPs) for the ERP system:
approval limits, goods receipts, the three-way match, the month-end close. People ask the same questions every
week. Some procedures are sensitive: changing a vendor's bank details is a common fraud path, so only finance
controls may read that SOP.

## Users

| user | role | groups |
|---|---|---|
| maya | Buyer | erp-users, procurement |
| raj | Accounts payable clerk | erp-users, finance |
| olga | Financial controller | erp-users, finance, finance-controls |
| tom | Warehouse supervisor | erp-users, warehouse |
| temp | Temporary worker | (none) |

| document | acl |
|---|---|
| purchase-order-approval | procurement, finance |
| goods-receipt | warehouse, procurement |
| three-way-match, month-end-close | finance |
| cycle-count | warehouse |
| vendor-master-change | finance-controls |

## Trade-offs

- Access follows the job, not seniority: the warehouse supervisor cannot read the close calendar.
- Transaction codes are quoted, not invented. The system prompt says so, and the golden set checks that `VM-BANK`
  never appears in an answer for someone outside finance controls.

## Eval results

`python tools/eval_gate.py --data-dir examples/erp-sop --compare`, solved build, offline stub model:
15 cases (10 answerable, 5 refusals), every metric 1.0, permission_leaks 0, with rerank off and on.

## Risks

- A wrong approval limit lets an order through without the right approver. Every limit has a golden case.
- SOPs change at year end. Link the eval gate to the SOP repository so a changed SOP runs the gate.
