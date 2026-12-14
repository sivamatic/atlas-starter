---
id: research-distribution-policy
title: "Research Distribution and Regional Entitlement Policy"
kind: policy
owner: compliance
version: "2.0"
effective: "2026-06-01"
status: current
supersedes: ""
acl: advisors-all
render: [md, pdf]
defects: []
---

## Regional research walls
Corvane Bank produces licensed investment research separately for its European (EU) and Asia-Pacific (APAC) desks. Under MiFID II and MAS licensing conditions, EU research notes may only be accessed by advisors in the `advisors-eu` group, and APAC research notes may only be accessed by advisors in the `advisors-apac` group. Cross-region forwarding by email, chat or verbal summary is strictly prohibited.

## Sharing views with clients
Internal research notes must never be forwarded verbatim to clients. Advisors may quote house views to eligible clients only by using the Compliance-approved Client Summary sheet corresponding to their licensed region, and only after verifying that the view aligns with the client's suitability profile.

## Freshness and expiry
Every quarterly research note carries a 90-day validity window from its effective date. Once a new quarterly note is published, prior-quarter notes are marked `stale` and must not be cited in client meetings.

## Regional Firewall Enforcement & Breach Handling

Corvane Bank maintains strict regional research walls between EU (`advisors-eu`) and APAC (`advisors-apac`) to comply with MiFID II inducement rules and MAS licensing boundaries. Automated DLP rules scan outbound email and chat attachments for research headers. If an advisor accidentally receives a cross-region research note (for example, an APAC rates memo forwarded into an EU inbox), they must delete it immediately, refrain from citing it to clients, and log a Research Wall Breach ticket with Compliance within 24 hours.
