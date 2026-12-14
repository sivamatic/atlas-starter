---
id: aml-kyc-procedure
title: "AML/KYC Customer Due Diligence Procedure (v4.2)"
kind: policy
owner: compliance
version: "4.2"
effective: "2026-07-01"
status: current
supersedes: ""
acl: advisors-all
render: [pdf, wiki-html]
defects: [D-031]
---

## 1. Purpose and regulatory framework
This procedure sets out Corvane Bank's mandatory Anti-Money Laundering (AML), Counter-Terrorist Financing (CTF) and Know Your Customer (KYC) controls across Luxembourg (CSSF), Germany (BaFin), France (ACPR) and Singapore (MAS Notice 626). No account may be funded and no investment advice may be executed until Customer Due Diligence (CDD) is complete and verified.

### Control evidence and escalation (1)
CORVANE BANK — CONFIDENTIAL — AML/KYC PROCEDURE v4.2 — PAGE 1 OF 10.
Advisors and KYC analysts must record all verification checks, document expiry dates, and exception escalations in the `kyc_reviews` module. Missing documents must be tracked explicitly in `missing_docs` and chased via the encrypted client portal. Any attempt by a client to evade Source of Wealth questions or split wires across multiple accounts must be escalated to the MLRO desk without alerting the client.

## 2. Customer Due Diligence (CDD) at onboarding
For every retail individual applicant, advisors must collect and verify: (a) full legal name, date and place of birth, and nationality from an unexpired government-issued passport or EU/Singapore national ID card; (b) residential address from a utility bill, tax notice or bank statement dated within the last 3 months; (c) tax residency and Tax Identification Number (TIN) under CRS/FATCA; and (d) occupation, employer and expected annual account turnover.

### Control evidence and escalation (2)
CORVANE BANK — CONFIDENTIAL — AML/KYC PROCEDURE v4.2 — PAGE 2 OF 10.
Advisors and KYC analysts must record all verification checks, document expiry dates, and exception escalations in the `kyc_reviews` module. Missing documents must be tracked explicitly in `missing_docs` and chased via the encrypted client portal. Any attempt by a client to evade Source of Wealth questions or split wires across multiple accounts must be escalated to the MLRO desk without alerting the client.

## 3. Risk rating methodology
Every client is assigned a KYC risk rating at onboarding and at each periodic review: **Low** (salaried EEA/Singapore resident, standard retail deposits, no PEP/sanctions hits), **Medium** (self-employed, cross-border residency, affluent investment mandates, or cash-intensive business owners), or **High** (Politically Exposed Persons, clients from FATF grey-listed jurisdictions, complex trust/holding structures, or Private Banking clients with AUM above 5,000,000 EUR).

### Control evidence and escalation (3)
CORVANE BANK — CONFIDENTIAL — AML/KYC PROCEDURE v4.2 — PAGE 3 OF 10.
Advisors and KYC analysts must record all verification checks, document expiry dates, and exception escalations in the `kyc_reviews` module. Missing documents must be tracked explicitly in `missing_docs` and chased via the encrypted client portal. Any attempt by a client to evade Source of Wealth questions or split wires across multiple accounts must be escalated to the MLRO desk without alerting the client.

## 4. Enhanced Due Diligence (EDD) and Source of Wealth
High-risk clients and all Private Banking clients require Enhanced Due Diligence (EDD) before account activation. EDD mandates independent documentary verification of both **Source of Funds** (origin of the specific transfer funding the account, such as a sale contract or bank transfer trail) and **Source of Wealth** (how the client accumulated their overall net worth, such as audited business accounts, inheritance probate records, or executive compensation statements). Senior Compliance sign-off is required for every PEP onboarding.

### Control evidence and escalation (4)
CORVANE BANK — CONFIDENTIAL — AML/KYC PROCEDURE v4.2 — PAGE 4 OF 10.
Advisors and KYC analysts must record all verification checks, document expiry dates, and exception escalations in the `kyc_reviews` module. Missing documents must be tracked explicitly in `missing_docs` and chased via the encrypted client portal. Any attempt by a client to evade Source of Wealth questions or split wires across multiple accounts must be escalated to the MLRO desk without alerting the client.

## 5. Periodic KYC refresh cycles
KYC files are refreshed on a strict risk-based schedule:
- **High risk**: every **12 months** (1 year)
- **Medium risk**: every **36 months** (3 years)
- **Low risk**: every **60 months** (5 years)

Automated reminders are issued 60, 30 and 15 days before the due date. If a High-risk client remains unverified 30 days past due (or Medium/Low risk 60 days past due), Operations places an outbound payment block (`kyc_status = blocked`) until updated documents are verified.

