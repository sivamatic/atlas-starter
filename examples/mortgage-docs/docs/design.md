# Design: mortgage document extraction and audit assistant

All names, borrowers, numbers and companies here are fictional ("Harbor Lending"). No real loan files.

## Problem

Loan processors pull fields out of loan documents (loan estimates, pay stubs, appraisals) and send them to
underwriting. Quality control later audits how each field was extracted. Staff need the checklist and the
extraction rules fast. Underwriting rules, audit rules and fair lending procedures are each for one team only.

This pack pairs with the `doc-extract` task (`tasks/doc-extract/`): the task pulls the fields out of a document
as JSON, and this pack answers questions about the rules, with citations.

## Users

| user | role | groups |
|---|---|---|
| nina | Loan processor | loan-staff |
| omar | Underwriter | loan-staff, underwriting |
| iris | Quality control auditor | loan-staff, qc-audit |
| felix | Fair lending compliance officer | loan-staff, compliance |
| visitor | Broker partner | (none) |

| document | acl |
|---|---|
| document-checklist, extraction-guide | loan-staff |
| income-verification | underwriting |
| appraisal-review | underwriting, qc-audit |
| qc-audit | qc-audit |
| adverse-action | compliance |

## Trade-offs

- A low-confidence field is marked needs-review and a person confirms it. Atlas never fills it in.
- The audit trail records the source document, page, value, confidence and the person who confirmed it, so an
  auditor can replay any decision.

## Eval results

`python tools/eval_gate.py --data-dir examples/mortgage-docs --compare`, solved build, offline stub model:
15 cases (10 answerable, 5 refusals), every metric 1.0, permission_leaks 0, with rerank off and on.

## Risks

- A wrong ratio or deadline is a compliance finding. Each one has a golden case and a `must_not_contain` check
  for people who may not see it.
- Real loan files hold personal data. This pack is synthetic on purpose; never load real files into a lab.
