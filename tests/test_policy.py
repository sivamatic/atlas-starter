"""Autonomy policy tests (live week 3): risk tiers T0-T4 and the guardrails that make a T2 write safe.

Run:  pytest -m agent      (or pytest -m live3)
Offline: SQLite in memory, a scripted model, a tiny read-only database in a temp folder.
"""
import json
import sqlite3
import threading

import pytest

from atlas import adapter as A
from atlas import agent, config, identity, queries, tools
from atlas import policy as P
from atlas import tickets as T
from atlas.budget import Budget
from tests.test_week0 import answer, no_network, scripted, settings, tool_call  # noqa: F401  (no_network is autouse)

pytestmark = pytest.mark.agent
USERS = identity.load_directory()
PRIYA, JO = USERS["priya"], USERS["jo"]


class Clock:
    def __init__(self, t=1_000_000.0):
        self.t = t

    def __call__(self):
        return self.t


# ---- 1. The policy: tiers, deny by default, stricter-only overrides -----------------------------

def test_builtin_tiers_and_deny_by_default():
    pol = P.load(None)
    assert [pol.tier(a) for a in ("query_data", "draft_message", "subscribe_incident", "propose_ticket")] == \
        ["T0", "T1", "T2", "T3"]
    assert pol.tier("reset_mfa") == "T4" and pol.outcome("anything_new") == "refused"


def test_shipped_policy_yaml_loads_and_forbids_identity_changes():
    pol = P.load(config.ROOT / "data")
    assert pol.outcome("reset_mfa") == pol.outcome("change_group_membership") == "refused"
    assert pol.rule("subscribe_incident").max_per_window == 5


def write_policy(tmp_path, text):
    (tmp_path / "policy.yaml").write_text(text, encoding="utf-8")
    return tmp_path


def test_a_data_dir_may_make_an_action_stricter(tmp_path):
    pol = P.load(write_policy(tmp_path, "actions:\n  draft_message: {tier: T3, why: regulated wording}\n"
                                        "  restart_gateway: {tier: T3}\n"))
    assert pol.tier("draft_message") == "T3" and pol.outcome("restart_gateway") == "needs-approval"


@pytest.mark.parametrize("text", [
    "actions:\n  propose_ticket: {tier: T2}\n",          # looser than built in
    "actions:\n  reset_mfa: {tier: T9}\n",               # not a tier
    "actions:\n  reset_mfa: {tier: T4, owner: me}\n",    # unknown key (a typo must not be ignored)
    "actions: [reset_mfa]\n",
])
def test_a_bad_or_looser_policy_is_rejected(tmp_path, text):
    with pytest.raises(P.PolicyError):
        P.load(write_policy(tmp_path, text))


# ---- 2. T2 guardrails ----------------------------------------------------------------------------

class Handler:
    def __init__(self, fail=False):
        self.done, self.undone, self.fail = [], [], fail

    def do(self, actor, args):
        if self.fail:
            raise RuntimeError("status page is down")
        self.done.append((actor, args))
        return {"incident": args["incident"], "subscribed": True}

    def undo(self, actor, result):
        self.undone.append((actor, result))


def guard(fail=False, max_per=5, window=3600):
    pol = P.Policy({**P.BUILTIN, "subscribe_incident": P.Rule("T2", "", max_per, window)})
    h, clock = Handler(fail), Clock()
    return P.Guardrails(T.DB(""), pol, {"subscribe_incident": (h.do, h.undo)}, clock), h, clock


def test_t2_runs_once_per_idempotency_key():
    g, h, _ = guard()
    first = g.run("priya", "subscribe_incident", {"incident": "INC-2041"})
    again = g.run("priya", "subscribe_incident", {"incident": "INC-2041"})
    assert first["ok"] and not first["replayed"] and again["ok"] and again["replayed"]
    assert len(h.done) == 1                             # the handler ran once
    assert first["result"]["action_id"] == again["result"]["action_id"]
    assert first["result"]["label"] == P.LABEL == "agent-created" and "undo" in first["result"]
    assert [e["event"] for e in g.audit("priya")] == ["done", "replayed"]


def test_idempotency_key_ignores_argument_order_but_not_the_person():
    k = P.idempotency_key
    assert k("priya", "x", {"a": 1, "b": 2}) == k("priya", "x", {"b": 2, "a": 1}) != k("jo", "x", {"a": 1, "b": 2})


