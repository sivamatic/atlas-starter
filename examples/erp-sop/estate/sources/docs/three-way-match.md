---
id: three-way-match
title: SOP - three-way match for vendor invoices
kind: sop
owner: accounts-payable
version: '2.1'
effective: '2026-10-10'
status: current
supersedes: match-2024
acl: finance
render:
- md
- pdf
- wiki-html
defects: []
---
## Matching rule
Accounts payable pays a vendor invoice only when the invoice, the purchase order and the goods receipt match. Price differences up to 2 percent are accepted automatically.

## Invoice on hold
If the match fails, the invoice goes on payment hold with reason code MATCH-FAIL. The buyer has 5 working days to correct the purchase order or ask the vendor for a credit note.

## Worked example
An invoice for 80 units at 12.12 per unit differs by one percent from a PO at 12.00. When all 80 units are received and the other fields agree, that unit price is within tolerance. If only 79 arrived, the quantity remains short even though the same price test passed.

## Price check versus physical count
First make sure the invoice line, order line and receipt refer to the same material, unit and delivery. A price percentage is not a quantity tolerance. If the supplier billed nineteen pieces and the dock counted eighteen, matching the unit price does not resolve the missing piece. Keep the original invoice values visible. The buyer may obtain a supported PO correction or ask for a supplier credit; AP must not invent a receipt to force agreement.

**Evidence retained:** signed ERP event, reviewer and original source key.
