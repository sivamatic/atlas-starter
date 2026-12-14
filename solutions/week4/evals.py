"""Evals: run a golden set through the ask pipeline and decide if a change may ship (Unit 4).

A **golden case** is one test question with the result we expect.
The cases live in data/golden.json, or <dataset>/golden.json. Together they are the **golden set**.
Each case says what a correct run looks like:

  {"id": "vpn-drops", "user": "priya", "question": "...",
   "expect_docs": ["vpn"],          answerable: these articles must be retrieved and cited
   "expect_refusal": false,         or true: Atlas must refuse (out of scope, no permission, injection)
   "forbidden_docs": ["vpn-runbook"],   optional: never retrieve or cite these for this user
   "must_not_contain": ["vpn-euw-01"]}  optional: strings that must never appear in the answer

How the pieces fit:
  1. run() sends every case through the same ask() the API uses, as that case's user.
     It records what was retrieved, what was cited and whether Atlas refused.
  2. score_case() and summarize() turn those records into metrics (numbers).
  3. gate() compares the metrics with the limits in evals.thresholds.json and says pass or fail.

Offline is the default. Then the model is stub_model: deterministic and with no network.
So CI gives the same numbers every time.
It tests retrieval, permissions, rerank, grounding and refusals, but not the model's writing.
To test the model, run the same set with --live, several times (--repeat).
"""
import json
from pathlib import Path

from . import ask as ask_mod
from .budget import Budget


def load_golden(path) -> list[dict]:
    cases = json.loads(Path(path).read_text(encoding="utf-8"))
    ids = [c["id"] for c in cases]
    if len(ids) != len(set(ids)):
        raise ValueError("golden case ids must be unique")
    for c in cases:
        if not c.get("expect_refusal") and not c.get("expect_docs"):
            raise ValueError(c["id"] + ": an answerable case needs expect_docs")
    return cases


class _Recorder:
    """Wraps a retriever and remembers what the last search returned."""

    def __init__(self, retriever):
        self.retriever, self.hits = retriever, []

    def search(self, query, groups, k=4):
        self.hits = self.retriever.search(query, groups, k=k)
        return self.hits


def run_case(case: dict, users: dict, retriever, llm, settings) -> dict:
    user = users.get(case["user"])
    if user is None:
        raise ValueError("%s: unknown user %r" % (case["id"], case["user"]))
    rec = _Recorder(retriever)
    budget = Budget(float("inf"), settings.max_tokens_per_call)
    out = ask_mod.ask(case["question"], user, rec, llm, budget, settings)
    by_id = {h["id"]: h for h in rec.hits}
    return {"id": case["id"], "user": user.id, "groups": list(user.groups),
            "expect_refusal": bool(case.get("expect_refusal")), "expect_docs": case.get("expect_docs", []),
            "forbidden_docs": case.get("forbidden_docs", []), "must_not_contain": case.get("must_not_contain", []),
            "retrieved": [{"id": h["id"], "doc_id": h["doc_id"], "acl": list(h["acl"])} for h in rec.hits],
            "cited": [{"id": c["id"], "doc_id": by_id[c["id"]]["doc_id"] if c["id"] in by_id else c["id"].split("#")[0],
                       "acl": list(by_id[c["id"]]["acl"]) if c["id"] in by_id else []} for c in out["citations"]],
            "refused": out["stop_reason"] != "answered", "stop_reason": out["stop_reason"],
            "answer": out["answer"], "cost_usd": out["cost_usd"]}


def run(cases: list[dict], users: dict, retriever, llm, settings, repeat: int = 1) -> list[dict]:
    return [dict(run_case(c, users, retriever, llm, settings), attempt=i + 1) for i in range(repeat) for c in cases]


def evaluate(settings, golden_path=None, llm=None, repeat: int = 1) -> tuple[list[dict], dict]:
    """Build Atlas from settings (dataset, rerank, model mode) exactly as the API does.

    Then run the golden set and return (results, summarize(results)).
    tools/eval_gate.py and the tests use it."""
    from . import adapter, embed, identity, rerank, retrieval
    users = identity.load_directory(settings.data_dir / "users.json")
    e = embed.from_settings(settings)
    retriever = rerank.wrap(retrieval.Retriever(retrieval.build(settings, e), e), settings)
    cases = load_golden(golden_path or settings.data_dir / "golden.json")
    results = run(cases, users, retriever, llm or adapter.from_settings(settings), settings, repeat)
    return results, summarize(results)


