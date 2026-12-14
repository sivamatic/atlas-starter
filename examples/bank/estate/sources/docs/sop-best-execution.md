---
id: sop-best-execution
title: "SOP: Best Execution and Order Routing Disclosure"
kind: sop
owner: trading-ops
version: "1.9"
effective: "2026-06-01"
status: current
supersedes: ""
acl: advisors-all
render: [md]
defects: []
---

## Best execution obligation
Corvane Bank takes all sufficient steps to obtain the best possible result for client orders, weighing price, total execution costs, speed, likelihood of execution and settlement. Retail orders are routed primarily by total consideration (price + explicit fees).

## Annual venue summary
Every April, Trading Operations publishes the RTS 28 / Top-5 Execution Venues summary on the Corvane client portal. Advisors must never route an order to a restricted security; the order system enforces an automatic hard block (`insider-lists`).
## Venue Monitoring & Client Orders

Under MiFID II best-execution obligations, Corvane Bank takes all sufficient steps to obtain the best possible result for clients considering price, total transaction cost, speed, likelihood of execution, and settlement reliability. Retail investment fund orders are routed via approved transfer-agent hubs without payment for order flow.

## Annual Review & Record-Keeping

The Best Execution Committee reviews execution-quality metrics quarterly and publishes an annual top-five venue summary. Advisors must timestamp every client order receipt in CRM and never delay order transmission to batch unrelated accounts.

## Worked Order-Transmission Audit Check

If a retail client places a 25,000 EUR UCITS fund subscription on a recorded line at 10:12 CET, the advisor must key the order into the transfer-agent hub before the 12:00 CET fund dealing cut-off so the client receives same-day NAV pricing. Holding the order until afternoon to batch with other accounts violates MiFID II best-execution timeliness and triggers an automated exception in Compliance's monthly 5% call-sampling audit.
