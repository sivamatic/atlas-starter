"""A small MCP server over stdio, so other agents (VS Code, Claude Desktop, your own) can use Atlas tools.

**MCP** (Model Context Protocol) is a standard way for an AI app to find and call tools that live in
another process. Over **stdio**, the app starts this program and they talk through stdin and stdout:
one JSON-RPC 2.0 message per line. Nothing else may be printed to stdout; logs go to stderr.

Tools it shares (both read-only):
  search_tickets   find ticket drafts by words in the summary or details (your own drafts only)
  check_status     the status of an internal IT service

Methods it answers: initialize, notifications/initialized, ping, tools/list, tools/call.
This is the minimum the spec needs for a tools-only server. It uses no SDK, so you can read all of it.
Spec: https://modelcontextprotocol.io/specification/2025-06-18 (basic/lifecycle, basic/transports, server/tools)

Run it (the client usually does this for you):
  python -m atlas.mcp_server --user priya

Example VS Code entry (.vscode/mcp.json):
  {"servers": {"atlas": {"type": "stdio", "command": "python", "args": ["-m", "atlas.mcp_server", "--user", "priya"]}}}

Tickets come from ATLAS_DB_URL (Postgres, or sqlite:///path). With no ATLAS_DB_URL the store is empty.
"""
import argparse
import io
import json
import sys

from . import config, identity, tickets, tools

PROTOCOL_VERSIONS = ("2025-06-18", "2025-03-26", "2024-11-05")   # newest first
SERVER_INFO = {"name": "atlas", "version": "0.6.0"}

PARSE_ERROR, INVALID_REQUEST, METHOD_NOT_FOUND, INVALID_PARAMS, INTERNAL_ERROR = -32700, -32600, -32601, -32602, -32603


class Server:
    def __init__(self, db, user):
        self.db, self.user = db, user
        self.tools = {
            "search_tickets": {
                "description": "Search the ticket drafts of %s by words in the summary or details. Read-only." % user.id,
                "inputSchema": tools.SEARCH_TICKETS_SCHEMA,
                "run": lambda a: {"tickets": tools.search_tickets(self.db, a["query"], a.get("limit", 5), requester=self.user.id)},
            },
            "check_status": {
                "description": tools.SPECS[0]["function"]["description"],
                "inputSchema": tools.SPECS[0]["function"]["parameters"],
                "run": lambda a: tools.check_status(a["service"]) if a.get("service") in tools.STATUS
                else _tool_error("service must be one of " + ", ".join(sorted(tools.STATUS))),
            },
        }

    def handle(self, msg) -> dict | None:
        """Answer one JSON-RPC message. Returns the response, or None for a notification.

        A bug in this server must not kill the connection: it becomes a -32603 internal error for that request.
        """
        try:
            return self._handle(msg)
        except Exception as e:
            print("atlas-mcp: internal error: %s: %s" % (type(e).__name__, e), file=sys.stderr)
            mid = msg.get("id") if isinstance(msg, dict) else None
            return None if isinstance(msg, dict) and "id" not in msg else _error(mid, INTERNAL_ERROR, "internal error")

    def _handle(self, msg) -> dict | None:
        if not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0" or not isinstance(msg.get("method"), str):
            return _error(msg.get("id") if isinstance(msg, dict) else None, INVALID_REQUEST, "not a JSON-RPC 2.0 request")
        if "id" not in msg:
            return None   # a notification, such as notifications/initialized: never answered
        mid, method, params = msg["id"], msg["method"], msg.get("params")
        if params is None:
            params = {}
        if not isinstance(params, dict):
            return _error(mid, INVALID_PARAMS, "params must be an object")
        if method == "initialize":
            asked = params.get("protocolVersion")
            return _result(mid, {"protocolVersion": asked if asked in PROTOCOL_VERSIONS else PROTOCOL_VERSIONS[0],
                                 "capabilities": {"tools": {"listChanged": False}},
                                 "serverInfo": SERVER_INFO})
        if method == "ping":
            return _result(mid, {})
        if method == "tools/list":
            return _result(mid, {"tools": [{"name": n, "description": t["description"], "inputSchema": t["inputSchema"]}
                                           for n, t in self.tools.items()]})
        if method == "tools/call":
            name, args = params.get("name"), params.get("arguments") or {}
            if name not in self.tools:
                return _error(mid, INVALID_PARAMS, "unknown tool %r" % name)
            if not isinstance(args, dict):
                return _error(mid, INVALID_PARAMS, "arguments must be an object")
            missing = [k for k in self.tools[name]["inputSchema"].get("required", []) if k not in args]
            if missing:
                return _result(mid, _content(_tool_error("missing argument: " + ", ".join(missing))))
            try:
                return _result(mid, _content(self.tools[name]["run"](args)))
            except Exception as e:  # a tool failure is a result the model can read, not a protocol error
                print("atlas-mcp: %s failed: %s" % (name, e), file=sys.stderr)
                return _result(mid, _content(_tool_error("%s failed: %s" % (name, type(e).__name__))))
        return _error(mid, METHOD_NOT_FOUND, "method not found: " + method)


class _ToolError(dict):
    pass


def _tool_error(text: str) -> dict:
    return _ToolError(error=text)


def _content(out: dict) -> dict:
    return {"content": [{"type": "text", "text": json.dumps(out, ensure_ascii=False)}],
            "structuredContent": dict(out), "isError": isinstance(out, _ToolError)}


def _result(mid, result: dict) -> dict:
    return {"jsonrpc": "2.0", "id": mid, "result": result}


def _error(mid, code: int, message: str) -> dict:
    return {"jsonrpc": "2.0", "id": mid, "error": {"code": code, "message": message}}


def serve(server: Server, stdin=None, stdout=None) -> None:
    """Read one JSON message per line from stdin and write each answer as one line to stdout."""
    # MCP stdio messages are UTF-8. The console default (for example cp1252 on Windows) would garble other text.
    stdin = stdin or io.TextIOWrapper(sys.stdin.buffer, encoding="utf-8", errors="replace")
    stdout = stdout or io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", newline="\n")
    for line in stdin:
        if not line.strip():
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            reply = _error(None, PARSE_ERROR, "invalid JSON")
        else:
            reply = server.handle(msg)
        if reply is not None:
            stdout.write(json.dumps(reply, ensure_ascii=False) + "\n")
            stdout.flush()


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Atlas MCP server (stdio)")
    p.add_argument("--user", required=True, help="the user whose ticket drafts search_tickets may read, e.g. priya")
    a = p.parse_args(argv)
    s = config.load()
    user = identity.lookup(identity.load_directory(s.data_dir / "users.json"), a.user)
    if user is None:
        print("atlas-mcp: unknown user %r; see %s" % (a.user, s.data_dir / "users.json"), file=sys.stderr)
        return 2
    serve(Server(tickets.DB(s.db_url), user))
    return 0


if __name__ == "__main__":
    sys.exit(main())
