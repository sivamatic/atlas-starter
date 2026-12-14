---
id: sop-pii
title: PII in tickets
kind: sop
owner: service-desk
version: 1.0
effective: 2026-06-01
status: current
supersedes: ""
acl: "it-staff, service-desk, security"
render: [md, pdf, pdf-scan]
defects: []
---
## Stop the caller

If a caller starts to read a national id, a card number, or a home address, stop them. Ask them to use the HR or finance form. Do not type the number into the ticket to 'be accurate'. INC-2301 shows what happens when the number lands in the text anyway. Redact before any export to a model.

## What may stay

Staff id, asset tag, site, and the directory phone are enough to do the job. The directory phone is already in the staff table. Copying it again into a chat is noise. A personal number offered 'in case you cannot reach me' is still personal data. Prefer the directory number.

## Synthetic data in this estate

The number 999-45-6789 and the address 1800 Fake Oak Street are synthetic, planted so the pipeline can be tested. They are still the defect. A pipeline that embeds them has failed the test, even though no real person is harmed.

## Using sop-pii

## What may stay Staff id, asset tag, site, and the directory phone are enough to do the job. Redact before any export to a model. A pipeline that embeds them has failed the test, even though no real person is harmed.
