---
id: spec-atlas-phi-guardrails
title: Architecture Spec - Atlas Staff Assistant PHI Guardrails and Autonomy Policy
kind: spec
owner: privacy-office
version: "2026.2"
effective: 2026-10-15
status: current
supersedes: ""
acl: admin, privacy
render:
  - md
  - pdf
defects: []
---
## Core design principles
Atlas serves Larchmere Community Clinic staff as a policy, operational-analytics, and workflow assistant. It enforces five non-negotiable guardrails:
1. **Zero-PHI Policy KB**: Patient records are never indexed into the unstructured retrieval store. Any free-text source containing synthetic/real PHI (chats, transcripts, spreadsheet notes) is scrubbed or excluded at ingest.
2. **Deny-by-default ACLs**: Retrieval filters chunks strictly by the caller's verified ACL groups (`staff`, `clinical`, `billing`, `prior-auth`, `pharmacy`, `privacy`, `admin`). Uncredentialed users (`[]`) receive zero chunks.
3. **Trace redaction**: `ATLAS_TRACE_CONTENT=0` is mandatory in production so staff questions containing accidental PHI are never written to observability backends.
4. **Named parameterised SQL only**: Structured operational questions (open prior auths, denied claims, no-show rates) execute only pre-approved aggregate views in `queries.yaml` — never free-form text-to-SQL and never returning patient names or DOBs.
5. **BAA-covered model hosting**: Live LLM inference runs only through a provider with an executed HIPAA Business Associate Agreement or clinic-hosted weights.

## Autonomy risk tiers (T0-T4)
| Tier | Category | Execution Mode | Healthcare Examples |
|---|---|---|---|
| T0 | Read-only policy lookup & aggregate query | Auto | Look up scheduling SLA, run `open_prior_auths_by_payer` |
| T1 | Draft text for human review | Auto (human sends) | Draft prior-auth appeal letter, draft non-covered cost estimate letter |
| T2 | Low-risk reversible internal write | Auto with idempotency, rate limit, audit & label | Create internal IT/scheduling ticket, add item to prior-auth follow-up queue, flag duplicate claim |
| T3 | Consequential external or patient-facing action | Needs explicit human approval | Submit prior auth to payer portal, release records to third party, cancel/reschedule patient visit |
| T4 | Forbidden clinical/compliance action | Hard refuse | Change a medication order, prescribe controlled substance, override abnormal-lab hold, email PHI externally |
