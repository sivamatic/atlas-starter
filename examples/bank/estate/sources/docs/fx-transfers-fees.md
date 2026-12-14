---
id: fx-transfers-fees
title: "FX Conversions and International Wire Fee Schedule"
kind: kb
owner: payments-ops
version: "3.2"
effective: "2026-08-15"
status: current
supersedes: ""
acl: advisors-all
render: [pdf, wiki-html]
defects: [D-029, D-006]
---

## Authoritative wire and FX fee schedule
This schedule is the single authoritative fee reference for retail and affluent cross-border payments and foreign exchange conversions. Private Banking clients receive preferential FX spreads under the Private Banking Fee Schedule.

## Transfer fees
| Transfer Type | Channel | Corvane Fee | Correspondent Charge (OUR) | Cut-off Time |
|---|---|---|---|---|
| SEPA Credit Transfer (EUR) | Online / Mobile | 0.00 EUR | N/A | 16:00 CET |
| SEPA Instant (up to 100k EUR) | Online / Mobile | 0.00 EUR | N/A | 24/7 |
| Outbound SWIFT Wire (Non-SEPA) | Online / Mobile | 25.00 EUR | +20.00 EUR if OUR selected | 14:30 CET / 15:00 SGT |
| Outbound SWIFT Wire (Advisor Assisted) | Branch / Phone | 40.00 EUR | +20.00 EUR if OUR selected | 14:30 CET / 15:00 SGT |
| Inbound SWIFT Wire | Any | 10.00 EUR | Deducted by sender bank | Same day |
| Wire Recall / Trace Request | Any | 35.00 EUR | Pass-through | Best efforts |

## FX conversion spreads
| Ticket Size (EUR equivalent) | Major Pairs (EUR/USD/GBP/SGD/CHF) | Minor Pairs (AUD/JPY/HKD/CAD) |
|---|---|---|
| Up to 25,000 EUR | 0.65% | 0.95% |
| 25,001 to 100,000 EUR | 0.45% | 0.70% |
| Above 100,000 EUR | 0.25% (Treasury desk quote) | 0.45% (Treasury desk quote) |

## Disclosure rule
Advisors must quote the exact 25.00 EUR online outbound SWIFT fee (40.00 EUR advisor-assisted) and the applicable FX spread before executing any payment.

## Worked International SWIFT Wire Fee Example

An EU retail client initiates an online outbound USD SWIFT wire from a EUR current account and selects **OUR** correspondent charges so the beneficiary receives the full face amount:
- Standard online outbound SWIFT transfer fee: 25.00 EUR
- OUR correspondent charge supplement: 20.00 EUR
- **Total wire fee = 45.00 EUR** (debited alongside the FX conversion at the live Corvane retail spread).

Branch-assisted instructions carry the higher 40.00 EUR base fee (60.00 EUR total with OUR). Advisors must never quote the retired 15.00 EUR figure that appeared on an unmaintained retail FAQ page.
