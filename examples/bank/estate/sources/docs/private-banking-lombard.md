---
id: private-banking-lombard
title: "Private Banking Lombard (Securities-Backed) Lending Policy"
kind: policy
owner: private-banking-credit
version: "2.0"
effective: "2026-08-01"
status: current
supersedes: ""
acl: private-banking
render: [md, pdf]
defects: []
---

## Collateral advance rates (LTV)
Corvane Private Banking provides multicurrency Lombard credit facilities secured against pledged custody portfolios. Maximum Loan-to-Value (LTV) ratios by asset class:
- Cash & Money Market Funds (`CV-MMF-EUR`): 95% LTV
- Investment-Grade Sovereign & Corporate Bonds: 80% LTV
- Diversified UCITS Equity Funds: 65% LTV
- Approved Single-Name Large-Cap Equities: 50% LTV (max 15% single-issuer concentration)
- Structured Notes: 40% LTV (PPNs only; autocallables ineligible)

## Margin call triggers
A formal margin call is issued if portfolio LTV breaches +5 percentage points above the blended lending value, giving the client 3 business days to pledge additional collateral or reduce the loan. Forced liquidation occurs automatically if LTV exceeds +10 percentage points.
## Margin Calls & Collateral Monitoring

Lombard credit lines are marked to market daily by Credit Risk Operations. If portfolio drawdown pushes the actual Loan-to-Value ratio 5 percentage points above the contractual borrowing limit, a Margin Call notice is issued requiring the client to pledge additional eligible collateral or reduce the drawn balance within 5 business days.

## Concentrated Positions & Close-Out

Single-stock positions exceeding 20% of pledged collateral attract a concentration haircut or zero lending value. If a client fails to cure a margin shortfall or hits the hard close-out threshold, Credit Risk may liquidate pledged securities without further notice in accordance with the signed pledge agreement.

## Worked Collateral & Lending Value Example

Consider a Private Banking client pledging **1,200,000 EUR** of investment-grade corporate bonds (80% LTV) alongside **500,000 EUR** of diversified UCITS equity funds (65% LTV):
- IG bonds lending value: `1,200,000 * 0.80 = 960,000 EUR`
- UCITS equity funds lending value: `500,000 * 0.65 = 325,000 EUR`
- **Maximum Lombard lending value = 1,285,000 EUR** (blended LTV 75.6%).

If market drawdown reduces pledged value so the drawn balance exceeds the lending limit by 5 percentage points, Credit Risk issues a formal 5-business-day Margin Call.
