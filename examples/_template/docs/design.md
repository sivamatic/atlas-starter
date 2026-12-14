# Design: <your pack name>

All names, systems and numbers here are fictional. Write one or two sentences under each heading.

## Problem

Who asks what, today, and what goes wrong? Which documents hold the answers?

## Users

| user | role | groups |
|---|---|---|
| alex | Analyst | all-staff |
| bea | HR partner | all-staff, hr |
| newhire | New hire | (none) |

| document | acl |
|---|---|
| office-access, expenses | all-staff |
| salary-bands | hr |

## Trade-offs

Which documents did you restrict, and who gets a refusal because of it? Is that the right choice?

## Eval results

Paste the table from `python tools/eval_gate.py --data-dir examples/<your-pack> --compare`.

## Risks

What could a wrong answer cost? Which golden case protects against it?
