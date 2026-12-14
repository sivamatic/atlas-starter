# Rubric map: which test proves which rubric line

Each project in the course has a **rubric**: a list of lines with points. A line marked **auto** is proven by a
test in this repo. A line marked **Mentor** needs a person to read your work (a note, a demo, a dry run).

Run one line's test exactly as written in the "Proven by" column, for example
`pytest tests/test_week0.py -k "budget or kill_switch"`. To see every milestone at once, run
`python tools/progress.py`.

## u0-p Project: Hello Atlas

| Rubric line | Pts | By | Proven by |
|---|---|---|---|
| Health and readiness endpoints behave as specified | 15 | auto | `tests/test_week0.py -k "readiness or health or ready"` |
| Every model call goes through the adapter; no vendor SDK imported outside it | 20 | auto | `tests/test_week0.py::test_no_vendor_sdk_outside_adapter` |
| Replay mode passes with zero keys and zero network | 20 | auto | `tests/test_week0.py -k "replay or record"` |
| Budget guardrail tests: cap, ceiling and kill switch | 15 | auto | `tests/test_week0.py -k "budget or kill_switch"` |
| Budget alert verified, with evidence | 15 | Mentor | a screenshot of the alert in your provider's console |
| Provider choice note: clear, honest and dated | 15 | Mentor | your note |

## u2-p Project: Atlas v1

| Rubric line | Pts | By | Proven by |
|---|---|---|---|
| The agent loop is bounded: a looping model stops at the step limit | 10 | auto | `tests/test_agent.py::test_step_limit_stops_a_looping_model` |
| Bad tool arguments go back to the model; a provider outage returns an error, not a crash | 15 | auto | `tests/test_agent.py -k "malformed or outage"` |
| propose_ticket waits for a person's yes, and runs at most once per request | 10 | auto | `tests/test_agent.py -k "propose or declined or approval or gate"` |
| Autonomy policy: T2 runs once per key, is rate-limited, audited, labelled and undoable; T3 waits; T4 and unknown actions are refused | 15 | auto | `pytest -m agent -k "policy or tier"` (all of `tests/test_policy.py`) |
| The MCP server lists and calls its tools | 10 | auto | `tests/test_agent.py -k mcp` |
| Your test suite passes in replay mode (no live model calls) | 10 | auto | `pytest -m agent` |
| Design note: the choice follows from the measured steps, tokens and cost | 10 | Mentor | your design note |
| Autonomy policy table: every T2 and T3 action justified (undo, blast radius, who approves), with production-bar evidence | 10 | Mentor | your `policy.yaml` and its notes |
| Tool design: clear names, schemas and error messages (pod peer review) | 10 | Mentor | pod peer review |

## u3-p Project: Atlas retrieval

| Rubric line | Pts | By | Proven by |
|---|---|---|---|
| atlas-starter: pytest -m week3 passes | 20 | auto | `pytest -m week3` |
| Hybrid search: RRF merges both lists, and exact codes like INC-2041 are found | 15 | auto | `tests/test_week3.py -k "rrf or keyword"` |
| No restricted leakage: permissions are applied inside the search | 20 | auto | `tests/test_week3.py -k "sees or filtering or groups"` |
| Answers cite real sources or refuse | 15 | auto | `tests/test_week3.py -k "citations or refused"` |
| Retrieval check: recall@5 and MRR measured, one failure explained | 15 | Mentor | your retrieval note (the numbers come from `tools/eval_gate.py`) |
| Chunking choices explained with failure examples | 15 | Mentor | your note |

## u3-p2 Project: Atlas ingest, from a messy estate to AI-ready data

| Rubric line | Pts | By | Proven by |
|---|---|---|---|
| atlas-starter: pytest -m ingest passes | 20 | auto | `pytest -m ingest` |
| Cleaning: exact and near duplicates removed, superseded versions dropped, conflicts flagged (not silently resolved) | 15 | auto | `tests/test_ingest.py -k "duplicate or version or conflict"` |
| Routing and access: tables go to the read-only SQL store behind named queries; every chunk has an ACL; no ACL means not indexed | 15 | auto | `tests/test_ingest.py -k "route or acl or query"` |
| Protection: PII redacted and injected instructions quarantined before indexing | 10 | auto | `tests/test_ingest.py -k "pii or injection"` |
| Ingest report: chunks within the token budget; tokens raw vs curated and defects found vs defects.yaml are reported | 10 | auto | `tests/test_ingest.py -k "report or chunk"` |
| Data Readiness Assessment for your pod's estate | 15 | Mentor | your assessment, in the shape of `data/estate/READINESS.md` |
| Token economics from your own ingest report, one defect the pipeline can't fix, production-bar evidence | 15 | Mentor | your `ingest-report.md` and note |

