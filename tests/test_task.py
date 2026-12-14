"""Bring-your-own-task tests: structured output through POST /v1/task.

Run:  pytest -m task
Offline: the two sample tasks replay their own recordings (tasks/<name>/tape.json, made with a real
llama3.2:3b on Ollama); the retry and failure paths use a scripted fake model.
"""
import json
import urllib.request

import pytest
from fastapi.testclient import TestClient

from atlas import adapter as A
from atlas import config
from atlas import task as task_mod
from atlas.app import create_app
from atlas.budget import Budget, BudgetExceeded

pytestmark = pytest.mark.task
TRIAGE_INPUT = ("Since the update last night nobody on the third floor can print. The print queue shows offline "
                "for all three printers and we have contracts to send out today.")
DOC_INPUT = ("LOAN ESTIMATE. Applicant: Morgan Pike. Property address: 42 Willow Lane, Brookhaven. Loan amount: "
             "$412,000. Term: 30 years. Interest rate: 6.125%. Issued 12 May 2026.")
GOOD = '{"type": "hardware", "urgency": "high", "summary": "Third-floor printers are offline after an update."}'
BAD_ENUM = '{"type": "printer", "urgency": "high", "summary": "Third-floor printers are offline after an update."}'


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    def blocked(*a, **k):
        raise AssertionError("a test tried to use the network")
    monkeypatch.setattr(urllib.request, "urlopen", blocked)


def settings(**over):
    return config.load({"LLM_MODE": "replay", **{k: str(v) for k, v in over.items()}})


def scripted(*texts):
    seq = list(texts)

    def live(req):
        live.calls.append(req)
        return {"text": seq.pop(0), "tool_calls": [], "usage": {"input_tokens": 500, "output_tokens": 30}}
    live.calls = []
    return live


def run(*texts, **over):
    s = settings(LLM_PRICE_IN_PER_M=1, LLM_PRICE_OUT_PER_M=1, **over)
    live = scripted(*texts)
    b = Budget(s.max_cost_usd, s.max_tokens_per_call, s.kill_switch)
    return task_mod.run(task_mod.load("ticket-triage"), TRIAGE_INPUT, A.Adapter("live", live=live), b, s), live, b


# ---- 1. Loading, prompting and validation (provided code) -----------------------------

def test_sample_tasks_load_and_their_examples_match_the_schema():
    assert {"ticket-triage", "doc-extract"} <= set(task_mod.names())
    for name in ("ticket-triage", "doc-extract"):
        t = task_mod.load(name)
        assert len(t.examples) >= 3 and (t.dir / "tape.json").exists()


def test_prompt_has_the_schema_then_few_shot_pairs_then_the_input():
    t = task_mod.load("ticket-triage")
    msgs = task_mod.build_messages(t, "printer offline")
    assert msgs[0]["role"] == "system" and '"urgency"' in msgs[0]["content"] and "JSON" in msgs[0]["content"]
    assert [m["role"] for m in msgs[1:-1]] == ["user", "assistant"] * len(t.examples)
    assert msgs[-1] == {"role": "user", "content": "printer offline"}


@pytest.mark.parametrize("name", task_mod.names())
def test_every_task_folder_is_complete_and_replays_offline(name):
    """Runs for every folder in tasks/, so your own task is checked too once you add it."""
    t = task_mod.load(name)
    assert len(t.examples) >= 3, "tasks/%s/examples.jsonl needs 3 or more solved examples" % name
    tape = t.dir / "tape.json"
    assert tape.exists(), "record tasks/%s/tape.json: set LLM_MODE=record, then python -m atlas.task %s \"<text>\"" % (name, name)
    first = next(iter(json.loads(tape.read_text(encoding="utf-8")).values()))
    r = TestClient(create_app(settings())).post("/v1/task", json={"task": name, "input": first["note"]})
    assert r.status_code == 200, r.text


def tiny_task():
    schema = {"type": "object", "required": ["score"],
              "properties": {"score": {"type": "number"}, "note": {"type": "string"}}}
    return task_mod.Task("tiny", None, schema, "", [], task_mod.model_from_schema(schema))


def test_nan_and_infinity_are_not_valid_json_numbers():
    for constant in ("NaN", "Infinity", "-Infinity"):
        out, err = task_mod.validate(tiny_task(), '{"score": %s}' % constant)
        assert out is None and "finite" in err, (constant, err)


def test_optional_fields_the_model_left_out_stay_out():
    assert task_mod.validate(tiny_task(), '{"score": 0.5}') == ({"score": 0.5}, None)


@pytest.mark.parametrize("name", ["../data", "TICKET-TRIAGE", "", "no-such-task"])
def test_unknown_or_unsafe_task_names_are_not_found(name):
    with pytest.raises(task_mod.TaskNotFound):
        task_mod.load(name)


