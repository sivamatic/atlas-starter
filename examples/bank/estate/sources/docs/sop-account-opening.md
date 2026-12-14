---
id: sop-account-opening
title: "SOP: Retail Account Opening and KYC Verification"
kind: sop
owner: retail-ops
version: "3.4"
effective: "2026-08-10"
status: current
supersedes: ""
acl: advisors-all
render: [md, wiki-html]
defects: [D-041]
---

## Step-by-step onboarding workflow
1. Confirm applicant is aged 18 or older and resides in an eligible EU or APAC country.
2. Collect government photo ID (passport or national ID) and proof of address dated within 3 months via the encrypted KYC portal (do not use the retired SharePoint link `https://old-intranet.corvane.example/kyc/v2/upload` which is decommissioned).
3. Capture CRS/FATCA tax residency self-certification and expected monthly turnover.
4. Run automated sanctions and PEP screening; if a hit appears, follow `sanctions-screening-sop`.
5. For the legacy PDF checklist template, staff previously used `https://old-intranet.corvane.example/forms/account-open-2023.pdf` — replace with the current CRM onboarding wizard.
6. Once KYC status moves to `verified`, activate the current account and offer eligible savings products such as Fixed Saver.
## Pre-Activation Quality Check

Before an account moves from `pending_kyc` to `active` in the core banking ledger, a second-line Operations checker must verify that the signed Account Opening Form, certified ID, proof of address dated within 90 days, tax-residency self-certification (CRS/FATCA), and initial sanctions screening result are all attached in CRM.

## Funding & Product Linking

For Fixed Saver onboarding, staff must confirm the applicant is aged 18 or over, holds an active personal Corvane current account, and is not applying on behalf of a corporate entity (businesses must be routed to Business Deposit).
