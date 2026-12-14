---
title: ICM routing table
acl: engineering, support
owner: incident-management
updated: 2026-11-05
---
## Payments and checkout
Incidents for checkout-api and payment-gateway go to the queue PAY-ONCALL. The payments secondary is paged if PAY-ONCALL does not acknowledge in 10 minutes.

## Identity and sign-in
Incidents for login-service and token-service go to the queue IDENTITY-ONCALL. Sign-in incidents in one region are at least Sev 2.

## Unknown owner
If no team owns the failing service, route the incident to the queue SRE-TRIAGE and add the tag needs-owner. Never leave an incident without a queue.
