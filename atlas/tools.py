"""Atlas tools. Each one has an autonomy tier (atlas/policy.py, data/policy.yaml):

  check_status        T0 read. Week 0 (live week 1): the agent loop calls it.
  search_tickets      T0 read. The stdio MCP server (atlas/mcp_server.py) shares it with other agents.
  query_data          T0 read. Named, read-only queries on the data dir's db.sqlite (atlas/queries.py, live week 2).
  draft_message       T1 draft. Returns a message for a PERSON to review and send. Atlas never sends it.
  subscribe_incident  T2 reversible write. Runs at once, through policy.Guardrails (key, rate limit, audit,
                      "agent-created" label, undo).
  propose_ticket      T3 consequential. Agents milestone (live week 3): the agent may call it only through
                      agent.ApprovalGate, so nothing is written until a person approves.
The last four come in a Toolbox (bottom of this file), which the agent gets for one person.

Tools validate their own arguments and return errors as results, so a confused model
gets a chance to correct itself instead of crashing the request.
"""
import json
import re
import time
from pathlib import Path

from . import policy as policy_mod
from . import queries, telemetry
from .config import ROOT

STATUS = json.loads((ROOT / "data" / "status.json").read_text(encoding="utf-8"))

SPECS = [{
    "type": "function",
    "function": {
        "name": "check_status",
        "description": "Get the current status of an internal IT service at Meridian Systems, including known incidents and workarounds.",
        "parameters": {
            "type": "object",
            "properties": {"service": {"type": "string", "enum": sorted(STATUS)}},
            "required": ["service"],
        },
    },
}]


def check_status(service: str) -> dict:
    return {"service": service, **STATUS[service]}


def run_tool(name: str, raw_args: str) -> dict:
    """Run a tool call from the model. Always returns {"ok": True, "result": ...} or {"ok": False, "error": ...}."""
    with telemetry.span("tool.call", {"gen_ai.tool.name": name}) as sp:
        out = _run_tool(name, raw_args)
        sp.update({"atlas.tool.ok": out["ok"], "atlas.tool.error": out.get("error")})
        return out


def _run_tool(name: str, raw_args: str) -> dict:
    if name != "check_status":
        return {"ok": False, "error": "unknown tool %r; available: check_status" % name}
    try:
        args = json.loads(raw_args or "{}")
    except json.JSONDecodeError:
        return {"ok": False, "error": "arguments are not valid JSON"}
    service = args.get("service") if isinstance(args, dict) else None
    if service not in STATUS:
        return {"ok": False, "error": "service must be one of " + ", ".join(sorted(STATUS))}
    return {"ok": True, "result": check_status(service)}


# ---- Write action: propose_ticket (agents milestone) ------------------------------------

PROPOSE_SPEC = {
    "type": "function",
    "function": {
        "name": "propose_ticket",
        "description": "Draft an IT ticket for the person you are helping. A person must approve it first; "
                       "until then nothing is created. Use it only when the problem needs a human to fix it.",
        "parameters": {
            "type": "object",
            "properties": {
                "summary": {"type": "string", "description": "one line, at most 200 characters"},
                "details": {"type": "string", "description": "what happened and what was already tried"},
            },
            "required": ["summary", "details"],
        },
    },
}


def parse_proposal(raw_args: str) -> tuple[dict | None, str | None]:
    """Check propose_ticket arguments. Returns (args, None) or (None, error message for the model)."""
    try:
        args = json.loads(raw_args or "{}")
    except json.JSONDecodeError:
        return None, "arguments are not valid JSON"
    if not isinstance(args, dict):
        return None, "arguments must be a JSON object with summary and details"
    summary, details = args.get("summary"), args.get("details")
    if not isinstance(summary, str) or not summary.strip() or len(summary) > 200:
        return None, "summary must be a non-empty string of at most 200 characters"
    if not isinstance(details, str) or not details.strip() or len(details) > 4000:
        return None, "details must be a non-empty string of at most 4000 characters"
    return {"summary": summary.strip(), "details": details.strip()}, None


# ---- Read-only: search_tickets (shared over MCP) -----------------------------------------

SEARCH_TICKETS_SCHEMA = {
    "type": "object",
    "properties": {
        "query": {"type": "string", "description": "words to look for in the ticket summary or details"},
        "limit": {"type": "integer", "minimum": 1, "maximum": 20, "default": 5},
    },
    "required": ["query"],
}