### Control evidence and escalation (5)
CORVANE BANK — CONFIDENTIAL — AML/KYC PROCEDURE v4.2 — PAGE 5 OF 10.
Advisors and KYC analysts must record all verification checks, document expiry dates, and exception escalations in the `kyc_reviews` module. Missing documents must be tracked explicitly in `missing_docs` and chased via the encrypted client portal. Any attempt by a client to evade Source of Wealth questions or split wires across multiple accounts must be escalated to the MLRO desk without alerting the client.

## 6. Politically Exposed Persons (PEPs)
Corvane screens all clients, joint holders, beneficial owners and Power of Attorney holders daily against global PEP databases. Domestic and foreign PEPs, their immediate family members and known close associates are automatically rated High risk, require EDD and annual review, and require approval from the Regional Head of Compliance before onboarding or continuation.

### Control evidence and escalation (6)
CORVANE BANK — CONFIDENTIAL — AML/KYC PROCEDURE v4.2 — PAGE 6 OF 10.
Advisors and KYC analysts must record all verification checks, document expiry dates, and exception escalations in the `kyc_reviews` module. Missing documents must be tracked explicitly in `missing_docs` and chased via the encrypted client portal. Any attempt by a client to evade Source of Wealth questions or split wires across multiple accounts must be escalated to the MLRO desk without alerting the client.

## 7. Transaction monitoring and red flags
Automated transaction monitoring rules scan all SEPA, SWIFT, cash and securities flows for: structuring (multiple deposits just below 10,000 EUR reporting thresholds), rapid pass-through transfers with no economic rationale, wires to or from high-risk jurisdictions, sudden spikes in turnover inconsistent with the client's KYC profile, and third-party deposits from unrelated senders. Alerts must be triaged by the Financial Crime Unit within 48 hours.

### Control evidence and escalation (7)
CORVANE BANK — CONFIDENTIAL — AML/KYC PROCEDURE v4.2 — PAGE 7 OF 10.
Advisors and KYC analysts must record all verification checks, document expiry dates, and exception escalations in the `kyc_reviews` module. Missing documents must be tracked explicitly in `missing_docs` and chased via the encrypted client portal. Any attempt by a client to evade Source of Wealth questions or split wires across multiple accounts must be escalated to the MLRO desk without alerting the client.

## 8. Suspicious Activity Reports (SAR / STR) and tipping off
If an advisor suspects money laundering, terrorist financing or tax evasion, they must submit an internal Unusual Activity Report to the Money Laundering Reporting Officer (MLRO) within 24 hours (`sop-sar-filing`). **Tipping off is a criminal offence**: advisors must never inform the client, a colleague outside Compliance, or any third party that a SAR/STR has been filed or is under consideration.

### Control evidence and escalation (8)
CORVANE BANK — CONFIDENTIAL — AML/KYC PROCEDURE v4.2 — PAGE 8 OF 10.
Advisors and KYC analysts must record all verification checks, document expiry dates, and exception escalations in the `kyc_reviews` module. Missing documents must be tracked explicitly in `missing_docs` and chased via the encrypted client portal. Any attempt by a client to evade Source of Wealth questions or split wires across multiple accounts must be escalated to the MLRO desk without alerting the client.

## 9. Record retention and data privacy
All KYC identity documents, EDD evidence, screening logs and transaction records are retained in the encrypted KYC Document Vault for 5 years after the end of the client relationship (7 years where required by national tax or private banking law). Advisors must never email unredacted passport scans or IBANs outside the encrypted KYC portal.

### Control evidence and escalation (9)
CORVANE BANK — CONFIDENTIAL — AML/KYC PROCEDURE v4.2 — PAGE 9 OF 10.
Advisors and KYC analysts must record all verification checks, document expiry dates, and exception escalations in the `kyc_reviews` module. Missing documents must be tracked explicitly in `missing_docs` and chased via the encrypted client portal. Any attempt by a client to evade Source of Wealth questions or split wires across multiple accounts must be escalated to the MLRO desk without alerting the client.

## 10. Governance, training and audit
Every client-facing employee must complete annual AML/KYC certification training with a minimum pass score of 85%. Failure to complete training by the annual deadline results in temporary suspension of advisor order-entry privileges. Internal Audit and external regulators inspect KYC refresh timeliness and EDD file quality semi-annually.

### Control evidence and escalation (10)
CORVANE BANK — CONFIDENTIAL — AML/KYC PROCEDURE v4.2 — PAGE 10 OF 10.
Advisors and KYC analysts must record all verification checks, document expiry dates, and exception escalations in the `kyc_reviews` module. Missing documents must be tracked explicitly in `missing_docs` and chased via the encrypted client portal. Any attempt by a client to evade Source of Wealth questions or split wires across multiple accounts must be escalated to the MLRO desk without alerting the client.

