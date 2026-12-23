"""The autonomy policy: how much the agent may do without asking a person (agents milestone, live week 3).

Every action the agent can take sits in one **risk tier**. The tier decides what happens when the model calls it:

  T0  read                          auto       check_status, search_tickets, query_data
  T1  draft                         auto       draft_message. Atlas writes the text; a PERSON sends it
  T2  low-risk, reversible write    auto       subscribe_incident. Only with the five guardrails below
  T3  consequential                 approval   propose_ticket. A person says yes first (agent.ApprovalGate)
  T4  forbidden                     refused    reset_mfa, change_group_membership, delete_ticket, anything unknown

The five T2 guardrails (Guardrails.run):
  1. **Idempotency key**  the same action with the same arguments for the same person runs once, however often
                          the model asks (retries, loops, a double-click).
  2. **Rate limit**       at most N runs per person per window, so a looping model cannot flood a system.
  3. **Audit**            every run, replay, refusal and undo is a row: who, what, when, result.
  4. **Label**            everything the agent writes is marked "agent-created", so people can find and review it.
  5. **Undo**             every T2 action has an undo. If it can't be undone, it is not T2.

How the current ticket flow maps onto the tiers (see also tickets.py):
  - propose_ticket is T3. The agent may only ASK; ApprovalGate asks the person in the chat, and on yes a DRAFT
    is saved. The ticket itself is created only when the requester approves the draft with an Idempotency-Key
    (TicketService.approve, week 5). A ticket pages a human team and starts an SLA clock, so it is consequential.
  - search_tickets is T0: it reads the caller's own drafts.

**Deny by default**: an action that is not in the policy is T4. A data dir's policy.yaml can add actions
(an industry pack's own tools) and make built-in ones stricter, never looser.

Real systems that work this way: AWS Bedrock Agents "user confirmation" before an action group runs,
Azure SRE Agent's review vs autonomous modes, ServiceNow and PagerDuty auto-creating and grouping incidents
while a person still owns the incident (see Unit 2, the autonomy policy lesson).
"""
import hashlib
import json
import time
import uuid
from dataclasses import dataclass
from pathlib import Path

TIERS = ("T0", "T1", "T2", "T3", "T4")
OUTCOME = {"T0": "auto", "T1": "auto", "T2": "auto", "T3": "needs-approval", "T4": "refused"}
LABEL = "agent-created"

RATE_LIMITED = "rate limited: you already did this %d times in the last %d minutes. Tell the person to wait or ask the service desk."
IN_PROGRESS = "the same action is already running for this person; do not call it again."
ACTION_FAILED = "the action failed, so nothing was changed. Tell the person to try again later."


@dataclass(frozen=True)
class Rule:
    tier: str
    why: str = ""
    max_per_window: int = 5       # T2 rate limit: at most this many runs ...
    window_s: int = 3600          # ... per person in this many seconds


# The tiers Atlas's own tools are built with. A data dir's policy.yaml may raise these, never lower them.
BUILTIN = {
    "check_status": Rule("T0", "reads the public service status page"),
    "search_tickets": Rule("T0", "reads the caller's own ticket drafts"),
    "query_data": Rule("T0", "named read-only queries on a read-only database"),
    "draft_message": Rule("T1", "returns text for a person to send"),
    "subscribe_incident": Rule("T2", "follows an incident's updates; undo is one click"),
    "propose_ticket": Rule("T3", "a ticket pages a human team; the requester approves it"),
}


class PolicyError(ValueError):
    """policy.yaml is malformed or tries to loosen a built-in tier."""


class Policy:
    def __init__(self, rules: dict, source: str = "built-in"):
        self.rules, self.source = dict(rules), source

    def rule(self, action: str) -> Rule:
        """The rule for action. Unknown actions are T4: deny by default."""
        return self.rules.get(action) or Rule("T4", "not in the autonomy policy (deny by default)")

    def tier(self, action: str) -> str:
        return self.rule(action).tier

    def outcome(self, action: str) -> str:
        """auto | needs-approval | refused."""
        return OUTCOME[self.tier(action)]

    def table(self) -> list[dict]:
        """The policy as rows, for reports and the README: action, tier, outcome, why."""
        return [{"action": a, "tier": r.tier, "outcome": OUTCOME[r.tier], "why": r.why}
                for a, r in sorted(self.rules.items())]


