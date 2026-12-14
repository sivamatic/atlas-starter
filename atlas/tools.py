"""Atlas tools.

  check_status     read-only. Week 0 (live week 1): the agent loop calls it.
  propose_ticket   a write action. Agents milestone (live week 3): the agent may call it only through
                   agent.ApprovalGate, so nothing is written until a person approves.
  search_tickets   read-only. The stdio MCP server (atlas/mcp_server.py) shares it with other agents.

Tools validate their own arguments and return errors as results, so a confused model
gets a chance to correct itself instead of crashing the request.
"""
import json
from pathlib import Path

from . import telemetry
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