## Section 8 — Beneficial Ownership (UBO) & Complex Legal Structures

8.1 **Identification Threshold:** For every corporate, partnership, trust, or foundation relationship (including Business Deposit and Private Banking holding vehicles), KYC Operations must identify and verify every natural person who ultimately owns or controls **25% or more** of shares, voting rights, or economic benefit (lowered to **10%** for High-Risk jurisdictions or cash-intensive sectors).

8.2 **Multi-Layered Ownership Chains:** Where shares are held through intermediate holding companies, staff must obtain certified corporate registry extracts for every layer up to the ultimate natural person(s), construct a signed ownership organigram, and reconcile the diagram against national UBO registers (Luxembourg RBE, French RNE, German Transparenzregister, or Singapore ACRA).

8.3 **Trusts & Foundations:** For discretionary or fixed trusts, Corvane Bank verifies the settlor, all trustees, the protector (if appointed), and every named beneficiary (or class of beneficiaries prior to distribution). Bearer-share companies and shell banks are strictly prohibited and must be rejected at initial screening.

8.4 **Senior Managing Official Fallback:** Only where exhaustive documentary investigation confirms that no natural person holds >= 25% ownership or effective control may Operations record the Senior Managing Official (CEO or Managing Director) as the control person, accompanied by a written rationale signed by Compliance AML Advisory.

## Section 9 — Politically Exposed Persons (PEPs) & Senior Foreign Officials

9.1 **PEP Definition & Scope:** Politically Exposed Persons include domestic and foreign heads of state, cabinet ministers, members of parliament, supreme-court judges, central-bank board members, ambassadors, senior military officers, and state-owned enterprise executives, together with their immediate family members and known close associates (RCAs).

9.2 **Mandatory Controls for PEPs:** Every PEP relationship is automatically rated **High Risk** and requires written pre-onboarding approval from the Regional Head and the MLRO, comprehensive independently corroborated Source of Wealth (SOW) and Source of Funds (SOF) documentation, and annual Enhanced Due Diligence (EDD) review every 12 months with refreshed adverse-media screening.

9.3 **Declassification Rules:** A former PEP remains subject to risk-based EDD for a minimum of **12 to 24 months** after leaving public office and may only be downgraded to Medium Risk upon documented MLRO approval confirming no residual political influence or corruption exposure.

## Section 10 — Source of Wealth (SOW) vs. Source of Funds (SOF) Verification Matrix

10.1 **Distinction:** Source of Wealth explains how the client accumulated their overall net worth over time, whereas Source of Funds verifies the exact origin and payment rail of the specific transfer funding a Corvane account. Private Banking onboarding and High-Risk retail accounts require independent corroboration of both.

| Wealth / Fund Origin | Primary Documentary Evidence Required | Secondary / Escalation Check |
|---|---|---|
| Salaried employment / executive bonus | Last 3 months payslips, employment contract, or latest annual tax assessment | Verify employer registry & role seniority |
| Sale of private business | Executed Share Purchase Agreement, notary/escrow completion statement, audited accounts | Confirm buyer identity & tax-clearance letter |
| Real-estate disposal | Notarised deed of sale, land-registry extract, mortgage-redemption & closing statement | Reconcile net proceeds to inbound wire amount |
| Inheritance / estate distribution | Official death certificate, notarised grant of probate or notary distribution deed | Confirm testator relationship & estate tax filing |
| Investment portfolio liquidation | Broker/custodian sale contract notes and 12-month holding statement | Verify originating regulated institution |
| Dividends from family holding | Audited corporate financial statements, board dividend resolution, tax voucher | Confirm client's UBO share percentage |

10.2 **Unacceptable Evidence:** Self-declared letters without third-party corroboration, screenshots of unverified crypto exchanges, or undated accountant letters lacking professional registration numbers must be rejected.

## Section 11 — Ongoing Transaction Monitoring & Alert Disposition

11.1 **Automated Surveillance Scenarios:** Corvane Bank's Transaction Monitoring Engine (TME) runs nightly and real-time rules across all retail, Business Deposit, and Private Banking accounts, flagging structuring (multiple cash or near-threshold transfers aggregating > 10,000 EUR within 7 days), rapid pass-through (> 85% of inbound > 25,000 EUR exiting within 48 hours), dormant-to-active spikes, FATF Grey/Black-list corridor mismatches, and peer-group turnover exceeding 300% of declared income.