def load(data_dir=None) -> Policy:
    """BUILTIN, plus <data_dir>/policy.yaml if it exists."""
    rules = dict(BUILTIN)
    path = Path(data_dir) / "policy.yaml" if data_dir else None
    if path is None or not path.exists():
        return Policy(rules)
    import yaml
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(raw, dict) or not isinstance(raw.get("actions", {}), dict):
        raise PolicyError("%s: expected a mapping with an 'actions' mapping" % path)
    for action, spec in (raw.get("actions") or {}).items():
        if not isinstance(spec, dict) or spec.get("tier") not in TIERS:
            raise PolicyError("%s: %s needs tier: one of %s" % (path, action, ", ".join(TIERS)))
        extra = set(spec) - {"tier", "why", "rate_limit"}
        if extra:
            raise PolicyError("%s: %s has unknown keys %s" % (path, action, sorted(extra)))
        limit = spec.get("rate_limit") or {}
        rule = Rule(spec["tier"], str(spec.get("why", "")), int(limit.get("max", 5)), int(limit.get("per_s", 3600)))
        if rule.max_per_window < 1 or rule.window_s < 1:
            raise PolicyError("%s: %s rate_limit needs max >= 1 and per_s >= 1" % (path, action))
        floor = BUILTIN.get(action)
        if floor and TIERS.index(rule.tier) < TIERS.index(floor.tier):
            raise PolicyError("%s: %s is %s in Atlas; a data dir may make it stricter, not looser (%s)"
                              % (path, action, floor.tier, rule.tier))
        rules[action] = rule
    return Policy(rules, str(path))


# ---- T2 guardrails -------------------------------------------------------------------------------

SCHEMA = [
    """CREATE TABLE IF NOT EXISTS agent_actions (
        id TEXT PRIMARY KEY, idempotency_key TEXT UNIQUE NOT NULL, actor TEXT NOT NULL, action TEXT NOT NULL,
        args TEXT NOT NULL, result TEXT NOT NULL, label TEXT NOT NULL, status TEXT NOT NULL,
        created_at DOUBLE PRECISION NOT NULL)""",
    """CREATE TABLE IF NOT EXISTS agent_audit (
        seq BIGINT NOT NULL, at DOUBLE PRECISION NOT NULL, actor TEXT NOT NULL, action TEXT NOT NULL,
        event TEXT NOT NULL, action_id TEXT, detail TEXT NOT NULL)""",
]


def idempotency_key(actor: str, action: str, args: dict) -> str:
    """The same person + action + arguments always give the same key (key order in args does not matter)."""
    blob = json.dumps({"actor": actor, "action": action, "args": args}, sort_keys=True, ensure_ascii=False)
    return "t2-" + hashlib.sha256(blob.encode("utf-8")).hexdigest()[:32]


