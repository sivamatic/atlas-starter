---
id: pol-retention
title: Retention schedule
kind: policy
owner: security
version: 1.5
effective: 2026-02-01
status: current
supersedes: ""
acl: "it-staff, security"
render: [md, pdf, pdf-scan]
defects: [D-015]
---
## How long

Tickets are kept 24 months. Gateway logs are kept 90 days. Chat exports used for an incident are kept with the incident record for 24 months and then deleted. Payroll correction records follow the HR schedule, not this page. This page does not restate the HR cutoff.

## Broken table

The PDF export of this schedule has a broken table. The source table below is missing a cell, so a extractor that trusts column counts will shift the log row into the ticket column. That is defect D-015. Read the prose, not only the table.

| Record | Keep | Store |
| --- | --- | --- |
| Tickets | 24 months | ticket database |
| Gateway logs | 90 days |
| Incident chat | 24 months | incident record |
| Badge photos | 30 days | badge system |

## What Atlas should do

Do not answer a retention question from the broken table alone. The prose says logs are 90 days and tickets are 24 months. If a table cell disagrees with that prose, the prose wins until the PDF is rebuilt. Rebuild the table with one cell per column before the next ingest.
