---
id: uw-fha-overlay-v2-0
title: FHA Program Underwriting Overlays (v2.0)
kind: policy
owner: credit-policy
version: "2.0"
effective: 2026-09-15
status: current
supersedes: ""
acl: underwriting
render: [md, pdf]
defects: []
---
## Harbor Lending FHA Overlays
Harbor Lending follows HUD Handbook 4000.1 with the following stricter investor overlays applied consistently across all six operating states:
- **Minimum Representative Credit Score:** **580** for 96.5% LTV (3.5% minimum down payment); manual underwrites (AUS Refer/Eligible) require a minimum representative credit score of **620** and at least 1 month of verified PITIA reserves.
- **Maximum DTI:** **43 percent** standard; **45 percent** maximum with senior underwriter sign-off (`senior-uw`) and at least one documented compensating factor (Harbor Lending does not approve AUS Approve/Eligible findings above 45% DTI).
- **Mortgage Insurance:** Upfront Mortgage Insurance Premium (UFMIP) of **1.75%** is financed into the loan amount; annual MIP follows the current HUD schedule (0.55% at > 95% LTV, 0.50% at <= 95% LTV for loans <= $726,200).
- **Non-Occupying Co-Borrowers:** Permitted on 1-unit primary residence purchases only, capped at **75% LTV** unless the co-borrower is an eligible family member defined by HUD.
- **Property Flipping Rule:** Properties resold within **90 calendar days** of the seller's acquisition date are ineligible. Resales between 91 and 180 days require an independent second FHA appraisal whenever the resale price exceeds the seller's acquisition price by more than 100%.

## Community Property State & Appraisal Rules
- In community property states (California, Idaho, Nevada, Washington), processors must pull a credit report for any **non-borrowing spouse** and include their monthly obligations in the borrower's DTI ratio.
- FHA Minimum Property Standards repairs (peeling paint on pre-1978 structures, missing handrails, roof remaining life < 2 years) must be completed and cleared via Form 1004D before closing.
- Document freshness (60 days for pay stubs and bank statements) and Atlas OCR confidence routing (`< 0.85` -> `needs-review`) apply identically to FHA files.