def test_validate_names_the_broken_field():
    t = task_mod.load("ticket-triage")
    assert task_mod.validate(t, "```json\n" + GOOD + "\n```")[1] is None
    for bad, word in [(BAD_ENUM, "type"), ("Sure! " + GOOD, "JSON"), ("[1, 2]", "object"),
                      ('{"type": "network", "urgency": "low"}', "summary"),
                      (GOOD[:-1] + ', "owner": "jo"}', "owner")]:
        out, err = task_mod.validate(t, bad)
        assert out is None and word in err, (bad, err)


# ---- 2. The TODO: call, validate, retry once, fail loudly -----------------------------

def test_a_valid_first_reply_takes_one_call():
    out, live, b = run(GOOD)
    assert out["attempts"] == 1 and len(live.calls) == 1
    assert out["output"] == json.loads(GOOD) and out["task"] == "ticket-triage"
    assert out["cost_usd"] == pytest.approx(530 / 1e6) and b.spent == pytest.approx(530 / 1e6)


def test_an_invalid_reply_is_retried_once_with_the_error():
    out, live, b = run(BAD_ENUM, GOOD)
    assert out["attempts"] == 2 and len(live.calls) == 2 and out["output"]["type"] == "hardware"
    retry = live.calls[1]["messages"]
    assert retry[-2] == {"role": "assistant", "content": BAD_ENUM}
    assert retry[-1]["role"] == "user" and "type" in retry[-1]["content"] and "schema" in retry[-1]["content"]
    assert b.spent == pytest.approx(2 * 530 / 1e6), "both attempts count against the budget"


def test_two_invalid_replies_fail_loudly_after_exactly_two_calls():
    with pytest.raises(task_mod.TaskFailed) as e:
        run(BAD_ENUM, "still not json", "never asked")
    assert e.value.attempts == 2 and "JSON" in e.value.error and e.value.raw == "still not json"


def test_the_budget_guard_runs_before_every_call():
    s = settings(ATLAS_KILL_SWITCH=1)
    live = scripted(GOOD)
    with pytest.raises(BudgetExceeded):
        task_mod.run(task_mod.load("ticket-triage"), TRIAGE_INPUT, A.Adapter("live", live=live),
                     Budget(s.max_cost_usd, s.max_tokens_per_call, s.kill_switch), s)
    assert live.calls == []


# ---- 3. The API -------------------------------------------------------------------------

def test_api_replays_ticket_triage_from_its_own_tape():
    r = TestClient(create_app(settings())).post("/v1/task", json={"task": "ticket-triage", "input": TRIAGE_INPUT})
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["mode"] == "replay" and body["attempts"] == 1 and r.headers["X-Trace-Id"]
    assert body["output"]["type"] in ("hardware", "software", "network") and body["output"]["urgency"] in ("high", "critical")


def test_api_replays_doc_extract_and_valid_is_not_the_same_as_correct():
    r = TestClient(create_app(settings())).post("/v1/task", json={"task": "doc-extract", "input": DOC_INPUT})
    assert r.status_code == 200, r.text
    out = r.json()["output"]
    assert out["document_type"] == "loan_estimate" and out["loan_amount_usd"] == 412000
    assert out["interest_rate_percent"] == 6.125 and out["term_years"] == 30 and out["missing_fields"] == []
    # The real recording spells the city "Brohaven". The schema cannot catch a wrong value: that needs an eval.
    assert isinstance(out["property_city"], str)


def test_api_returns_422_with_the_validation_error_when_the_retry_fails_too():
    app = create_app(settings(), llm=A.Adapter("live", live=scripted(BAD_ENUM, BAD_ENUM)))
    r = TestClient(app).post("/v1/task", json={"task": "ticket-triage", "input": TRIAGE_INPUT})
    assert r.status_code == 422, r.text
    assert r.json()["error"] == "invalid_output" and r.json()["attempts"] == 2 and "type" in r.json()["detail"]


def test_api_a_broken_task_folder_is_a_500_task_config_error(tmp_path, monkeypatch):
    broken = tmp_path / "broken"
    broken.mkdir()
    (broken / "schema.json").write_text('{"type": "object", "properties": {"a": {"type": "string"}}}', encoding="utf-8")
    monkeypatch.setattr(task_mod, "TASKS_DIR", tmp_path)   # no prompt.txt: an OSError while loading
    r = TestClient(create_app(settings())).post("/v1/task", json={"task": "broken", "input": "x"})
    assert r.status_code == 500 and r.json()["error"] == "task_config" and r.json()["trace_id"]


def test_api_unknown_task_is_404_and_budget_is_429():
    c = TestClient(create_app(settings()))
    r = c.post("/v1/task", json={"task": "nope", "input": "x"})
    assert r.status_code == 404 and "ticket-triage" in r.json()["detail"]
    r = TestClient(create_app(settings(ATLAS_MAX_TOKENS_PER_CALL=1), llm=A.Adapter("live", live=scripted(GOOD)),
                              budget=Budget(1.0, 0))).post("/v1/task", json={"task": "ticket-triage", "input": "x"})
    assert r.status_code == 429 and r.json()["error"] == "budget"
