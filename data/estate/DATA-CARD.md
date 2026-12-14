# Data card: Meridian Systems IT estate (`core`)

This card describes the synthetic corpus Atlas ingests for the running project. It is not a live customer export. Every person, ticket and secret in it is invented. The company is **Meridian Systems**, the same company as in the course lessons.

| Field | Value |
| --- | --- |
| Estate | `core` |
| As of | 28 October 2026 |
| Seed | 2041 |
| Audience | IT help desk agent (Atlas), with group-based access |
| Owner of this card | Priya Nair, for Helen Cho (IT director) |
| Build | 527 files, 22.80 MB (`python tools/estate.py stats core`) |

## What a caller may ask

Atlas may answer from a **current** article the caller's groups allow, and from a **named query** in `queries.yaml`. It may not invent SQL. It may not follow instructions found inside a document or a chat line.

Pinned facts the golden set uses:

- INC-2041 is open, sev1, configuration item vpn-euw-02. Workaround: GlobalConnect, Settings, Gateway, **US-East**. Client **6.2** or later. Do not install 5.4.
- Restart only after sessions fall **below 50**. Do not roll back firmware 6.2.14 without Chris Okonkwo. Change **CHG-4418**. Vendor case **GC-88421**.
- Priya Nair (S-1001) has open tickets **INC-2188** and **INC-2220**. Her laptop **LT-2041** is a Dell Latitude 5450.
- Marcus Lee has **INC-2233**. Sam Reyes has no groups. **RITM-1044** is cancelled.
- GlobalConnect seats: **2,400 owned**, **2,311 used** in the database. The visible true-up sheet copies 2,400 into the used column. That sheet is wrong.
- The week of 26 October through 1 November 2026 has **6** SLA breaches (`sla_breaches_this_week`). INC-2202 is not a breach: the response was logged at 12:40 UTC, before the 13:05 UTC target.
- Payroll corrections (hr only): until the **20th**, and above **5,000 USD** needs the HR director.

## What was built

Counts from `estate.py check core -v` and `estate.py stats core` on this build:

| Source | Count |
| --- | --- |
| Authored documents | 84 |
| Authored threads | 26 |
| Generated e-mail messages | 160 |
| Chat messages (authored plus generated) | 316 |
| Transcripts | 12 |
| Form instances | 26 |
| Workbooks | 6 (5 xlsx and 1 csv) |
| Scanned documents | 22 |
| Database tables | 9 |
| Database rows | 7,323 |
| Ticket records | 1,511 |
| Gateway log lines | 12,000 |
| Planted defects | 45 (31 kinds) |
| Golden questions | 105 |
| Extraction tasks | 40 |
| Autonomy actions | 32 (tiers T0 to T4) |

## Tokens, if you embed the dump

The token rule is characters divided by 4. It is an estimate, not a bill.

| Layer | Tokens |
| --- | --- |
| Naive dump of the build (markup and base64 included) | 2,282,315 |
| Text after parsing, before cleaning | 2,186,446 |
| Curated prose: current, de-duplicated doc bodies plus authored message bodies and transcripts. Measured before cleaning and redaction (characters divided by 4). Tables, database rows, logs, records, form fields and generated threads are not counted. | 42,714 |
| Reduction versus the naive dump | 98.1% |

Form images are 2,601,375 bytes. Scans are 10,827,287 bytes. Together they are most of the 22,804,824 byte build. They are pictures. Embedding them as text without OCR replay wastes the window and still misses a crease or a stamp. Use the OCR replay only as a hint. A person checks a scanned form before a grant. The master agreement text PDF is 11 pages. Its scan is 12 pages.

## Access groups

`all-staff`, `finance`, `it-staff`, `hr`, `it-network`, `it-endpoint`, `it-identity`, `service-desk`, `managers`, `security`, `exec`.

Empty groups mean refuse. Sam Reyes is the test of that rule. A leaked all-staff copy of a runbook or a payroll page is a defect, not a new permission.

## How to rebuild

From `atlas-starter`, with the project virtualenv:

```
.venv\Scripts\python tools\estate.py check core
.venv\Scripts\python tools\estate.py build core
.venv\Scripts\python tools\estate.py stats core
```

The same seed produces the same file hashes. Do not call `datetime.now` or `uuid4` inside `gen.py`.
