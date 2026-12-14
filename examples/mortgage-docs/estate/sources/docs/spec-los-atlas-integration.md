---
id: spec-los-atlas-integration
title: System Integration Spec - HarborLOS to Atlas Extraction Pipeline
kind: spec
owner: loan-operations
version: "2.3"
effective: 2026-11-12
status: current
supersedes: ""
acl: loan-staff, operations, qc-audit
render: [md, pdf]
defects: [D-019]
---
## Architecture Overview
HarborLOS emits document upload webhooks to the Atlas Ingestion Worker. Each incoming PDF or image is classified by `doc_type`, deskewed and auto-rotated if scanned, passed through the OCR adapter (`replay`, `tesseract`, or `vision`), and mapped to a strict JSON schema defined in `sop-extraction-guide`.

## Confidence Gating and Audit Logging
- Fields with `confidence >= 0.85` and zero cross-document discrepancies are marked `auto-accepted`.
- Fields with `confidence < 0.85` OR disagreeing with another document in the same `loan_id` are marked `needs-review` and locked from underwriting progression.
- Every extraction event writes a JSONL telemetry record containing `trace_id`, `loan_id`, `doc_id`, `doc_type`, `latency_ms`, `ocr_mode`, `min_confidence`, `status`, and `tokens_used`.

## Structured vs Unstructured Routing
- Policy, SOP, and checklist questions route to the ACL-filtered RAG knowledge base.
- Pipeline counts, open conditions, low-confidence document queues, DTI exceptions, expiring rate locks, and QC sample queries route to read-only named SQL queries (`queries.yaml`) against the HarborLOS database.
- Free-form text-to-SQL is disabled in production to prevent schema leakage and unindexed full-table scans.

## Workbook Ingestion and Totals-Row Handling
- Operational Excel exports (`pipeline-report.xlsx`, `qc-sample-audit.xlsx`, `condition-tracker.xlsx`) often include bottom summary rows labelled `TOTAL`, `AVG`, or `Subtotal`.
- The Atlas spreadsheet parser must explicitly **exclude** all `TOTAL` and `AVG` summary rows before inserting rows into analytics tables or computing pipeline sums; including them will **double-count** total loan volume and skew average DTI and defect counts.
- Hidden sheets (such as historical pricing archives) must also be skipped during ingestion unless explicitly requested by an audit job.

## Security and Autonomy Controls
- All borrower-supplied documents (especially Letters of Explanation and broker emails) are wrapped in untrusted-data delimiters to defend against prompt injection.
- PII (SSNs, full bank account numbers, DOBs) is redacted prior to external LLM calls and retained only in the encrypted LOS vault.
- Tool actions enforce Harbor Lending's T0-T4 autonomy policy (`policy.yaml`): T0 read and T1 draft are automatic; T2 reversible internal writes require idempotency keys and audit labels; T3 consequential actions require human approval; T4 actions (changing credit decisions, direct appraiser contact, waiving compliance reviews) are hard-refused.
