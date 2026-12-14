"""The Atlas agent loop: one bounded agent, with one write action behind an approval step.

**Bounded** means the loop has hard limits on steps and cost.
Each step works like this:
  1. Ask the model what to do.
  2. Run the tools it asks for.
  3. Give the results back to the model.
The loop repeats until the model answers or a limit stops it.

Production code always needs these limits.
A confused model that keeps calling tools must stop, and the cost must stay capped.

Read-only tools (check_status) run at once. A **write action** (propose_ticket) changes data,
so it goes through an ApprovalGate: a person says yes or no first, and it runs at most once per request.

Which tool runs how is decided by the **autonomy policy** (atlas/policy.py): T0 read and T1 draft run at once,
T2 reversible writes run through guardrails, T3 needs a person's approval (the gate), T4 is always refused.
dispatch() applies it to every tool call, so the model cannot skip a tier.
"""
import json

from . import policy as policy_mod
from . import telemetry
from .budget import cost_usd
from .tools import PROPOSE_SPEC, SPECS, parse_proposal, run_tool

SYSTEM = ("You are Atlas, the IT help assistant for Meridian Systems. "
          "When someone reports a problem with a service, call check_status first. "
          "Then answer in two or three plain sentences and mention any incident number.")

DECLINED = "declined: the person did not approve this ticket, so nothing was created. Do not ask again in this conversation."
ONE_TICKET = "only one ticket per request: a ticket was already proposed in this conversation. Tell the person what happened."
PROPOSE_FAILED = "the ticket draft could not be saved, so nothing was created. Tell the person to try again later."
REFUSED = "refused: %s is not something Atlas may do (autonomy tier T4). Tell the person who can help instead."
NEEDS_APPROVAL = "%s needs a person's approval first (autonomy tier T3) and there is no approval step here, so nothing was done."
BUILTIN_POLICY = policy_mod.load(None)


class ApprovalGate:
    """Holds the propose_ticket write action until a person approves it.

    tickets  a tickets.TicketService. Its propose() writes a draft for user.
    user     the identity.User the agent is helping.
    approve  approve(name, args) -> bool. The human in the loop: a prompt in the CLI, a button in a UI.
             args is the checked dict {"summary", "details"}.
    """
    names = {"propose_ticket"}
    specs = [PROPOSE_SPEC]

    def __init__(self, tickets, user, approve):
        self.tickets, self.user, self.approve = tickets, user, approve
        self.decided = None   # the result of the first decision in this request, approved or declined
        self.asks = 0         # how many times the person was asked
        self.args = None      # the checked arguments of the first decided call

    def call(self, name: str, raw_args: str) -> dict:
        """Run a gated tool call. Return {"ok": True, "result": ...} or {"ok": False, "error": ...}.

        Rules, in order:
          1. Check the arguments with parse_proposal(raw_args).
             Bad arguments: return {"ok": False, "error": <the message>}. Do not ask the person.
          2. If self.decided is already set (an earlier call in this request was approved or declined):
             same args as that first call (self.args) -> return self.decided again;
             different args -> return {"ok": False, "error": ONE_TICKET}.
             Either way, do not ask again and do not create a second draft. That is "exactly once".
          3. Save args in self.args. Add 1 to self.asks and call self.approve(name, args).
             If it returns anything but True, or raises, the answer is no:
             decided = {"ok": False, "error": DECLINED}. Nothing is written.
          4. If it returns True: draft = self.tickets.propose(self.user, args["summary"], args["details"]).
             decided = {"ok": True, "result": {"proposal_id": draft["id"], "status": draft["status"]}}.
             If propose() raises (database down, for example): decided = {"ok": False, "error": PROPOSE_FAILED}.
             Do not retry: the person approved one attempt, not a loop.
          5. Save it in self.decided and return it.
        """
        args, error = parse_proposal(raw_args)
        if error:
            return {"ok": False, "error": error}
        if self.decided is not None:
            return self.decided if args == self.args else {"ok": False, "error": ONE_TICKET}
        self.args = args
        self.asks += 1
        try:
            yes = self.approve(name, args) is True
        except Exception:  # an approval screen that crashes is a "no", never a silent "yes"
            yes = False
        if not yes:
            self.decided = {"ok": False, "error": DECLINED}
        else:
            try:
                draft = self.tickets.propose(self.user, args["summary"], args["details"])
                self.decided = {"ok": True, "result": {"proposal_id": draft["id"], "status": draft["status"]}}
            except Exception:
                self.decided = {"ok": False, "error": PROPOSE_FAILED}
        return self.decided