def test_rate_limit_per_person_and_window():
    g, h, clock = guard(max_per=2, window=600)
    for inc in ("INC-1", "INC-2"):
        assert g.run("priya", "subscribe_incident", {"incident": inc})["ok"]
    blocked = g.run("priya", "subscribe_incident", {"incident": "INC-3"})
    assert not blocked["ok"] and "rate limited" in blocked["error"]
    assert g.run("jo", "subscribe_incident", {"incident": "INC-3"})["ok"]          # another person is not limited
    clock.t += 601
    assert g.run("priya", "subscribe_incident", {"incident": "INC-3"})["ok"]       # the window moved on
    assert "rate_limited" in [e["event"] for e in g.audit("priya")]


def test_a_failed_action_leaves_nothing_behind():
    g, h, _ = guard(fail=True)
    out = g.run("priya", "subscribe_incident", {"incident": "INC-2041"})
    assert out == {"ok": False, "error": P.ACTION_FAILED}
    assert g.actions("priya") == [] and [e["event"] for e in g.audit("priya")] == ["failed"]
    h.fail = False                                      # the key was released: a retry really runs
    assert g.run("priya", "subscribe_incident", {"incident": "INC-2041"})["replayed"] is False


def test_only_t2_actions_run_through_the_guardrails():
    g, h, _ = guard()
    for action in ("propose_ticket", "reset_mfa", "query_data"):
        out = g.run("priya", action, {})
        assert not out["ok"] and "not a T2 action" in out["error"]
    assert h.done == [] and g.audit() == []


def test_twin_requests_run_the_action_once():
    started, release = threading.Event(), threading.Event()
    g, h, _ = guard()
    slow_do = g.handlers["subscribe_incident"][0]

    def slow(actor, args):
        started.set()
        release.wait(5)
        return slow_do(actor, args)
    g.handlers["subscribe_incident"] = (slow, g.handlers["subscribe_incident"][1])
    results = []
    t = threading.Thread(target=lambda: results.append(g.run("priya", "subscribe_incident", {"incident": "INC-2041"})))
    t.start()
    assert started.wait(5)
    twin = g.run("priya", "subscribe_incident", {"incident": "INC-2041"})
    release.set()
    t.join(5)
    assert twin == {"ok": False, "error": P.IN_PROGRESS}
    assert results[0]["ok"] and len(h.done) == 1


def test_a_crash_in_the_middle_is_resolved_by_a_person():
    """The process stops during the action. Atlas must not run it again blindly, and must not stay stuck for ever."""
    class Crash(BaseException):
        pass

    def crash(actor, args):
        raise Crash()
    for happened in (True, False):
        g, h, clock = guard()
        do, undo = g.handlers["subscribe_incident"]
        g.handlers["subscribe_incident"] = (crash, undo)
        with pytest.raises(Crash):
            g.run("priya", "subscribe_incident", {"incident": "INC-2041"})
        g.handlers["subscribe_incident"] = (do, undo)
        running = g.actions("priya")[0]["id"]
        assert g.stuck() == [] and not g.resolve(running, "sam")["ok"]             # too early: it may still be running
        clock.t += 301
        assert [s["id"] for s in g.stuck()] == [running]
        assert g.run("priya", "subscribe_incident", {"incident": "INC-2041"})["error"] == P.IN_PROGRESS and not h.done
        result = {"incident": "INC-2041", "subscribed": True} if happened else None
        assert g.resolve(running, "sam", result)["ok"] and g.stuck() == []
        assert not g.resolve(running, "sam", result)["ok"]                         # only once
        again = g.run("priya", "subscribe_incident", {"incident": "INC-2041"})
        assert again["ok"] and again["replayed"] is happened and len(h.done) == (0 if happened else 1)
        assert "resolved" in [e["event"] for e in g.audit("priya")]


def test_undo_is_for_the_owner_and_frees_the_key():
    g, h, _ = guard()
    action_id = g.run("priya", "subscribe_incident", {"incident": "INC-2041"})["result"]["action_id"]
    assert not g.undo(action_id, "jo")["ok"]                                    # not jo's action
    assert g.undo(action_id, "priya")["ok"] and len(h.undone) == 1
    assert not g.undo(action_id, "priya")["ok"]                                 # already undone
    redo = g.run("priya", "subscribe_incident", {"incident": "INC-2041"})
    assert redo["ok"] and not redo["replayed"] and len(h.done) == 2
    statuses = sorted(a["status"] for a in g.actions("priya"))
    assert statuses == ["done", "undone"] and {a["label"] for a in g.actions("priya")} == {"agent-created"}


