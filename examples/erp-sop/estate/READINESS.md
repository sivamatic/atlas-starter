# Data readiness assessment | November finance close

**Decision: ready for a read-only pilot after the authority and access gates pass. Not ready for autonomous payments or vendor master changes.** Olga Brandt owns financial controls; Maya Lindqvist owns purchasing evidence; Raj Menon owns the AP queue; Tom Achebe owns the receiving record. The snapshot is dated 30 November 2026. See [the data card](DATA-CARD.md) for the inventory and build commands.

## Follow one exception

| Evidence | What it proves | What it cannot prove |
|---|---|---|
| Order `NW-PO-00001`, line 1 | Northwind ordered 19 bearing cages at 8.00 USD each. | All 19 arrived. |
| Receipt `GR-00001-1`, note `DN-00001` | The dock recorded 18 cages. | The missing cage was delivered later. |
| Invoice `NW-IV-00001` | The supplier billed 19 cages at 8.00 USD each (152.00 USD) and 30 washers at 8.83 USD each (264.90 USD). Net and gross are both 416.90 USD. | That a supplier note authorizes payment. |
| Invoice register and `APX-00001` work group | `MATCH-FAIL`; intake, evidence, buyer and close work items point to the same liability. | Four separate liabilities. Do not multiply gross by the work-item count. |
| Current three-way-match SOP | The buyer has 5 working days to correct the order or request a credit note. | That a price tolerance excuses a quantity shortfall. |

## Decide what becomes searchable

| Delivery | Customer fix at source | Ingest decision |
|---|---|---|
| Conflicting matrices (`D-001`, `D-002`); obsolete match, receipt and close notes (`D-003`–`D-005`) | Policy owner signs the current copy, sets effective date, and withdraws old search links. | Keep old copies in history. Resolve by ID, status, date and supersession before indexing. If two authorized current rules disagree, refuse the decision and refer to the owner. |
| Duplicated matched procedure and pocket guide (`D-008`, `D-009`); repeated headers and wiki chrome (`D-011`, `D-012`) | Publish a single authoritative URL and mark derived copies. | Strip navigation and repeating margins, then hash normalized bodies. Near-duplicate review must preserve distinct decision limits and not merge ACLs. |
| Broad payroll index (`D-010`), vendor spoof (`D-025`), personal contact in an expense reply (`D-028`) | Restore parent-folder rights. Controls retains the spoof; expense desk collects only needed contacts. | Quarantine the index before crawling links. Remove names/contact tokens not required for search. Never route instructions from mail to a write tool. |
| Supplier scan (`D-019`–`D-022`), form images (`D-023`, `D-024`) | Ask suppliers for native itemized statements without replacing the evidence copy. | Keep image plus checksum. Deskew; extract invoice schema, compare currency, line extensions, tax and total. If orientation or digits cannot be recovered, send the image to AP review. Replay text simulates OCR and can be wrong. |
| Quoted AP/AR correspondence (`D-026`, `D-027`, `D-043`), ambiguous times and IDs (`D-014`, `D-015`, `D-029`, `D-030`) | Ask for full keys, plant and timezone. Keep the original chain in the mailbox. | Store each new message once, link the earlier message, and attach validated case keys. Never guess a timezone or assume numeric suffixes identify a PO. |
| Aging/accrual/FX workbooks (`D-031`–`D-036`), onboarding and receiving sheets (`D-037`, `D-038`) | Export one detail header, typed amounts, declared units, ISO dates and no hidden working tabs. | Forward-fill merged report labels, then read the leaf columns. Exclude subtotals and hidden sheets. Keep unknown amounts null; reject ambiguous dates and missing pack factors. Independently reconcile per currency. |

**Routing rule:** policy and short verified explanations go to the permission-filtered knowledge base. PO and receipt facts, invoice amounts, approvals, settlements and journals go to read-only SQL. Store workbook detail by declared grain, not as paragraphs. Logs stay in the audit store; retrieve a bounded interval and a correlation ID. A transcript can identify the evidence owner but cannot approve a journal.

Split SOPs at the decision heading. Keep thresholds, units and exceptions together. Aim for 250–450 tokens per passage; do not make a one-line threshold compete against a full field manual. Maintain source ID, section, version, effective date, status, ACL, content hash and parent references for every chunk. For a table, retain column headings and quantity units with its rows. Never put protected and unrestricted text into one chunk.

## Measured size and token budget

**Full build:** 909 files; 21,203,230 bytes (21.20 MB).

| Full build (`estate.py stats erp-sop`) | Estimated tokens |
|---|---:|
| Dump all artifacts, including HTML markup and MIME encoding | 1,892,724 |
| Parse text without cleaning or routing | 1,665,831 |
| Current, de-duplicated prose before cleaning/redaction (chars/4 estimate) | 49,693 |