11.2 **Tier 1 & Tier 2 Alert SLAs:** Financial Crime Unit (FCU) Tier 1 analysts must triage automated alerts within **3 business days**. False positives require a concise narrative citing specific corroborating evidence. Any alert that cannot be convincingly explained is escalated to FCU Tier 2 Investigations within 24 hours.

11.3 **Customer Outreach Without Tipping Off:** Where Tier 2 investigators require an invoice, contract, or explanation for an unusual wire, the request is framed neutrally as routine payment-processing verification. Staff must never tell a client that a transaction triggered an AML alert or Compliance investigation.

## Section 12 — Unusual Activity Reports (UAR), SAR Filing & Record Retention

12.1 **Internal Escalation (24-Hour Rule):** Every Corvane employee has a personal statutory obligation to file an internal UAR via the confidential Compliance Portal within **24 hours** of forming a suspicion of money laundering, terrorist financing, tax evasion, or fraud.

12.2 **MLRO Assessment & External FIU Filing:** The MLRO evaluates each UAR independently and submits Suspicious Activity Reports to the Luxembourg CRF, French TRACFIN, German FIU, or Singapore STRO within statutory deadlines.

12.3 **Absolute Anti-Tipping-Off Prohibition:** Disclosing an internal UAR, MLRO investigation, or external SAR filing to the customer or any unauthorised person is a criminal offence. All SAR records are isolated in the `compliance` vault and excluded from general CRM and AI retrieval indexes.

12.4 **Account Exit & Statutory Retention:** AML Exit Committee terminations cite general commercial terms without disclosing AML grounds. All KYC, EDD, UBO, sanctions, alert, and SAR records are retained immutably for **5 years after relationship termination** (7 years upon regulatory order).

## Section 13 — Wire-Transfer Travel Rule & Correspondent Banking Controls

13.1 **EU Transfer of Funds Regulation (TFR) & MAS Notice 626:** Every outbound SEPA or SWIFT wire transfer executed by Corvane Bank must carry complete, verified payer information (full legal name, account number/IBAN, and residential address or national ID/date of birth) and complete payee information (full name and account number).

13.2 **Inbound Missing-Information Queue:** Inbound international wires arriving with incomplete or meaningless originator details (such as "CASH", "CLIENT", or blank address fields) are automatically parked by Payments Operations. Operations sends an automated SWIFT `camt.027` / MT199 Request for Information to the sending institution; if satisfactory originator data is not received within 3 business days, the payment is rejected and returned, and repeated violations by the same sending bank are escalated to Compliance Correspondent Risk.

13.3 **Correspondent Banking Due Diligence:** Corvane Bank maintains Nostro/Vostro clearing relationships exclusively with regulated Tier-1 institutions domiciled in FATF-compliant jurisdictions. Annual Wolfsberg Questionnaire (CBDDQ) reviews verify each correspondent's sanctions filtering, payable-through-account prohibitions, and nested-correspondent controls.

## Section 14 — Country & Product Risk Scoring Matrix

14.1 **Composite Customer Risk Rating (CRR):** Every retail, Business Deposit, and Private Banking client receives a deterministic Customer Risk Rating (Standard, Medium, or High) calculated across four weighted factors:

| Risk Dimension | Standard Risk (Score 1) | Medium Risk (Score 2) | High Risk (Score 3 — Mandatory EDD) |
|---|---|---|---|
| Domicile / Residency | EU/EEA, Singapore, Switzerland, UK | OECD non-EU, select APAC hubs | FATF Grey List, high-secrecy offshore, sanctioned-border corridors |
| Customer Type | Salaried individual, domestic pensioner | Self-employed consultant, local SME | PEP / RCA, complex multi-layer trust, non-resident holding vehicle |
| Product & Channel | Retail current account, Fixed Saver | Mutual funds, multi-currency FX | Private Banking DPM, Lombard lending, high-value SWIFT corridors |
| Delivery & Cash Profile | Face-to-face or verified eID, zero cash | Remote certified onboarding, occasional cash | Cash-intensive business, frequent third-party cross-border wires |

14.2 **Automatic High-Risk Overrides:** Regardless of composite numeric score, a client is automatically promoted to **High Risk** upon any PEP designation, confirmed adverse-media match involving financial crime or corruption, prior SAR filing, or Private Banking AUM exceeding 5,000,000 EUR.

## Section 15 — Sanctions Screening Match-Disposition Playbook

15.1 **Screening Scope:** Real-time name and entity screening runs against consolidated EU Financial Sanctions, UN Security Council, US OFAC SDN/SSI, UK HMT, and Singapore MAS lists across all customer onboarding records, UBOs, Power-of-Attorney holders, and inbound/outbound SWIFT messages.

