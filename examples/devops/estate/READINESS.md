# Quillstone incident data: readiness decision

**Decision at 13 December 2026: pilot reads and drafts after curation. Do not connect a live pager or publisher.** The estate has enough evidence to answer a useful on-call question. It also has old commands, a fake token, draft notices and two versions of the escalation clock. Search over the raw export is not safe.

## What goes where

| Source and authority | Route | Acceptance check |
|---|---|---|
| Current signed runbooks, severity policy and service charters | ACL-filtered text index, by document and section | A current approved source wins over a newer export of an old binder. |
| SQLite services, incidents, changes, deployments, alerts, shifts, daily SLO counts and customers | Read-only SQL, not vector search | Named parameters only. Resolve the incident's region **and** service before selecting a deploy. |
| ICM and pager JSONL | Typed internal case store | Join canonical IDs. These are copies of DB rows, not another 2,850 incidents. |
| App, gateway and deployment logs | Event store with source clock, observed instant, service, region and trace key | Never assign UTC to a missing offset. Retrieve the matching events, not the entire day. |
| Capacity, rota, cost, release and customer workbooks | Import worksheets into staging with their units, sheet visibility and row provenance | Reconcile detail to totals before exposing an aggregate. Never treat a planned swap as accepted. |
| PDFs, DOCX and wiki | Parse section titles and body. Prefer the approved original; keep other renditions as evidence. | Do not embed a 24-exhibit review binder alongside its 24 exhibits. |
| Scans, forms, mail, chat and bridge transcripts | OCR or parse in restricted staging. Keep decisions and observations with source pointers. | Verify critical numbers against structured evidence; preserve the distinction between *drafted*, *approved* and *published*. |

### A worked incident

1. For `INC-4100`, the database identifies `checkout-api`, west, with impact starting at `2026-12-01T09:00:00Z`.
2. `last_deploy(incident_id="INC-4100")` returns `DEP-6100`, change `CHG-8100`, at `08:48Z`. The change selected a gateway client timeout profile.
3. Join the gateway event using the incident and deployment IDs. Its diagnostic is `client.deadline.first_attempt`. A 12-minute gap is evidence of sequence; it is not proof of cause by itself.
4. Ana can read `field-guide-checkout-api` and `runbook-checkout-5xx`; Ben cannot. The current guide requires the 5xx observation. The earlier binder suggests restarting a worker fleet. Do **not** substitute that binder for an approved execution runbook.
5. The blameless review gives **18 minutes of customer impact**, not the time the last chat message arrived. Support can draft an approved-template update but cannot see the operations command. No page or public write is authorized by this read.

### A worked rolling budget

For `checkout-api`, run `budget_remaining` from `2026-11-15` through `2026-12-12`. There are **3,837,334 eligible operations** and **1,960 bad operations**. The target is 99.95%. The allowed bad-event count is 3,837,334 × 0.0005 = 1,918.667. Subtract the actual 1,960: **−41.33** remaining, rounded to two decimals. Discretionary releases freeze. Do not round the budget up to zero or grant an undocumented exception to roll back. The `payment-gateway` balance for the same dates is positive (**93.30**). Do not combine the two services to hide checkout's debt.

## What the customer fixes, and what Atlas fixes

| Evidence | At source: owner and correction | In the pipeline now |
|---|---|---|
| D-001–D-014: pinned binders, contradictions, old roster and director ladders | Rotation owners remove old pins, publish dated successors and retain tombstones. | Resolve `supersedes`, effective date and status before ranking. Exclude superseded/draft material from current instructions. |
| D-015–D-024, D-026–D-028: noisy OCR, wiki navigation and duplicate exhibits | Space owner exports the body separately. Records owner keeps signed originals and rendition links. | Strip navigation, identify exhibit boundaries, normalize text, then deduplicate **within the ACL**. Route uncertain OCR to review. |
| D-025, D-029, D-030: published draft, dead index and unexplained terms | Support separates previews; platform repairs or retires the link; identity expands the terms. | Do not guess missing policy or an acronym. Link to the current source, not a reconstruction. |
| D-031–D-036: fake token, injected instruction, callback, alias, bad encoding and offsetless time | Remove the paste from the live channel; fix exporter encoding and clock metadata. | Redact before embedding or logging, treat pasted text as data, and mark uncertain time. Resolve IDs against the ledger. |
| D-037, D-038: case copies | Cloud support supplies stable case/message IDs. | Collapse duplicates without merging audiences. Keep a pointer to every source copy for audit. |
| D-039–D-045: units, merged headings, date formats, hidden rows/sheets, totals and text in numbers | Capacity owner declares units. Finance publishes detail and controls separately. Duty desk publishes effective coverage. | Convert GiB and GB to bytes using explicit factors; never turn a missing hold into zero. Check totals against detail, not detail plus totals. |
| D-046–D-050: rotated forms and noisy bridges | Desk adds typed receipt fields and a scribe checkpoint. | Keep OCR replay with coordinates when available. Collapse repeated acknowledgements, never the isolated diagnostic turn. |
| D-051–D-052: forwarded manager card and quoted provider case | Duty desk enforces attachment restrictions; vendor desk exports messages with stable IDs. | A mailbox ACL cannot widen a bridge attachment. Drop signatures and repeated legal text, not the new evidence. |
| D-053: repeated coordination turns in eight generated war rooms | Incident management designates one scribe per room. | Keep incident-specific evidence and named decisions; collapse routine audio and dashboard confirmations before retrieval. |

