# Design: incident (ICM) triage assistant

All names, services, queues and commands here are fictional ("Quillstone"). `icmctl` is a made-up tool.
This pack grows out of the `devops` example: the same company, seen from the incident management (ICM) desk.

## Problem

When an alert fires, the first person on the incident must set the severity, find the right queue and avoid
opening a duplicate, in the first ten minutes. The rules sit in four documents. Support needs some of them too,
but the Sev 1 bridge commands are for incident managers only, and security incidents never use the normal queues.

## Users

| user | role | groups |
|---|---|---|
| ana | SRE, incident manager on call | engineering, incident-managers |
| ben | Backend engineer | engineering |
| chloe | Security engineer | engineering, security |
| lee | Customer support lead | support |
| guest | Vendor contractor | (none) |

| document | acl |
|---|---|
| severity-matrix, routing-table | engineering, support |
| triage-checklist | engineering |
| customer-comms | support, incident-managers |
| sev1-bridge | incident-managers |
| security-incident | security |

## Trade-offs

- Support reads the severity matrix and the routing table, so a support lead can route a customer report
  without waiting for an engineer. Support does not read the triage checklist.
- The bridge commands are restricted. An engineer who asks for them gets a refusal, and the golden set checks
  that `icmctl` never appears in an answer for them (`must_not_contain`).

## Eval results

`python tools/eval_gate.py --data-dir examples/icm-triage --compare`, solved build, offline stub model:
15 cases (10 answerable, 5 refusals), recall_at_k 1.0, mrr 1.0, citation_precision 1.0, refusal_accuracy 1.0,
permission_leaks 0, overall 1.0, with rerank off and on.

## Risks

- A wrong severity pages the wrong people at 3 a.m., or pages nobody. Add a golden case for every severity rule.
- Queue names change when teams reorganise. The routing table needs an owner and an `updated:` date.
