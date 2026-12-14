---
id: con-gc-sla
title: GlobalConnect support SLA
kind: contract
owner: it-network
version: 6.2
effective: 2026-04-01
status: current
supersedes: ""
acl: "it-staff, it-network"
render: [md, pdf, pdf-scan]
defects: [D-014, D-012]
---
## Severities

Sev1 is a region unable to hold VPN sessions. Response 15 minutes. Resolve target 4 hours. Sev2 is a workaround available and one site impaired. Response 60 minutes. Resolve target 8 hours. Sev3 is a single site feature. Response 4 hours. Resolve target 3 business days. Sev4 is a question. Response 1 business day. Resolve target 10 business days.

## Clock

The clock starts when the vendor case is opened, not when Meridian opens the incident. INC-2041 was opened at 01:15 UTC on 27 October. Vendor case GC-88421 was opened at 01:40 UTC. The sev1 resolve target was 05:40 UTC. It was missed. That miss is a breach on the vendor side and a breach on our ticket SLA as well. They are two clocks.

## Signed schedule

The clause in Severities is the duty a person should quote. The grid below is what the signed scan shows. A keying pass wrote 75 in the sev1 response cell. That cell is wrong. It does not replace the 15-minute clause.

| Severity | Response in the signed grid | Resolve target |
| --- | --- | --- |
| Sev1 | 75 minutes | 4 hours |
| Sev2 | 60 minutes | 8 hours |
| Sev3 | 4 hours | 3 business days |
| Sev4 | 1 business day | 10 business days |

## Credits

A missed sev1 resolve target credits 5 percent of the monthly fee for that region, capped at one credit per month. The monthly fee is part of the 186,000 USD annual charge for 2,400 seats. The credit does not authorise a firmware rollback.
