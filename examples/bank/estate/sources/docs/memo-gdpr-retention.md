---
id: memo-gdpr-retention
title: "Data Retention & GDPR Erasure Schedule (Compliance)"
kind: policy
owner: compliance
version: "2.0"
effective: "2026-07-01"
status: current
supersedes: ""
acl: compliance
render: [md]
defects: []
---

## Statutory retention vs GDPR right to erasure
Regulatory record-keeping obligations override GDPR Article 17 erasure requests during the statutory retention window:
- **KYC / AML identity and EDD files**: 5 years after relationship termination (7 years for Luxembourg Private Banking).
- **MiFID II advice records and call recordings**: 5 years (7 years where requested by CSSF/MAS).
- **Complaint files and ombudsman correspondence**: 6 years from closure.
- **Unstructured advisor chat / email logs**: 180 days unless flagged under legal hold.

AI assistants must never store raw client PII (IBAN, passport, national ID) in vector embeddings or trace span attributes.
## Audit Trails, AI Traces & Right to Erasure

When a client exercises a GDPR Article 17 erasure request, Corvane Bank must balance privacy rights against statutory AML, MiFID II, and complaints record-keeping duties. Operational caches, marketing lists, and non-statutory analytics snapshots must be purged within 30 calendar days, whereas regulated KYC files and recorded advice calls remain sealed in the immutable compliance vault until the statutory period expires.

## Engineering & FDE Controls

Any AI assistant or retrieval pipeline must strip personal identifiers before writing telemetry spans or evaluation logs, ensuring raw IBANs, tax numbers, and client names never persist outside the authorised core banking perimeter.