class Guardrails:
    """Runs T2 actions safely. db is a tickets.DB (SQLite or Postgres); its tables are created here.

    handlers maps an action name to (do, undo):
      do(actor, args) -> dict     makes the change and returns what to tell the model
      undo(actor, result) -> None reverses it, given the dict do() returned
    """

    def __init__(self, db, policy: Policy, handlers: dict, clock=time.time):
        self.db, self.policy, self.handlers, self.clock = db, policy, dict(handlers), clock
        for stmt in SCHEMA:
            self.db.run(stmt)

    def _audit(self, actor, action, event, action_id=None, detail=""):
        from .tickets import next_seq
        self.db.run("INSERT INTO agent_audit (seq, at, actor, action, event, action_id, detail) VALUES (?, ?, ?, ?, ?, ?, ?)",
                    (next_seq(), self.clock(), actor, action, event, action_id, detail))

    def audit(self, actor: str | None = None) -> list[dict]:
        sql = "SELECT actor, action, event, action_id, detail FROM agent_audit"
        rows, _ = self.db.run(sql + (" WHERE actor = ? ORDER BY seq" if actor else " ORDER BY seq"), (actor,) if actor else ())
        return [dict(zip(("actor", "action", "event", "action_id", "detail"), r)) for r in rows]

    def actions(self, actor: str) -> list[dict]:
        """Everything the agent did for this person, newest first, with its label and status (for review)."""
        rows, _ = self.db.run("SELECT id, action, args, result, label, status FROM agent_actions WHERE actor = ? "
                              "ORDER BY created_at DESC, id", (actor,))
        return [{"id": r[0], "action": r[1], "args": json.loads(r[2]), "result": json.loads(r[3]), "label": r[4],
                 "status": r[5]} for r in rows]

    def run(self, actor: str, action: str, args: dict) -> dict:
        """Run T2 action for actor. Return {"ok": True, "result": ...} or {"ok": False, "error": ...}.

        "Audit" means: self._audit(actor, action, <event>, <action id or None>, <detail>).

        Rules, in order:
          1. The action must be T2 in self.policy and have a handler. If not: return
             {"ok": False, "error": "<action> is not a T2 action"} and change nothing.
          2. key = idempotency_key(actor, action, args). Look for an agent_actions row with this key:
               status 'done'    -> audit "replayed" and return {"ok": True, "result": shown(<its result,
                                   json-decoded>, <its id>), "replayed": True}. Do NOT call do() again.
               status 'running' -> a twin request is doing it right now: return {"ok": False, "error": IN_PROGRESS}.
          3. Rate limit: count this actor's rows for this action with created_at in the last rule.window_s
             seconds (any status, so an undo does not reset the limit). If count >= rule.max_per_window:
             audit "rate_limited" and return {"ok": False, "error": RATE_LIMITED % (max, window_s // 60)}.
          4. Claim the key **atomically**: INSERT the row with id new_action_id(), the key, actor, action,
             json args, result "{}", label LABEL, status 'running', created_at self.clock().
             If the INSERT raises (the UNIQUE key: a twin got there first), return
             {"ok": False, "error": IN_PROGRESS}.
          5. result = do(actor, args). If it raises: DELETE the row, audit "failed" with the error,
             and return {"ok": False, "error": ACTION_FAILED}. Nothing stays changed.
          6. UPDATE the row: result json, status 'done'. Audit "done" with the action id. Return
             {"ok": True, "result": shown(result, id), "replayed": False}.
        """
        rule = self.policy.rule(action)
        if rule.tier != "T2" or action not in self.handlers:
            return {"ok": False, "error": "%s is not a T2 action" % action}
        key = idempotency_key(actor, action, args)
        rows, _ = self.db.run("SELECT id, result, status FROM agent_actions WHERE idempotency_key = ?", (key,))
        if rows:
            action_id, result, status = rows[0]
            if status == "done":
                self._audit(actor, action, "replayed", action_id)
                return {"ok": True, "result": shown(json.loads(result), action_id), "replayed": True}
            return {"ok": False, "error": IN_PROGRESS}
        (count,), = self.db.run("SELECT COUNT(*) FROM agent_actions WHERE actor = ? AND action = ? AND created_at > ?",
                                (actor, action, self.clock() - rule.window_s))[0]
        if count >= rule.max_per_window:
            self._audit(actor, action, "rate_limited", None, "%d in %ds" % (count, rule.window_s))
            return {"ok": False, "error": RATE_LIMITED % (rule.max_per_window, rule.window_s // 60)}
        action_id = new_action_id()
        try:  # the UNIQUE idempotency_key makes this claim atomic: of two twins, exactly one INSERT succeeds
            self.db.run("INSERT INTO agent_actions (id, idempotency_key, actor, action, args, result, label, status, created_at) "
                        "VALUES (?, ?, ?, ?, ?, '{}', ?, 'running', ?)",
                        (action_id, key, actor, action, json.dumps(args, sort_keys=True), LABEL, self.clock()))
        except Exception:
            return {"ok": False, "error": IN_PROGRESS}
        try:
            result = self.handlers[action][0](actor, args)
        except Exception as e:
            self.db.run("DELETE FROM agent_actions WHERE id = ?", (action_id,))
            self._audit(actor, action, "failed", None, str(e))
            return {"ok": False, "error": ACTION_FAILED}
        self.db.run("UPDATE agent_actions SET result = ?, status = 'done' WHERE id = ?",
                    (json.dumps(result, sort_keys=True), action_id))
        self._audit(actor, action, "done", action_id)
        return {"ok": True, "result": shown(result, action_id), "replayed": False}

    def stuck(self, older_than_s: int = 300) -> list[dict]:
        """Actions still 'running' after older_than_s: the process probably stopped before it saved the result.

        Nobody knows if the change happened, so Atlas does not run it again by itself. A person checks the other
        system, then calls resolve(). Provided, not a TODO."""
        rows, _ = self.db.run("SELECT id, actor, action, args, created_at FROM agent_actions WHERE status = 'running' "
                              "AND created_at <= ? ORDER BY created_at, id", (self.clock() - older_than_s,))
        return [{"id": r[0], "actor": r[1], "action": r[2], "args": json.loads(r[3]), "created_at": r[4]} for r in rows]

    def resolve(self, action_id: str, by: str, result: dict | None = None, older_than_s: int = 300) -> dict:
        """A person says what happened to a stuck action. Provided, not a TODO.

        result  the dict do() would have returned, if the change DID happen: a repeat is then a replay.
        None    the change did NOT happen: the key is free, and the action can run again."""
        cutoff = self.clock() - older_than_s
        rows, _ = self.db.run("SELECT actor, action FROM agent_actions WHERE id = ? AND status = 'running' "
                              "AND created_at <= ?", (action_id, cutoff))
        if not rows:
            return {"ok": False, "error": "no stuck action with this id"}
        if result is None:
            _, changed = self.db.run("DELETE FROM agent_actions WHERE id = ? AND status = 'running'", (action_id,))
        else:
            _, changed = self.db.run("UPDATE agent_actions SET result = ?, status = 'done' WHERE id = ? AND status = 'running'",
                                     (json.dumps(result, sort_keys=True), action_id))
        if not changed:   # it finished, or somebody else resolved it, in the meantime
            return {"ok": False, "error": "no stuck action with this id"}
        actor, action = rows[0]
        self._audit(actor, action, "resolved", action_id, "%s by %s" % ("not done" if result is None else "done", by))
        return {"ok": True, "result": {"action_id": action_id, "status": "released" if result is None else "done"}}

    def undo(self, action_id: str, actor: str) -> dict:
        """Undo one T2 action. Only the person it was done for may undo it. Provided, not a TODO."""
        rows, _ = self.db.run("SELECT actor, action, result, status, idempotency_key FROM agent_actions WHERE id = ?",
                              (action_id,))
        if not rows or rows[0][0] != actor:
            return {"ok": False, "error": "no such action for this person"}
        owner, action, result, status, key = rows[0]
        if status != "done":
            return {"ok": False, "error": "already " + status}
        try:
            self.handlers[action][1](actor, json.loads(result))
        except Exception as e:
            self._audit(actor, action, "undo_failed", action_id, str(e))
            return {"ok": False, "error": "undo failed; the service desk has the audit trail"}
        # Free the key, so doing the same thing again later is a new action, not a replay of the undone one.
        self.db.run("UPDATE agent_actions SET status = 'undone', idempotency_key = ? WHERE id = ?",
                    (key + ":undone:" + action_id, action_id))
        self._audit(actor, action, "undone", action_id)
        return {"ok": True, "result": {"action_id": action_id, "status": "undone"}}


def shown(result: dict, action_id: str) -> dict:
    """What the model sees after a T2 action: the result, plus the label and how to undo it."""
    return {**result, "action_id": action_id, "label": LABEL, "undo": "the person can undo this: action id " + action_id}


def new_action_id() -> str:
    return "act_" + uuid.uuid4().hex[:12]