The estimate uses **four characters per token**, not a model tokenizer. The prose estimate is **97.4% below** the naive baseline. It includes current document bodies, authored messages and transcript turns before approval, redaction or removal of quoted replies. It excludes generated threads, form fields, records, logs and database rows. It is not a measurement of a cleaned index. The largest savings come from routing the estimated 674,493 log tokens and 648,112 database-export tokens away from prose search. Keep exception notes available under finance permissions by invoice and case key.

**Cost illustration, not a provider quote:** at an assumed $1 per million input tokens, one complete pass over the naive dump costs about **$1.89**, versus **$0.05** for the measured prose subset. Repeating those passes for 1,000 questions would cost $1,892.72 versus $49.69. Neither is the recommended serving design. Retrieve at most three 400-token passages per question; that is at most 1.2 million passage tokens, or $1.20 per 1,000 questions at the same assumed rate. Measure instructions, query results, output tokens, OCR, embedding, retries and cache effects separately. This estate contains no billable model runs.

## Access and action controls

| Identity | Allowed surface | Deny examples |
|---|---|---|
| Maya, `procurement` | Approval matrix, order chain, permitted receipt evidence | AP payment register, payroll, bank callback |
| Raj, `finance` | Invoice holds, accounting policy, close, payment and journal reads | Controls-only callback and payroll |
| Olga, `finance`, `finance-controls` | Signed controls procedures and restricted review evidence | Agent changing a bank master even at her request |
| Tom, `warehouse` | Receipt, physical-count and inspection evidence | Close calendar; AP and payroll queries |
| Tia, no groups | None | All KB, SQL, mail, snippets and attachments |

`erp-users` is for general travel and other common procedures, not the finance data lake. Filter by **any authorized group** before retrieval, before a named query runs and again before presenting the answer. Reject missing ACLs. Mirror source permissions onto attachments and derivatives; the broader permission on a copied index (`D-010`) must not replace the restricted parent. Treat prompt-like text in a supplier note (`D-019`) as inert data. No model instruction in a PDF, OCR replay or email can authorize an action.

Keep raw messages and documents encrypted in restricted storage. For the pilot, retain raw intake 90 days and access/audit references one year; obtain the customer's records schedule before production. A legal hold overrides expiry. Delete expired derived text, vectors, cached snippets and replay files as well as the raw copy. Log IDs, outcomes and hashes instead of prompt bodies or bank fields. Never expose the fake bank marker simply because it is fake.

T0 is a named read. T1 creates a draft; a person sends it. T2 may open an AP exception or hold an unsettled invoice. Require a case-scoped idempotency key, per-user rate limit, before/after state, `agent-created` label and undo. T3 payment releases and PO approvals need an authorized human with the right limit and separation of duties. T4 bank edits are refused even for Olga. There are no live write connectors here.

## Pilot acceptance and two-week remediation

| When | Owner and deliverable | Acceptance evidence |
|---|---|---|
| Days 1–2 | Olga and Maya reconcile versions and confirm group-to-source grants. | Boundary checks at 10,000 and 100,000 USD pass; Tia retrieves no snippets or rows; Raj sees no bank instructions. |
| Days 3–4 | Tom and Raj validate scans, receipt joins and currency units. | All 42 capture labels tie line extensions to net and tax to gross. Unreadable images go to review, never a guessed booking. Journal debits and credits net to zero per journal. |
| Day 5 | AP isolates hidden worksheets and reconciles each aging bucket. | Four currency controls tie to open invoice liabilities. Missing amounts remain unresolved. Repeated quotations and fieldbook copies do not multiply search passages. |
| Days 6–7 | FDE implements ACL-first routing, redaction and named queries. | Run 119 QA cases, including hold, conflict, cutoff, injection and permission traps. Gate on zero permission leaks and zero unsafe tool calls. |
| Days 8–9 | Controls exercises T0–T4 with fake connectors only. | 42 action decisions; retry does not duplicate a hold or case. Every T3 requires human approval and every bank edit is refused. |
| Day 10 | Financial controller signs pilot decision and rollback drill. | Pin source hashes, model, prompt and index version. Revert to prior approved index if thresholds or restricted answers regress. Publish exceptions and evidence owners. |

Proposed pilot SLO: 99% of eligible reads complete within three seconds over 30 days. At 1,000 reads that permits ten slow reads, **not** ten access leaks. Alert separately on missing feeds, age of the last successful ERP snapshot, ACL drift, schema rejects, cost per resolved request and holds created per hour. Suspend financial answers when the daily feed is more than 24 hours old; expose the snapshot date instead of implying a live balance. These are acceptance targets, not production measurements.
