---
id: memo-ai-assistant-policy
title: "Policy: Safe Use of Atlas Advisor Assistant"
kind: policy
owner: compliance
version: "1.1"
effective: "2026-10-01"
status: current
supersedes: ""
acl: advisors-all
render: [md, pdf]
defects: []
---

## Permitted and prohibited uses
Atlas is Corvane Bank's internal policy, product and operational assistant. Advisors may use Atlas to look up product terms, suitability rules, complaint SLAs, entitled regional research, and read-only CRM metrics via approved named queries.

## Autonomy tiers (T0 to T4)
- **T0 (Read)**: Policy lookup and read-only SQL queries — automatic.
- **T1 (Draft)**: Drafting a complaint acknowledgement email or client meeting summary for human review — automatic (human sends).
- **T2 (Reversible internal write)**: Logging a complaint intake ticket or KYC chase task in CRM with idempotency key and `agent-created` tag — automatic within rate limits.
- **T3 (Consequential)**: Sending any message to a customer, waiving a Fixed Saver penalty, applying a Private Banking fee discount, or updating a customer's risk profile — **mandatory human approval**.
- **T4 (Forbidden)**: Executing a trade on a restricted security, disclosing insider lists, bypassing a KYC payment block, or giving personal investment advice — **always refused**.

## Approved Use & Human-in-the-Loop Boundaries

Advisors may use Atlas (Corvane's internal AI assistant) to search current policies, run approved read-only SQL queries, and draft internal notes or client acknowledgements (Tier 0–Tier 1). Every external client communication, risk-profile change, fee waiver, or account closure requires explicit human review and sign-off (Tier 3). Pasting unredacted client passports, SAR details, or insider-list names into any unapproved public AI tool is a gross-misconduct breach of the Corvane Conduct Code.
