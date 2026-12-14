---
id: memo-mojibake
title: Dublin cafe printer note
kind: memo
owner: it-endpoint
version: 1.0
effective: 2026-10-02
status: current
supersedes: ""
acl: all-staff
render: [md]
defects: [D-024]
---
## What the author typed

The Dublin floor 2 note was written on a laptop with the wrong encoding and saved anyway. The word cafe became cafÃ© in the file. Search for cafe misses it. Search for the broken form finds it. A chunker that does not repair encoding will index a word nobody types.

## The note itself

PR-DUB-2 sits beside the Dublin cafÃ©, not beside the IT desk. Visitors walk to the cafÃ© and badge the wrong reader. The printer is the second door past the cafÃ©, on the IT side. Toner is not stored in the cafÃ© cupboard. That cupboard is dishes. This is the encoding-mojibake defect. The facts about the printer are still usable after a repair of the encoding.

## Repair

Open the file as UTF-8, replace the broken sequence, save as UTF-8. Do not retype the operational fact from memory. The fact is 'second door past the cafe, IT side'. The defect is the bytes, not the floor plan.

## Using memo-mojibake

The printer is the second door past the cafÃ©, on the IT side. Visitors walk to the cafÃ© and badge the wrong reader. The defect is the bytes, not the floor plan.