The ingest tests run on `tests/fixtures/estate-mini`, a tiny estate whose raw files are committed under `prebuilt/`,
so they need no build step, no OCR engine and no network.

## u4-p Project: Atlas evals and guardrails

| Rubric line | Pts | By | Proven by |
|---|---|---|---|
| pytest -m week4 passes | 20 | auto | `pytest -m week4` |
| The golden set passes the gate with zero permission leaks | 15 | auto | `tests/test_week4.py::test_golden_set_passes_the_gate_with_no_leaks` |
| The gate fails below a threshold and writes a report | 15 | auto | `tests/test_week4.py::test_eval_gate_cli_writes_a_report_and_fails_below_threshold` |
| Reranking never shows an article the user can't read | 10 | auto | `tests/test_week4.py::test_reranking_never_shows_an_article_the_user_cannot_read` |
| CI gate fails on an injected regression (demo pull request) | 10 | auto | `tests/test_rubric.py -k "regression or regressed or ci_runs"` locally, then your CI run on the demo pull request |
| 30+ golden cases, with realistic adversarial ones from your pod pack | 15 | Mentor | the count is checked by `python tools/new_example.py --check data --min-golden 30` (Atlas's own `data/golden.json` starts with 22 cases; use `--check <pack> --min-golden 30` if you grew your pack's set instead); realism needs a person |
| Threat model maps risks to controls and tests | 15 | Mentor | your threat model |

The thresholds file is `evals.thresholds.json` in the repo root.

## u5-p Project: Ship Atlas

| Rubric line | Pts | By | Proven by |
|---|---|---|---|
| atlas-starter: pytest -m week5 passes | 20 | auto | `pytest -m week5` |
| Duplicate or racing approvals create exactly one ticket | 15 | auto | `tests/test_week5.py -k "double_click or racing"` |
| Only the requester can approve; the API checks permissions | 10 | auto | `tests/test_week5.py -k "requester or permissions"` |
| Container and Kubernetes files: non-root, health check, probes on real routes | 15 | auto | `pytest -m deploy` |
| CI is green on main, and tools/scan_data.py finds no keys or real data | 10 | auto | `tests/test_tools.py::test_this_repo_has_no_real_looking_data` and `tests/test_rubric.py::test_ci_runs_milestones_the_eval_gate_and_the_data_scan`, then your CI run on main |
| Runbook is clear and was used in a dry run | 15 | Mentor | your runbook and dry-run notes |
| Deployment ADR: trade-offs, cost and failure modes | 15 | Mentor | your ADR |

## u6-p Project: Operate Atlas

| Rubric line | Pts | By | Proven by |
|---|---|---|---|
| pytest -m week6 passes | 20 | auto | `pytest -m week6` |
| Every request produces a complete trace with cost attributes | 15 | auto | `tests/test_week6.py::test_spans_carry_the_attributes_on_call_needs` |
| Question and answer text never reach a span by default | 15 | auto | `tests/test_week6.py::test_question_and_answer_text_never_reach_a_span_by_default` |
| A tool call is a child span of its request | 10 | auto | `tests/test_week6.py::test_a_tool_call_is_a_child_of_the_request` |
| The metrics endpoint counts real requests | 10 | auto | `tests/test_week6.py::test_metrics_endpoint_counts_real_requests` |
| Mock incident: the cause was found from traces and metrics | 15 | Mentor | your incident notes |
| Cost report: cost per resolved ticket, with its sources | 15 | Mentor | your cost report |

## u8-p Capstone: Atlas in production

| Rubric line | Pts | By | Proven by |
|---|---|---|---|
| Full test suite (pytest) and eval gate pass on main | 20 | auto | `pytest -m "not stretch and not speech"`, then `python tools/eval_gate.py` (or `python tools/progress.py` for both). Stretch and speech are optional, so they are left out |
| Your pod pack passes the eval gate | 15 | auto | `pytest -m pack` |
| Ingest still passes: messy data in, AI-ready data out | 5 | auto | `pytest -m ingest` |
| Security: no permission leaks; no write without approval | 15 | auto | `pytest -m "week3 or agent"` |
| Failures are contained: provider outage, kill switch, step limit | 15 | auto | `pytest -m "week0 or agent"` |
| Demo: clear story, the live failure contained, trade-offs explained | 15 | Mentor | the live demo |
| README and readiness review: every check has an owner and evidence | 15 | Mentor | your README and review |

## Not graded, but tested

| Feature | Proven by |
|---|---|
| Your own task with structured output (`POST /v1/task`) | `pytest -m task` |
| Stop on a repeated tool call, with a hand-off note | `pytest -m stretch` |
| Speech-to-text word error rate | `pytest -m speech` |