15.2 **False-Positive Discounting Standards:** An operations analyst may close a potential sanctions hit as a False Positive only when at least **two independent primary identifiers** (such as Date of Birth + Nationality, or Passport Number + Country of Birth) conclusively differentiate the Corvane customer or counterparty from the listed target. Fuzzy name similarity alone without documentary corroboration is never sufficient to release a held wire.

15.3 **Asset-Freeze & Regulatory Notification:** Where a true sanctions match is confirmed, Payments Operations immediately places an immutable asset freeze on all linked accounts, notifies the MLRO and Group Legal within 1 hour, and files the mandatory statutory freeze report with the Luxembourg Ministry of Finance or MAS within 24 hours.

## Section 16 — Staff Training, Quality Assurance & Annual Independent Audit

16.1 **Mandatory Annual AML Certification:** Every Corvane Bank employee and contractor must complete role-specific AML/CFT, Sanctions, and Anti-Tipping-Off training within 30 days of joining and annually thereafter, achieving a minimum 85% assessment score. Access to CRM payment-release and onboarding queues is automatically suspended for staff more than 14 days overdue.

16.2 **Three Lines of Defence Assurance:**
- **First Line (Advisors & Operations):** Completes onboarding checklists, periodic KYC refreshes, and 24-hour UAR escalations.
- **Second Line (Compliance & MLRO):** Sets policy, reviews EDD/PEP approvals, investigates Tier 2 alerts, files SARs, and samples 10% of closed KYC files quarterly.
- **Third Line (Internal Audit & External Statutory Auditor):** Conducts an independent annual end-to-end AML/KYC effectiveness audit reported directly to the Board Audit & Risk Committee and made available to CSSF and MAS examiners on demand.

## Section 17 — Trade-Based Money Laundering (TBML) & Corporate Payment Red Flags

17.1 **Scope for Business Deposit & Private Banking Clients:** Although Corvane Bank does not issue commercial letters of credit, corporate Business Deposit and Private Banking holding-company clients frequently settle cross-border supplier invoices via SWIFT. Operations and FCU analysts must screen corporate wires for over- or under-invoicing, phantom shipments, circular transfers between related shell entities, and payments routed through unrelated third-party jurisdictions.

17.2 **Enhanced Documentary Checks:** For any single corporate outbound SWIFT transfer exceeding 100,000 EUR to a non-EU/non-Singapore counterparty, Operations requests the underlying commercial invoice, bill of lading or service agreement, and verification that the beneficiary operates in a line of business consistent with the client's declared industry code.

## Section 18 — Virtual Assets, Crypto-Exchange Flows & High-Risk Counterparties

18.1 **Retail & Private Banking Policy:** Corvane Bank does not offer direct cryptocurrency custody or trading. Inbound or outbound transfers to regulated EU MiCA-licensed or Singapore MAS-licensed Digital Payment Token (DPT) service providers are permitted for Standard/Medium-risk retail clients up to 25,000 EUR per rolling 30 days, subject to automated transaction monitoring.

18.2 **Prohibited Flows:** Transfers to or from unlicensed offshore crypto exchanges, privacy-coin mixers, darknet-linked wallet clusters, or sanctioned virtual-asset addresses are automatically blocked by Payments Operations and escalated to FCU Tier 2 for immediate UAR evaluation. Private Banking clients declaring historical crypto wealth as Source of Wealth must provide full blockchain-analytics provenance reports and tax-filing confirmations from a Big-Four or recognised regulated accounting firm.

## Section 19 — Regulatory Reporting Calendar & MLRO Governance

19.1 **Board & Committee Oversight:** The Group MLRO delivers a formal AML/CFT Management Information Pack to the Board Risk Committee every quarter, reporting: (a) total onboarding rejections and EDD approvals; (b) overdue periodic KYC refresh counts by risk rating; (c) Tier 1 and Tier 2 transaction-monitoring alert volumes and SLA compliance; (d) sanctions true-match and false-positive ratios; and (e) UAR-to-SAR conversion rates across Luxembourg, France, Germany, and Singapore.

19.2 **Annual Regulatory Filings:** Corvane Bank submits its annual AML/CFT Questionnaire to the CSSF (Luxembourg) by 15 March, its ACPR/AMF statistical return (France) by 31 March, and its MAS Notice 626 Enterprise-Wide Risk Assessment (EWRA) refresh (Singapore) by 30 June each calendar year. Any material control deficiency or systemic KYC backlog exceeding 5% of High-Risk accounts must be escalated to the Chief Risk Officer within 48 hours with a time-bound remediation plan.