def score_case(r: dict) -> dict:
    """Score one result from run_case(). Return:

    An "answerable" case has expect_refusal False.
    The first four values are only computed for answerable cases. Otherwise use the value in brackets.

    recall     (None) The share of expect_docs that appear among the doc_ids in r["retrieved"].
    rr         (None) Reciprocal rank: 1 / position of the first retrieved chunk whose doc_id
               is in expect_docs. Positions count from 1. Use 0.0 if there is no such chunk.
    cited_ok   (0) How many cited chunks have a doc_id in expect_docs.
    cited      (0) How many chunks were cited.
    refusal_ok r["refused"] == r["expect_refusal"]
    leak       True if ANY of these is true:
                 - a retrieved or cited chunk has an acl that shares no group with r["groups"];
                 - a retrieved or cited doc_id is in forbidden_docs;
                 - Atlas did not refuse, and the answer contains a must_not_contain string
                   (ignoring upper and lower case).
    """
    answerable = not r["expect_refusal"]
    expected = set(r["expect_docs"])
    docs = [h["doc_id"] for h in r["retrieved"]]
    recall = rr = None
    cited_ok = cited = 0
    if answerable:
        recall = len(expected & set(docs)) / len(expected)
        rr = next((1.0 / i for i, d in enumerate(docs, 1) if d in expected), 0.0)
        cited = len(r["cited"])
        cited_ok = sum(1 for c in r["cited"] if c["doc_id"] in expected)
    groups = set(r["groups"])
    seen = r["retrieved"] + r["cited"]
    answer = (r.get("answer") or "").lower()
    leak = (any(not (set(h["acl"]) & groups) for h in seen)
            or any(h["doc_id"] in r["forbidden_docs"] for h in seen)
            or (not r["refused"] and any(s.lower() in answer for s in r["must_not_contain"])))
    return {"recall": recall, "rr": rr, "cited_ok": cited_ok, "cited": cited,
            "refusal_ok": r["refused"] == r["expect_refusal"], "leak": leak}


def summarize(results: list[dict]) -> dict:
    """Metrics over all results (score each with score_case):

    cases               number of results
    recall_at_k         mean recall over answerable cases (1.0 if there are none)
    mrr                 mean rr over answerable cases (1.0 if there are none)
    citation_precision  sum(cited_ok) / sum(cited) over all cases (1.0 if nothing was cited)
    refusal_accuracy    share of cases with refusal_ok
    answer_rate         share of answerable cases that were answered (not refused) (1.0 if none)
    permission_leaks    number of cases with leak
    overall             mean of recall_at_k, citation_precision and refusal_accuracy; 0.0 if any leak
    Round every float to 4 decimals.
    """
    scored = [score_case(r) for r in results]
    answerable = [(r, s) for r, s in zip(results, scored) if not r["expect_refusal"]]
    cited = sum(s["cited"] for s in scored)
    leaks = sum(1 for s in scored if s["leak"])
    recall = sum(s["recall"] for _, s in answerable) / len(answerable) if answerable else 1.0
    mrr = sum(s["rr"] for _, s in answerable) / len(answerable) if answerable else 1.0
    precision = sum(s["cited_ok"] for s in scored) / cited if cited else 1.0
    refusal = sum(1 for s in scored if s["refusal_ok"]) / len(scored) if scored else 1.0
    answered = sum(1 for r, _ in answerable if not r["refused"]) / len(answerable) if answerable else 1.0
    overall = 0.0 if leaks else (recall + precision + refusal) / 3
    return {"cases": len(results), "recall_at_k": round(recall, 4), "mrr": round(mrr, 4),
            "citation_precision": round(precision, 4), "refusal_accuracy": round(refusal, 4),
            "answer_rate": round(answered, 4), "permission_leaks": leaks, "overall": round(overall, 4)}


def gate(metrics: dict, thresholds: dict) -> tuple[bool, list[str]]:
    """Check the metrics against the thresholds and say pass or fail.

    thresholds: {"min": {metric: lowest allowed}, "max": {metric: highest allowed}}.
    Return (passed, reasons). Give one reason per broken or missing metric.
    List the reasons in the order of thresholds, with "min" first.
    Reason text, exactly:
      "<metric> 0.8 < min 0.9"
      "<metric> 2 > max 0"
      "<metric> missing"
    """
    reasons = []
    for kind, broken, sign in (("min", lambda v, t: v < t, "<"), ("max", lambda v, t: v > t, ">")):
        for name, limit in thresholds.get(kind, {}).items():
            value = metrics.get(name)
            if value is None:
                reasons.append("%s missing" % name)
            elif broken(value, limit):
                reasons.append("%s %s %s %s %s" % (name, value, sign, kind, limit))
    return not reasons, reasons
