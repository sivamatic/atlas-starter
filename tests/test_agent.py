"""Agent tests (live week 3): the bounded agent loop, a write action behind approval, and the stdio MCP server.

Run:  pytest -m agent      (or pytest -m live3)
Every test runs offline: replay recordings or scripted fake providers, no keys, no network.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from atlas import adapter as A
from atlas import agent, identity, mcp_server, tools
from atlas import tickets as T
from atlas.app import create_app
from atlas.budget import Budget
from tests.test_week0 import RECORDED_QUESTION, answer, no_network, scripted, settings, tool_call  # noqa: F401  (no_network is an autouse fixture)

pytestmark = pytest.mark.agent
ROOT = Path(__file__).resolve().parents[1]
USERS = identity.load_directory()
PRIYA, MARCUS = USERS["priya"], USERS["marcus"]


def run_scripted(*responses, gate=None, **over):
    s = settings(**over)
    live = scripted(*responses)
    live.requests = []

    def recording(req):
        live.requests.append(json.loads(json.dumps(req)))   # a copy: the loop keeps adding to messages
        return live(req)
    out = agent.run("VPN keeps dropping", A.Adapter("live", live=recording), Budget(1.0, s.max_tokens_per_call), s, gate=gate)
    return out, live


# ---- 1. The bounded agent loop ----------------------------------------------------

def test_tool_then_answer():
    out, _ = run_scripted(tool_call('{"service": "vpn"}'), answer("Use US-East. INC-2041."))
    assert out["stop_reason"] == "answered" and out["answer"] == "Use US-East. INC-2041."
    assert out["steps"] == 2 and out["tool_calls"] == [{"name": "check_status", "ok": True}]


def test_malformed_arguments_go_back_to_the_model():
    out, _ = run_scripted(tool_call("{not json"), tool_call('{"service": "printer"}', id="c2"),
                          tool_call('{"service": "vpn"}', id="c3"), answer("ok"))
    assert out["stop_reason"] == "answered"
    assert [c["ok"] for c in out["tool_calls"]] == [False, False, True]


def test_step_limit_stops_a_looping_model():
    out, live = run_scripted(*[tool_call('{"service": "vpn"}', id="c%d" % i) for i in range(10)], ATLAS_MAX_STEPS=3)
    assert out["stop_reason"] == "max_steps" and out["answer"] is None
    assert out["steps"] == 3 and live.calls == 3


def test_cost_is_recorded_from_configured_prices():
    out, _ = run_scripted(tool_call('{"service": "vpn"}'), answer("ok"),
                          LLM_PRICE_IN_PER_M=3, LLM_PRICE_OUT_PER_M=15)
    # (100 + 120) input tokens at $3/M and (10 + 30) output tokens at $15/M
    assert out["cost_usd"] == pytest.approx((220 * 3 + 40 * 15) / 1_000_000)


# ---- 2. The service end to end ----------------------------------------------------

def test_chat_replays_a_real_recording_offline():
    r = TestClient(create_app(settings())).post("/v1/chat", json={"message": RECORDED_QUESTION})
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["stop_reason"] == "answered" and body["mode"] == "replay"
    assert body["tool_calls"][0]["name"] == "check_status"
    assert "US-East" in body["answer"]


def test_unrecorded_question_is_a_loud_replay_miss():
    r = TestClient(create_app(settings())).post("/v1/chat", json={"message": "Something nobody recorded"})
    assert r.status_code == 500 and r.json()["error"] == "replay_miss"


def test_provider_outage_returns_502_not_a_crash():
    s = settings()
    llm = A.Adapter("live", live=scripted(A.ProviderError("provider returned HTTP 429", 429)))
    r = TestClient(create_app(s, llm=llm)).post("/v1/chat", json={"message": "hi"})
    assert r.status_code == 502 and r.json()["error"] == "provider_unavailable"


def test_kill_switch_blocks_chat():
    r = TestClient(create_app(settings(ATLAS_KILL_SWITCH=1))).post("/v1/chat", json={"message": RECORDED_QUESTION})
    assert r.status_code == 503 and r.json()["detail"] == "KILL_SWITCH"


def test_empty_message_is_rejected():
    assert TestClient(create_app(settings())).post("/v1/chat", json={"message": ""}).status_code == 422


# ---- 3. propose_ticket: nothing is written until a person approves, and only once -------

PROPOSAL = json.dumps({"summary": "VPN drops every few minutes", "details": "US-East workaround from INC-2041 did not help."})


class Approver:
    def __init__(self, answer):
        self.answer, self.asked = answer, []

    def __call__(self, name, args):
        self.asked.append((name, args))
        if isinstance(self.answer, Exception):
            raise self.answer
        return self.answer


def gate(answer):
    svc = T.TicketService(T.DB(""), T.FakeTicketSystem())
    approver = Approver(answer)
    return agent.ApprovalGate(svc, PRIYA, approver), svc, approver


def drafts(svc):
    rows, _ = svc.db.run("SELECT requester, summary, status FROM ticket_proposals")
    return rows


def test_propose_ticket_waits_for_approval_and_runs_once():
    g, svc, approver = gate(True)
    out, live = run_scripted(tool_call(PROPOSAL, name="propose_ticket"),
                             tool_call(PROPOSAL, name="propose_ticket", id="c2"),   # the model asks twice
                             answer("I drafted ticket for you."), gate=g)
    assert out["stop_reason"] == "answered"
    assert out["tool_calls"] == [{"name": "propose_ticket", "ok": True}, {"name": "propose_ticket", "ok": True}]
    assert len(approver.asked) == 1 and approver.asked[0][1]["summary"] == "VPN drops every few minutes"
    assert drafts(svc) == [("priya", "VPN drops every few minutes", "pending")]
    assert svc.system.calls == 0, "a draft is not a ticket: the ticket system is only called on /approve"
    offered = [t["function"]["name"] for t in live.requests[0]["tools"]]
    assert offered == ["check_status", "propose_ticket"]
    second = json.loads(live.requests[2]["messages"][-1]["content"])
    assert second["ok"] and second["result"]["proposal_id"] == drafts_id(svc)


def drafts_id(svc):
    rows, _ = svc.db.run("SELECT id FROM ticket_proposals")
    return rows[0][0]


def test_declined_proposal_writes_nothing_and_is_not_asked_again():
    g, svc, approver = gate(False)
    out, live = run_scripted(tool_call(PROPOSAL, name="propose_ticket"),
                             tool_call(PROPOSAL, name="propose_ticket", id="c2"), answer("OK, no ticket."), gate=g)
    assert out["stop_reason"] == "answered"
    assert [c["ok"] for c in out["tool_calls"]] == [False, False]
    assert len(approver.asked) == 1 and drafts(svc) == []
    told = json.loads(live.requests[1]["messages"][-1]["content"])
    assert told["ok"] is False and "declined" in told["error"]


def test_a_crashing_approval_screen_counts_as_no():
    g, svc, approver = gate(RuntimeError("approval UI crashed"))
    out, _ = run_scripted(tool_call(PROPOSAL, name="propose_ticket"), answer("No ticket."), gate=g)
    assert out["tool_calls"] == [{"name": "propose_ticket", "ok": False}] and drafts(svc) == []


def test_bad_arguments_never_reach_the_person():
    g, svc, approver = gate(True)
    out, _ = run_scripted(tool_call('{"summary": "VPN"}', name="propose_ticket"), answer("ok"), gate=g)
    assert out["tool_calls"] == [{"name": "propose_ticket", "ok": False}]
    assert approver.asked == [] and drafts(svc) == []


def test_a_second_different_ticket_is_refused_without_asking():
    g, svc, approver = gate(True)
    other = json.dumps({"summary": "Laptop battery swollen", "details": "Needs a replacement."})
    out, live = run_scripted(tool_call(PROPOSAL, name="propose_ticket"),
                             tool_call(other, name="propose_ticket", id="c2"), answer("Done."), gate=g)
    assert [c["ok"] for c in out["tool_calls"]] == [True, False]
    told = json.loads(live.requests[2]["messages"][-1]["content"])
    assert told["ok"] is False and "only one ticket per request" in told["error"]
    assert len(approver.asked) == 1 and len(drafts(svc)) == 1


def test_a_failed_write_after_approval_is_an_error_result_not_a_crash(monkeypatch):
    g, svc, approver = gate(True)
    monkeypatch.setattr(svc, "propose", lambda *a, **k: (_ for _ in ()).throw(OSError("database is down")))
    out, live = run_scripted(tool_call(PROPOSAL, name="propose_ticket"),
                             tool_call(PROPOSAL, name="propose_ticket", id="c2"), answer("Sorry."), gate=g)
    assert out["stop_reason"] == "answered"
    assert [c["ok"] for c in out["tool_calls"]] == [False, False]
    told = json.loads(live.requests[1]["messages"][-1]["content"])
    assert told["ok"] is False and "could not be saved" in told["error"]
    assert len(approver.asked) == 1, "approved once means one attempt, not a retry loop"


def test_ticket_search_treats_like_wildcards_as_plain_text():
    svc = T.TicketService(T.DB(""), T.FakeTicketSystem())
    svc.propose(PRIYA, "Disk 100% full on build agent", "x")
    svc.propose(PRIYA, "Disk 1000 GB requested", "x")
    svc.propose(PRIYA, "vpn_eu profile missing", "x")
    svc.propose(PRIYA, "vpnXeu typo", "x")
    assert [t["summary"] for t in tools.search_tickets(svc.db, "100%")] == ["Disk 100% full on build agent"]
    assert [t["summary"] for t in tools.search_tickets(svc.db, "vpn_eu")] == ["vpn_eu profile missing"]


def test_without_a_gate_the_write_tool_does_not_exist():
    out, live = run_scripted(tool_call(PROPOSAL, name="propose_ticket"), answer("ok"))
    assert out["tool_calls"] == [{"name": "propose_ticket", "ok": False}]
    assert live.requests[0]["tools"] == tools.SPECS, "no gate: send SPECS exactly, so recordings still match"


# ---- 4. The stdio MCP server ------------------------------------------------------

def test_mcp_server_speaks_json_rpc_over_stdio(tmp_path):
    url = "sqlite:///" + str(tmp_path / "tickets.db")
    svc = T.TicketService(T.DB(url), T.FakeTicketSystem())
    svc.propose(PRIYA, "VPN drops every few minutes", "Started after INC-2041.")
    svc.propose(MARCUS, "VPN token expired", "Marcus's own draft, not Priya's.")
    svc.propose(PRIYA, "Laptop battery swollen in Zürich office", "Needs a replacement.")
    lines = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize",
         "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "test", "version": "0"}}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
        {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "search_tickets", "arguments": {"query": "vpn"}}},
        {"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "delete_everything", "arguments": {}}},
        {"jsonrpc": "2.0", "id": 5, "method": "tools/call", "params": {"name": "search_tickets", "arguments": {"query": "zürich"}}},
    ]
    # ATLAS_DATA_DIR pinned: a learner's shell may point it at a pod pack whose users.json has no priya.
    env = {**os.environ, "ATLAS_DB_URL": url, "ATLAS_DATA_DIR": "data", "PYTHONPATH": str(ROOT)}
    proc = subprocess.run([sys.executable, "-m", "atlas.mcp_server", "--user", "priya"], cwd=ROOT, env=env, timeout=60,
                          input="".join(json.dumps(m, ensure_ascii=False) + "\n" for m in lines), capture_output=True,
                          encoding="utf-8")
    assert proc.returncode == 0, proc.stderr
    replies = [json.loads(line) for line in proc.stdout.splitlines()]
    assert [r["id"] for r in replies] == [1, 2, 3, 4, 5], "a notification gets no reply, everything else gets one"
    assert replies[0]["result"]["protocolVersion"] == "2025-06-18" and "tools" in replies[0]["result"]["capabilities"]
    assert {t["name"] for t in replies[1]["result"]["tools"]} == {"search_tickets", "check_status"}
    found = replies[2]["result"]
    assert found["isError"] is False
    assert [t["summary"] for t in found["structuredContent"]["tickets"]] == ["VPN drops every few minutes"]
    assert json.loads(found["content"][0]["text"]) == found["structuredContent"]
    assert replies[3]["error"]["code"] == -32602
    assert [t["summary"] for t in replies[4]["result"]["structuredContent"]["tickets"]] == [
        "Laptop battery swollen in Zürich office"], "stdin and stdout are UTF-8 on every platform"


def test_mcp_tool_errors_are_results_and_bad_messages_are_protocol_errors():
    s = mcp_server.Server(T.DB(""), PRIYA)
    bad = s.handle({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "check_status", "arguments": {"service": "nope"}}})
    assert bad["result"]["isError"] is True and "service must be one of" in bad["result"]["structuredContent"]["error"]
    missing = s.handle({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "search_tickets", "arguments": {}}})
    assert missing["result"]["isError"] is True
    assert s.handle({"jsonrpc": "2.0", "id": 3, "method": "resources/list"})["error"]["code"] == -32601
    assert s.handle({"id": 4, "method": "ping"})["error"]["code"] == -32600
    assert s.handle({"jsonrpc": "2.0", "id": 5, "method": "ping"}) == {"jsonrpc": "2.0", "id": 5, "result": {}}
    assert s.handle({"jsonrpc": "2.0", "id": 6, "method": "tools/list", "params": ["x"]})["error"]["code"] == -32602


def test_mcp_a_server_bug_is_an_internal_error_not_a_crash(monkeypatch):
    s = mcp_server.Server(T.DB(""), PRIYA)
    monkeypatch.setattr(s, "_handle", lambda msg: 1 / 0)
    assert s.handle({"jsonrpc": "2.0", "id": 7, "method": "ping"})["error"]["code"] == -32603
    assert s.handle({"jsonrpc": "2.0", "method": "notifications/initialized"}) is None
