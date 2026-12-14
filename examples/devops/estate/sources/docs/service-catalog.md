---
id: service-catalog
title: Service catalog
kind: kb
owner: platform-team
version: '2.0'
effective: '2026-10-01'
status: current
supersedes: ''
acl: engineering
render:
- md
- wiki-html
defects: []
---
## checkout-api
Owner: payments team. Tier 1. Pager rotation: payments-primary. Depends on orders-db and the payment gateway.

## search-gateway
Owner: discovery team. Tier 2. Pager rotation: discovery-primary. Terminates TLS for search traffic.

## orders-db
Owner: data platform team. Tier 1. Postgres primary with two read replicas.

## Choosing the owner
The customer-facing graph and the failing dependency are not always owned by the same rotation. Start from the operation that failed, then follow the dependency. If the gateway returned an authorization outcome but the order is absent, give the payments team the checkout trace reference. If order reads are stale while writes continue, give data platform both watermarks. Do not create two incidents just because one customer action crossed two services.

## Misleading green dependency
In the December report delay, the oldest interactive work item was the signal. Both read replicas were available. Routing the issue to a database failover simply because the report displayed order data would have consumed the wrong rotation. The service record for report-worker points to the scheduler path; attach its job class and oldest interactive age. Use the catalogue to find a person who can own the next decision, not to guess a root cause. When the person accepts the transfer, keep the old queue receipt as well.