# ---- 3. The agent applies the policy to every tool call ------------------------------------------

@pytest.fixture
def toolbox(tmp_path):
    db = tmp_path / "db.sqlite"
    with sqlite3.connect(db) as conn:
        conn.execute("CREATE TABLE tickets (ticket_id TEXT, incident_id TEXT, status TEXT)")
        conn.executemany("INSERT INTO tickets VALUES (?, ?, ?)", [("T-%d" % i, "INC-2041", "open") for i in range(3)])
    conn.close()
    catalog = queries.Catalog(db, queries.parse_queries([{
        "name": "tickets_for_incident", "description": "Tickets for one incident.",
        "sql": "SELECT ticket_id, status FROM tickets WHERE incident_id = :incident_id",
        "params": [{"name": "incident_id", "type": "text"}], "acl": ["all-staff"]}]))
    return tools.Toolbox(settings(), PRIYA, T.DB(""), catalog=catalog, clock=Clock())


def test_toolbox_offers_t0_to_t2_only(toolbox):
    assert toolbox.names == {"query_data", "draft_message", "subscribe_incident"}
    assert "propose_ticket" not in toolbox.names                                 # T3: only through a gate


def test_t4_and_unknown_tools_are_refused_without_running(toolbox):
    for name in ("reset_mfa", "drop_database"):
        out = agent.dispatch(name, "{}", None, toolbox)
        assert not out["ok"] and ("refused" in out["error"])


def test_t3_without_an_approval_gate_is_refused(toolbox):
    out = agent.dispatch("propose_ticket", json.dumps({"summary": "VPN", "details": "drops"}), None, toolbox)
    assert not out["ok"] and "approval" in out["error"]


def test_t0_query_and_t1_draft_run_at_once(toolbox):
    q = agent.dispatch("query_data", json.dumps({"query": "tickets_for_incident",
                                                 "params": {"incident_id": "INC-2041"}}), None, toolbox)
    assert q["ok"] and q["result"]["row_count"] == 3
    bad = agent.dispatch("query_data", json.dumps({"query": "DELETE FROM tickets"}), None, toolbox)
    assert not bad["ok"] and "unknown query" in bad["error"]
    d = agent.dispatch("draft_message", json.dumps({"to": "my manager", "subject": "VPN", "body": "INC-2041"}),
                       None, toolbox)
    assert d["ok"] and d["result"]["sent"] is False


def test_t2_subscribe_is_labelled_audited_and_undoable(toolbox):
    out = agent.dispatch("subscribe_incident", json.dumps({"incident": "INC-2041"}), None, toolbox)
    assert out["ok"] and out["result"]["label"] == "agent-created"
    assert toolbox.subscriptions("priya") == [{"incident": "INC-2041", "label": "agent-created"}]
    assert toolbox.guard.undo(out["result"]["action_id"], "priya")["ok"]
    assert toolbox.subscriptions("priya") == []
    assert [e["event"] for e in toolbox.guard.audit("priya")] == ["done", "undone"]


def test_agent_loop_offers_the_toolbox_and_obeys_the_tiers(toolbox):
    s = settings()
    live = scripted(tool_call('{"incident": "INC-2041"}', name="subscribe_incident"),
                    tool_call('{"incident": "INC-2041"}', name="subscribe_incident", id="c2"),   # a retrying model
                    tool_call("{}", name="reset_mfa", id="c3"),
                    answer("You are subscribed to INC-2041. I can't reset MFA; the service desk can."))
    sent = []

    def recording(req):
        sent.append([t["function"]["name"] for t in req["tools"]])
        return live(req)
    out = agent.run("Tell me when the VPN is fixed, and reset my MFA", A.Adapter("live", live=recording),
                    Budget(1.0, s.max_tokens_per_call), s, toolbox=toolbox)
    assert out["stop_reason"] == "answered"
    assert [c["ok"] for c in out["tool_calls"]] == [True, True, False]
    assert sent[0] == [t["function"]["name"] for t in tools.SPECS] + ["draft_message", "subscribe_incident", "query_data"]
    assert len(toolbox.subscriptions("priya")) == 1 and len(toolbox.guard.actions("priya")) == 1
