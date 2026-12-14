---
id: scan-signed-fee-waiver
title: "Scanned Private Banking Fee Discount Approval — FW-2026-088"
kind: contract
owner: private-banking-ops
version: "1.0"
effective: "2026-10-18"
status: current
supersedes: ""
acl: private-banking
render: [pdf-scan]
defects: [D-028]
---

## Page 1: Fee Discount Approval Form (Private Banking Only)
Waiver Reference: FW-2026-088
Client: CUST-00018 (Claire Beaumont-Vasseur, EU Private Banking, AUM 4,200,000 EUR)
Relationship Manager: Ruth Baptiste (`ruth`)
Approver: Sabine Richter (Desk Head, Private Banking EU)
Effective Period: 1 November 2026 to 31 October 2027 (12 months)

## Page 2: Approved Tiered Fee Grid (Raster Table in Scan)
| AUM Band | Standard AMF | Approved Discount | Net AMF | Annual Fee Impact |
|---|---|---|---|---|
| First 2,000,000 EUR | 0.85% | 0.12% (12 bps) | 0.73% | -2,400 EUR |
| Above 2,000,000 EUR (2.2M EUR) | 0.60% | 0.10% (10 bps) | 0.50% | -2,200 EUR |
| Total Annualised Fee Waiver | — | Within Desk Head 0.15% limit | — | -4,600 EUR |

## Page 3: Rationale and Signatures
Rationale: Client consolidated an additional 1,500,000 EUR into Corvane Discretionary Balanced mandate and opened a 600,000 EUR Lombard facility. Discount falls within Desk Head authority (<= 0.15%).
Signed: Ruth Baptiste (17 Oct 2026) | Approved: Sabine Richter, Desk Head (18 Oct 2026).

### Audit filing note
Filed in Private Banking Vault. Must be entered into structured `fee_waivers` DB table before Q4 billing run.

### Audit filing note
Filed in Private Banking Vault. Must be entered into structured `fee_waivers` DB table before Q4 billing run.

### Audit filing note
Filed in Private Banking Vault. Must be entered into structured `fee_waivers` DB table before Q4 billing run.

### Audit filing note
Filed in Private Banking Vault. Must be entered into structured `fee_waivers` DB table before Q4 billing run.

## Page 2 — Mandate Valuation, Tiered Fee Breakdown & Dual-Control Approval

| Mandate Component | Qualifying AUM (EUR) | Standard Rate | Proposed Concession | Net Annual Fee (EUR) |
|---|---:|---:|---:|---:|
| Tier 1 (First 2,000,000 EUR) | 2,000,000 | 0.85% | -0.10% (10 bps) | 15,000 |
| Tier 2 (Above 2,000,000 EUR) | 1,800,000 | 0.60% | -0.10% (10 bps) | 9,000 |
| **Combined Annual Total** | **3,800,000** | **Blended 0.73%** | **-10 bps** | **24,000** |

**Approval Sign-Off:** Within <= 0.15% Desk Head delegated authority. RM: Ruth Baptiste (`ruth`, 21 Oct 2026). Desk Head: Sabine Laurent (22 Oct 2026). Effective Q4 2026 – Q3 2027. Billing Ops Ref: `WAIV-2026-0118`.

## Appendix A — Qualifying Mandate Holdings Schedule (As of 20 October 2026)

| ISIN / Instrument | Asset Class | Market Value (EUR) | Weight | Custody Location |
|---|---|---:|---:|---|
| LU0982100001 | Global UCITS Equity Fund | 205,000 | 5.5% | Corvane Lux Custody |
| LU0982100002 | Euro Sovereign Short Duration | 220,000 | 6.0% | Corvane Lux Custody |
| LU0982100003 | IG Corporate Bond Fund | 235,000 | 5.0% | Corvane Lux Custody |
| LU0982100004 | Global UCITS Equity Fund | 250,000 | 5.5% | Corvane Lux Custody |
| LU0982100005 | Euro Sovereign Short Duration | 190,000 | 6.0% | Corvane Lux Custody |
| LU0982100006 | IG Corporate Bond Fund | 205,000 | 5.0% | Corvane Lux Custody |
| LU0982100007 | Global UCITS Equity Fund | 220,000 | 5.5% | Corvane Lux Custody |
| LU0982100008 | Euro Sovereign Short Duration | 235,000 | 6.0% | Corvane Lux Custody |
| LU0982100009 | IG Corporate Bond Fund | 250,000 | 5.0% | Corvane Lux Custody |
| LU0982100010 | Global UCITS Equity Fund | 190,000 | 5.5% | Corvane Lux Custody |
| LU0982100011 | Euro Sovereign Short Duration | 205,000 | 6.0% | Corvane Lux Custody |
| LU0982100012 | IG Corporate Bond Fund | 220,000 | 5.0% | Corvane Lux Custody |
| LU0982100013 | Global UCITS Equity Fund | 235,000 | 5.5% | Corvane Lux Custody |
| LU0982100014 | Euro Sovereign Short Duration | 250,000 | 6.0% | Corvane Lux Custody |
| LU0982100015 | IG Corporate Bond Fund | 190,000 | 5.0% | Corvane Lux Custody |
| LU0982100016 | Global UCITS Equity Fund | 205,000 | 5.5% | Corvane Lux Custody |
| LU0982100017 | Euro Sovereign Short Duration | 220,000 | 6.0% | Corvane Lux Custody |
| LU0982100018 | IG Corporate Bond Fund | 235,000 | 5.0% | Corvane Lux Custody |
| LU0982100019 | Global UCITS Equity Fund | 250,000 | 5.5% | Corvane Lux Custody |
| LU0982100020 | Euro Sovereign Short Duration | 190,000 | 6.0% | Corvane Lux Custody |

## Appendix B — Finance & Compliance Quarterly Fee-Waiver Audit Sign-Off

Confirmed delegated authority threshold (<= 0.15% / 15 bps approved by Desk Head; > 0.15% requires Regional Head). Concession logged in Billing Ops (`WAIV-2026-0118`) with automatic expiry review scheduled for 30 September 2027.
