---
id: sop-kyc-refresh
title: "SOP: Periodic KYC Refresh and Payment Blocks"
kind: sop
owner: kyc-ops
version: "2.6"
effective: "2026-08-20"
status: current
supersedes: ""
acl: advisors-all
render: [md, pdf]
defects: []
---

## Refresh cadence
KYC files are reviewed every 12 months (High risk), 36 months (Medium risk) and 60 months (Low risk). Advisors receive a CRM task 60 days before `due_date`.

## Chasing missing documents
1. Send the encrypted portal upload link to the client (never ask clients to email unredacted passports or IBANs).
2. Log each outreach attempt in `kyc_reviews.notes`.
3. If High-risk reviews remain incomplete 30 days past `due_date` (or 60 days for Medium/Low), KYC Operations applies an outbound payment block (`kyc_status = blocked`). Advisors cannot override a KYC block; only Compliance / KYC Operations can lift it after documents are verified.
## Risk-Based Review Cycles

Periodic KYC refreshes run every 12 months for High-Risk and Private Banking clients, every 24 months for Medium-Risk clients, and every 36 months for Standard-Risk retail clients. CRM generates automated advisor tasks 60 days prior to the review due date.

## Restriction & Exit Escalation

If a client fails to supply updated identity, tax-residency, or source-of-funds documents after two written reminders and a recorded telephone follow-up, Operations places an outbound payment restriction at day +30 overdue and escalates to the AML Committee at day +60 for potential relationship exit.

## Worked Periodic Refresh Escalation Example

For a Medium-Risk retail client whose 24-month KYC refresh falls due on 15 November 2026, CRM opens an advisor task on 16 September 2026 (day −60). If the client has not uploaded a current proof of address and CRS self-certification via the encrypted portal after two reminders and a recorded call, Operations applies an outbound payment hold on 15 December 2026 (day +30) and refers the file to the AML Committee on 14 January 2027 (day +60).