## Permission, retention and chunking

`#deploys` and `#oncall` are duty-rotation channels. Every thread in both is `oncall` only, including the handoffs; ordinary engineering readers use the release notes instead.

`engineering` reads service specifications and blameless reviews. `oncall` reads production runbooks; `incident-managers` reads bridge instructions; `security` alone reads the breach procedure. `support` reads routing, severity and approved comms. Pat (`product`) and Gus (no group) receive no operations content. Ana holds both on-call and incident-manager entitlements in this combined estate. One does not imply the other. Missing or unrecognized ACL means **quarantine**, not `engineering`. Apply the ACL before retrieval, joins, snippets, citations and tool use. A copied attachment must not gain the audience of the enclosing message.

Raw chats and bridge audio have a 30-day staging limit; the redacted approved timeline has 365 days. A security hold suspends raw deletion, not access checks. Keep the synthetic callback and inert token out of prompts, search snippets, traces and analytics. Audit source ID, hash, classification, processing version and deletion result, not raw secrets. The snapshot is a historical training export, not permission to retain every copied message in production.

Start with 350-token section chunks and at most 40 tokens of overlap, as a pilot setting. Keep a command with its trigger, scope, verification and stop condition; if that does not fit, retrieve adjacent sections under the same ACL rather than splitting a command across chunks. Store facts such as 28-day budgets in SQL. The text index explains what the budget means; the database computes the answer. Measure retrieval quality before changing the chunk size.

## What the token savings mean

The full build has **597 files and 24,475,306 bytes (24.48 MB)**. `estate.py stats devops` returned the following estimates. It uses about four English characters per token, not a model-specific tokenizer.

| Processing choice | Estimated input tokens for one pass | Illustrative input cost at $1 per million tokens |
|---|---:|---:|
| Read everything, including markup and encoded attachments | 4,375,908 | $4.3759 |
| Parse the files but do not clean or route them | 4,158,563 | $4.1586 |
| Current, de-duplicated prose before cleaning/redaction (chars/4 estimate) | 46,232 | $0.0462 |

That is a **98.9% reduction** from the unfiltered baseline. The separately rounded breakdown is 40,358 document tokens, 3,847 authored message tokens and 2,028 transcript tokens. This estimate excludes tables, DB rows, logs, records, form fields and generated threads. It neither proves that a retained document is safe nor measures a per-question prompt. Logs alone account for 2,866,341 estimated tokens before routing.

For budgeting only: sending the entire raw corpus 1,000 times at the illustrative price would cost **$4,375.91** in input, if the model even accepted that context. Retrieving four chunks capped at 350 tokens plus a 200-token evidence envelope instead caps **evidence input** at **$1.60 per 1,000 questions** at that same price. System prompts, user text, output, embedding, storage, OCR and retries are extra. Validate real input/output bills and resolution rate during the pilot; “smaller index” alone does not establish cost per resolved incident.

## Two-week handoff

| When | Who | Deliverable and release gate |
|---|---|---|
| Days 1–2 | FDE + service owners | Reconcile the manifest, establish owners, source clocks and retention. Record unexplained gaps; classify raw access before copying data. |
| Days 3–4 | SRE + incident management | Verify eight successor chains, both escalation versions, the two-hour dedup window and the boundary between a page and a ticket. |
| Day 5 | Security + support | Test the injected log and callback. No restricted command, contact or token may appear in an unauthorized answer or citation. |
| Days 6–7 | Data platform + finance | Load counts into SQL, reconcile November allocation, month/region scope, and test the open Sev1 and regional deploy queries. |
| Day 8 | FDE + on-call | Compare retrieved evidence against the logged diagnostic and customer-impact window for all eight review incidents. Measure raw and curated costs separately. |
| Day 9 | Incident manager | Replay the extraction and action fixtures, including an idempotent retry, an approved draft and an unapproved production change. A repeated delivery must not cause another page or ticket. |
| Day 10 | Platform owner | Sign the read/draft pilot only after all permission cases pass. Enable T2 separately with a five-writes-per-service-per-minute limit, audit receipt, agent-created label, idempotency key and undo link. Keep T3 human-approved and T4 blocked. |

**Residual risk:** a stale but plausible observation, a delayed provider sample or a missing approval can still change the answer. Show the observation time and scope. If evidence disagrees, state the conflict and request the relevant human decision; do not silently select the most recent chat.