def search_tickets(db, query: str, limit: int = 5, requester: str | None = None) -> list[dict]:
    """Find ticket drafts whose summary or details contain every word of query (case-insensitive).

    db is a tickets.DB. requester limits the search to one person's drafts.
    Newest first. Returns id, summary, status, ticket_id and requester, never the full details.
    """
    words = [w.lower() for w in str(query).split() if w.strip()]
    if not words:
        return []
    limit = max(1, min(int(limit), 20))
    # % and _ are LIKE wildcards. Escape them (and the escape character) so "100%" or "vpn_eu" match literally.
    like = ["%" + w.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_") + "%" for w in words]
    where = " AND ".join("(LOWER(summary) LIKE ? ESCAPE '\\' OR LOWER(details) LIKE ? ESCAPE '\\')" for _ in words)
    args = [a for w in like for a in (w, w)]
    if requester:
        where += " AND requester = ?"
        args.append(requester)
    rows, _ = db.run("SELECT id, summary, status, ticket_id, requester FROM ticket_proposals WHERE " + where
                     + " ORDER BY created_at DESC LIMIT %d" % limit, tuple(args))
    return [{"id": r[0], "summary": r[1], "status": r[2], "ticket_id": r[3], "requester": r[4]} for r in rows]


# ---- The Toolbox: query_data (T0), draft_message (T1), subscribe_incident (T2) ---------------------

INCIDENTS = sorted(set(re.findall(r"INC-\d+", json.dumps(STATUS))))

DRAFT_SPEC = {
    "type": "function",
    "function": {
        "name": "draft_message",
        "description": "Draft a short message (to the service desk, a manager or a colleague) for the person to "
                       "review and send themselves. Atlas never sends it.",
        "parameters": {
            "type": "object",
            "properties": {
                "to": {"type": "string", "description": "who it is for, e.g. 'my manager' or 'the service desk'"},
                "subject": {"type": "string", "description": "one line, at most 120 characters"},
                "body": {"type": "string", "description": "the message, at most 2000 characters"},
            },
            "required": ["to", "subject", "body"],
        },
    },
}

SUBSCRIBE_SPEC = {
    "type": "function",
    "function": {
        "name": "subscribe_incident",
        "description": "Subscribe the person to status updates for an open incident, so they hear when it is fixed. "
                       "It is labelled agent-created and they can undo it.",
        "parameters": {
            "type": "object",
            "properties": {"incident": {"type": "string", "enum": INCIDENTS}},
            "required": ["incident"],
        },
    },
}

SUBSCRIPTIONS = """CREATE TABLE IF NOT EXISTS incident_subscriptions (
    actor TEXT NOT NULL, incident TEXT NOT NULL, label TEXT NOT NULL, created_at DOUBLE PRECISION NOT NULL,
    PRIMARY KEY (actor, incident))"""


def _args(raw_args: str) -> tuple[dict | None, str | None]:
    try:
        args = json.loads(raw_args or "{}")
    except json.JSONDecodeError:
        return None, "arguments are not valid JSON"
    return (args, None) if isinstance(args, dict) else (None, "arguments must be a JSON object")


class Toolbox:
    """The tiered tools the agent gets for ONE person in ONE data dir.

    settings  config.Settings: data_dir has policy.yaml, queries.yaml and db.sqlite (the last two are optional)
    user      the identity.User the agent is helping. Their groups decide which queries they may run.
    db        a tickets.DB: the T2 audit trail and the subscriptions live there
    Only tools whose tier is T0, T1 or T2 are offered. T3 tools need an approval gate; T4 tools are never offered.
    """

    def __init__(self, settings, user, db, policy=None, catalog=None, clock=time.time):
        self.user, self.db, self.clock = user, db, clock
        self.policy = policy or policy_mod.load(settings.data_dir)
        self.catalog = catalog if catalog is not None else queries.Catalog.load(settings.data_dir)
        db.run(SUBSCRIPTIONS)
        self.guard = policy_mod.Guardrails(db, self.policy, {"subscribe_incident": (self._subscribe, self._unsubscribe)},
                                           clock)
        offered = [DRAFT_SPEC, SUBSCRIBE_SPEC] + ([self.catalog.spec()] if self.catalog and self.catalog.queries else [])
        self.specs = [s for s in offered if self.policy.tier(s["function"]["name"]) in ("T0", "T1", "T2")]
        self.names = {s["function"]["name"] for s in self.specs}

    def call(self, name: str, raw_args: str) -> dict:
        """Run one tool call. Always returns {"ok": True, "result": ...} or {"ok": False, "error": ...}."""
        if name not in self.names:
            return {"ok": False, "error": "unknown tool %r" % name}
        args, error = _args(raw_args)
        if error:
            return {"ok": False, "error": error}
        if name == "query_data":
            try:
                return {"ok": True, "result": self.catalog.run(str(args.get("query", "")), args.get("params"),
                                                               self.user.groups)}
            except queries.QueryError as e:
                return {"ok": False, "error": str(e)}
        if name == "draft_message":
            return self._draft(args)
        incident = args.get("incident")
        if incident not in INCIDENTS:
            return {"ok": False, "error": "incident must be one of " + ", ".join(INCIDENTS)}
        return self.guard.run(self.user.id, name, {"incident": incident})

    def _draft(self, args: dict) -> dict:
        """T1: build the text and hand it back. Nothing is sent and nothing is stored."""
        to, subject, body = (str(args.get(k, "")).strip() for k in ("to", "subject", "body"))
        if not to or not subject or not body or len(subject) > 120 or len(body) > 2000:
            return {"ok": False, "error": "to, subject (at most 120 characters) and body (at most 2000) are required"}
        return {"ok": True, "result": {"draft": {"to": to, "subject": subject, "body": body}, "sent": False,
                                       "note": "a draft: show it to the person; they send it themselves"}}

    def _subscribe(self, actor: str, args: dict) -> dict:
        rows, _ = self.db.run("SELECT label FROM incident_subscriptions WHERE actor = ? AND incident = ?",
                              (actor, args["incident"]))
        if rows:   # subscribed already (perhaps by hand): nothing to change, and nothing for undo to remove
            return {"incident": args["incident"], "subscribed": True, "changed": False}
        self.db.run("INSERT INTO incident_subscriptions (actor, incident, label, created_at) VALUES (?, ?, ?, ?)",
                    (actor, args["incident"], policy_mod.LABEL, self.clock()))
        return {"incident": args["incident"], "subscribed": True, "changed": True}

    def _unsubscribe(self, actor: str, result: dict) -> None:
        if result.get("changed"):   # undo only what the agent did, never a subscription the person made
            self.db.run("DELETE FROM incident_subscriptions WHERE actor = ? AND incident = ? AND label = ?",
                        (actor, result["incident"], policy_mod.LABEL))

    def subscriptions(self, actor: str) -> list[dict]:
        rows, _ = self.db.run("SELECT incident, label FROM incident_subscriptions WHERE actor = ? ORDER BY incident", (actor,))
        return [{"incident": r[0], "label": r[1]} for r in rows]