def dispatch(name: str, raw_args: str, gate: ApprovalGate | None = None, toolbox=None) -> dict:
    """Send one tool call to the right place, by its autonomy tier. Provided, not a TODO.

      T4 (or not in the policy at all)  refused. Nothing runs.
      T3                                the approval gate. No gate means refused: the model can't skip approval.
      T0, T1, T2                        the toolbox (T2 goes through policy.Guardrails there), else run_tool().
    The policy is the toolbox's (built-in tiers + <data_dir>/policy.yaml), or the built-in one without a toolbox.
    """
    rules = toolbox.policy if toolbox is not None else BUILTIN_POLICY
    tier = rules.tier(name)
    if tier == "T4":
        known = name in rules.rules
        with telemetry.span("tool.call", {"gen_ai.tool.name": name, "atlas.tool.tier": tier}) as sp:
            out = {"ok": False, "error": REFUSED % name if known else
                   "unknown tool %r: it is not in the autonomy policy, so it is refused (deny by default)" % name}
            sp.update({"atlas.tool.ok": False, "atlas.tool.error": out["error"]})
            return out
    if tier == "T3":
        with telemetry.span("tool.call", {"gen_ai.tool.name": name, "atlas.tool.approval": True, "atlas.tool.tier": tier}) as sp:
            out = gate.call(name, raw_args) if gate is not None and name in gate.names else \
                {"ok": False, "error": NEEDS_APPROVAL % name}
            sp.update({"atlas.tool.ok": out["ok"], "atlas.tool.error": out.get("error")})
            return out
    if toolbox is not None and name in toolbox.names:
        with telemetry.span("tool.call", {"gen_ai.tool.name": name, "atlas.tool.tier": tier}) as sp:
            out = toolbox.call(name, raw_args)
            sp.update({"atlas.tool.ok": out["ok"], "atlas.tool.error": out.get("error")})
            return out
    return run_tool(name, raw_args)


def run(message: str, adapter, budget, settings, gate: ApprovalGate | None = None, toolbox=None) -> dict:
    """Run one request through the loop and return a dict like this:

    {"answer": str | None,
     "stop_reason": "answered" | "max_steps" | "repeated",
     "steps": int,
     "tool_calls": [{"name", "ok"}],
     "cost_usd": float,
     "handoff"?: {"expected", "saw", "tried"}}      ("?" means the key is only there sometimes)

    Rules:
      - At most settings.max_steps model calls. If the limit is hit, return
        stop_reason "max_steps" and answer None.
      - Call budget.authorize(settings.max_tokens_per_call) before every model call
        and budget.record(cost) after it.
      - The tools you offer the model are SPECS, plus gate.specs when there is a gate, plus toolbox.specs
        when there is a toolbox (a tools.Toolbox). Without either, send SPECS exactly: the recordings in
        recordings/tape.json match on it.
      - Run every tool call with dispatch(name, arguments, gate, toolbox). It applies the autonomy policy.
      - A failing tool call is returned to the model as a result, never raised.
      - Stretch (optional, turned on by ATLAS_STOP_ON_REPEAT=1): the model may ask for exactly
        the same tool calls as in the previous step. Then stop with stop_reason "repeated".
      - Every "max_steps" or "repeated" stop returns a hand-off note for the person who takes over.
    """
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": message}]
    tools = SPECS + (gate.specs if gate is not None else []) + (toolbox.specs if toolbox is not None else [])
    calls, total, steps, last = [], 0.0, 0, None
    while steps < settings.max_steps:
        budget.authorize(settings.max_tokens_per_call)
        res = adapter.complete({"model": settings.model, "messages": messages, "tools": tools,
                                "max_tokens": settings.max_tokens_per_call})
        steps += 1
        cost = cost_usd(res.get("usage", {}), settings.price_in_per_m, settings.price_out_per_m)
        budget.record(cost)
        total += cost
        if not res.get("tool_calls"):
            return {"answer": res.get("text", ""), "stop_reason": "answered", "steps": steps,
                    "tool_calls": calls, "cost_usd": total}
        asked = [(c["name"], c["arguments"]) for c in res["tool_calls"]]
        if settings.stop_on_repeat and asked == last:
            return {"answer": None, "stop_reason": "repeated", "steps": steps, "tool_calls": calls,
                    "cost_usd": total, "handoff": _handoff("repeated", steps, asked, calls)}
        last = asked
        messages.append({"role": "assistant", "content": res.get("text", ""),
                         "tool_calls": [{"id": c["id"], "type": "function",
                                         "function": {"name": c["name"], "arguments": c["arguments"]}}
                                        for c in res["tool_calls"]]})
        for c in res["tool_calls"]:
            out = dispatch(c["name"], c["arguments"], gate, toolbox)
            calls.append({"name": c["name"], "ok": out["ok"]})
            messages.append({"role": "tool", "tool_call_id": c["id"], "content": json.dumps(out)})
    return {"answer": None, "stop_reason": "max_steps", "steps": steps, "tool_calls": calls, "cost_usd": total,
            "handoff": _handoff("max_steps", steps, last, calls)}


def _handoff(reason: str, steps: int, asked, calls) -> dict:
    """The three-line note a person reads when the agent gives up: expected, saw, tried."""
    saw = ("the same tool call twice in a row: " if reason == "repeated" else "still calling tools after %d steps: " % steps)
    saw += ", ".join("%s(%s)" % (n, a) for n, a in (asked or [])) or "no tool call"
    return {"expected": "a final answer within %d steps" % steps if reason == "max_steps" else "a new tool call or a final answer",
            "saw": saw,
            "tried": "%d model calls; tools: %s" % (steps, ", ".join("%s %s" % (c["name"], "ok" if c["ok"] else "failed")
                                                                  for c in calls) or "none")}
