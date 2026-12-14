---
id: routing-table
title: ICM routing table
kind: kb
owner: incident-management
version: '2.0'
effective: '2026-11-05'
status: current
supersedes: ''
acl: engineering, support
render:
- md
- wiki-html
defects: []
---
## Payments and checkout
Incidents for checkout-api and payment-gateway go to the queue PAY-ONCALL. The payments secondary is paged if PAY-ONCALL does not acknowledge in 10 minutes.

## Identity and sign-in
Incidents for login-service and token-service go to the queue IDENTITY-ONCALL. Sign-in incidents in one region are at least Sev 2.

## Unknown owner
If no team owns the failing service, route the incident to the queue SRE-TRIAGE and add the tag needs-owner. Never leave an incident without a queue.

## Queue receipt
A queue assignment and a page acknowledgement are different events. Record the queue and the time it received the incident. A service can have many similarly named dashboards; route using the catalogue ID rather than the display title. When an owner is missing, keep the SRE intake receipt and request catalogue repair. After the owner accepts the transfer, keep the old assignment in the timeline so the next responder can explain the delay.

## Support handoff example
If a customer reports payment failure after a successful login, do not route by the page on which the customer first noticed trouble. Establish which operation failed. A checkout authorization points to PAY-ONCALL; a first-session creation failure points to IDENTITY-ONCALL. If neither can be established, attach the observed operation and assign SRE-TRIAGE with needs-owner rather than holding an unassigned ticket.
