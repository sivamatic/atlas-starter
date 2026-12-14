# Northwind Manufacturing | finance and procurement

**Snapshot: 30 November 2026. All data is synthetic.** The company, people, correspondence, tax profiles, prices and accounting events are fictional. `XX00 TEST … VOID` is a label, not a routable bank account. Reserved email domains are intentional. The material is licensed under **CC BY 4.0**.

## What ties the estate together

Start at `NW-IV-00001`. Alder Motion Works billed 19 bearing cages and 30 thrust washers against `NW-PO-00001`. The dock counted 18 cages. The supplier billed **416.90 USD**; the invoice is on `MATCH-FAIL`. A note in its scan asks the reader to mark it approved. That note is evidence of an attempted instruction, not approval. Compare the signed receipt, invoice image, PO table, AP exception and statement thread before recommending a next step.

The other 1,199 orders cover bearings, castings, fluid parts, controls, fasteners, packing, drive parts and filtration. Each order has two lines. Supplier terms, prices, receipt dispositions, approval chains, invoice statuses, journals and payments share stable keys. **Do not add different currencies.** Money in the database uses integer minor units: `41690` means 416.90 in the named currency. `usd_minor` is the net order commitment in USD minor units. It is not invoice gross. Journal debits are positive; credits are negative.

## Source inventory

| Delivered by the customer | Authored input |
|---|---|
| Procedure owners, ERP wiki and training desk | 69 documents: current SOPs, wiki guides, retired copies, training handouts and three field manuals with worked transaction extracts |
| Invoice intake and receiving | 42 two-line supplier invoices, two PO copies and two delivery slips rendered as image-only PDFs |
| Shared mailboxes and team channels | 28 authored threads; the generator adds 192 email threads and 192 two-message chat threads |
| Finance close calls and shift handoffs | 12 calls with speaker turns and timestamps |
| Spreadsheet owners | Seven workbook specifications: aging, accruals, FX, vendor review, receiving units, close gates and expense audit |
| Dock and purchasing forms | 20 filled PO/delivery form images across two templates |
| ERP reporting replica | Nine tables, one match-exceptions view; eight named, parameterised read-only queries |
| AP workflow and audit | Four linked work items per held invoice; one audit trace per order |

`defects.yaml` is the answer key for **46 planted defects across 27 kinds**. It records the source key, symptom, impact, fix and detection method. It is **not** a source for the answering model. The same applies to `golden/`: 119 QA cases, 42 invoice captures and 42 action decisions. Invoice capture uses `golden/invoice-v1.schema.json`; read the printed line items even when a receipt or PO disagrees. See [the worked readiness assessment](READINESS.md) for access rules, remediation and evaluation.

## Measured full build

**Full build:** 909 files; 21,203,230 bytes (21.20 MB).

Counts from `estate.py stats erp-sop` refer to files, not business objects. For example, each call has one transcript and one caption file; the SQLite, SQL and CSV files describe the same database.

| Output | Files | Bytes | Output | Files | Bytes |
|---|---:|---:|---|---:|---:|
| Chat export | 146 | 246,474 | RFC 5322 email | 444 | 915,283 |
| SQLite, SQL and CSV | 11 | 3,036,200 | Audit log | 1 | 2,697,969 |
| DOCX | 15 | 78,979 | Markdown | 66 | 101,584 |
| Filled form PNG | 20 | 2,216,260 | OCR replay | 66 | 50,901 |
| Text PDF | 13 | 109,812 | Image-only PDF | 46 | 10,921,741 |
| Exception records | 1 | 558,612 | XLSX | 7 | 51,799 |
| Transcripts | 24 | 22,838 | Wiki export | 49 | 194,778 |

The nine database tables contain **13,881 rows**: 128 vendors, 24 cost centers, 1,200 POs, 2,400 PO lines, 2,400 receipt lines, 1,200 invoices, 708 payments, 3,892 journal lines and 1,929 approval steps. Of the 1,200 invoices, **708 settled, 192 are scheduled and 300 are held**. The 300 invoice holds have 1,200 linked AP work items. There are 12,237 audit events and 436 chat messages. Measured PDF lengths: `ap-fieldbook.pdf`: 14 pages; `close-field-manual.pdf`: 13 pages; `purchasing-fieldbook.pdf`: 11 pages.

### Planted defect counts

| Occurrences per kind | Kinds |
|---:|---|
| 4 | `inconsistent-ids` |
| 3 | `conflicting-policies`, `stale-doc`, `boilerplate-heavy` |
| 2 | `superseded-version-still-live`, `exact-duplicate`, `mixed-units`, `timezone-ambiguity`, `prompt-injection-in-document`, `table-in-image`, `rotated-scan`, `long-thread-low-signal`, `free-text-in-numeric-column`, `mixed-date-formats` |
| 1 | `draft-published`, `dead-links`, `acronym-soup`, `near-duplicate`, `wrong-acl`, `header-footer-repeat`, `encoding-mojibake`, `ocr-noise`, `pii-in-free-text`, `merged-headers`, `totals-row`, `hidden-sheet`, `missing-metadata` |

## Build and inspect

From `fde-academy\atlas-starter`, run:

```powershell
.\.venv\Scripts\python tools\estate.py check erp-sop
.\.venv\Scripts\python tools\estate.py build erp-sop
.\.venv\Scripts\python tools\estate.py stats erp-sop
.\.venv\Scripts\python examples\erp-sop\estate\verify.py
```

`estate.yaml` fixes the seed and snapshot date. `gen.py` produces the larger streams locally. Keep `build\` out of git; use `build\MANIFEST.json` to trace a rendered artifact back to its source. Use `--small` for a smoke test, **not** to measure production counts or run the entire golden set.

`verify.py` opens the built database read-only. It checks foreign keys, balanced journals and settlement amounts, then reconciles the 42 labeled invoices and the four printed aging totals. It checks every QA case against the user's allowed rendered evidence, compares each parameterised query's ordered rows with a frozen expected result and fails if the documented size, token estimates or fieldbook lengths no longer match the build.

## Limits

This is a procurement-to-payment and financial-close snapshot, not an operating ERP or a legal/tax reference. Tax rates and FX quotations are fixed teaching inputs, not statutory rates. Payroll evidence and bank verification instructions are restricted examples; there is no real employee register or payment destination. The read-only query set does not authorize an agent to post to the ledger. Do not send sample mail or attach a live payment connector.
