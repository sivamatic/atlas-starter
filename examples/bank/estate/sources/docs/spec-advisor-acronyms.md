---
id: spec-advisor-acronyms
title: "Corvane Advisory Systems & Regulatory Acronym Reference"
kind: spec
owner: advice-standards
version: "1.1"
effective: "2026-06-01"
status: current
supersedes: ""
acl: advisors-all
render: [md]
defects: [D-042]
---

## Dense regulatory shorthand used in Corvane workflows
Under MiFID II and PRIIPs, all retail EU advice requires RPQ validation, KID delivery, SFDR PAI capture, and RTS 28 venue disclosure prior to OMS release. APAC desks enforce MAS Notice 626 CDD/EDD, FAA-N16 suitability, and STRO STR reporting. High-risk PEPs undergo annual EDD and goAML SAR/STR triage under MLRO oversight, with FGDL/SDIC deposit caps and CSSF/BaFin/AMF/FIDReC ombudsman rights. PB desks track AUM, AMF bps, DPM benchmarks, and Lombard LTV margin calls, while Payments Ops handles SEPA, TARGET2, SWIFT camt.056 APP recalls, and CRS/FATCA TIN validation.

## Quick expansion table
| Acronym | Meaning |
|---|---|
| RPQ | Risk Profile Questionnaire (valid 24 months) |
| KID | Key Information Document (PRIIPs) |
| EDD / CDD | Enhanced / Customer Due Diligence |
| PEP | Politically Exposed Person |
| SAR / STR | Suspicious Activity / Transaction Report |
| AMF | Annual Management Fee (Private Banking) or Autorite des Marches Financiers |
| DPM | Discretionary Portfolio Management |
| LTV | Loan-to-Value (Lombard lending) |
| APP | Authorised Push Payment (scam) |

## Glossary Maintenance & Plain-Language Rule

Because Corvane Bank operates across Luxembourg, France, Germany, and Singapore, internal acronyms (such as RPQ, KID, EDD, UBO, SOW, AMF, CSSF, MAS, FIDReC, and APP) frequently confuse new joiners and retrieval pipelines. Client-facing emails and suitability letters must spell out every regulatory acronym on first use, while internal RAG ingestion pipelines should attach this glossary to expand shorthand queries consistently.
