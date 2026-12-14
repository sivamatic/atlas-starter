"""The provider adapter: the only module that talks to a model provider.

A **provider** is the company or server that runs the model (for example a hosted API or Ollama).
An **adapter** is a small layer that hides the provider's details from the rest of the code.

Modes (set with the LLM_MODE environment variable):
  live    Call the provider.
  record  Call the provider and save the response to the recordings file.
  replay  Return the saved response. Never touch the network. A missing recording is an error.
  stub    A **deterministic** offline stand-in (stub_model.py) for evals and demos.
          Deterministic means the same input always gives the same output. It is not a model.

Every response is **normalised**, which means turned into this one shape, whatever the provider:
  {"text": str, "tool_calls": [{"id", "name", "arguments"}], "usage": {"input_tokens", "output_tokens"}}
Same design as the browser lab "Record, replay and the provider adapter" (Unit 0, lesson 3).
"""
import hashlib
import json
import urllib.error
import urllib.request
from pathlib import Path

VERSION = "0.6.0"
# Some sites, the course proxy among them (Cloudflare), refuse the default "Python-urllib/3.x" User-Agent
# with HTTP 403. Name the client honestly instead: it is also what the provider sees in its logs.
USER_AGENT = "atlas-starter/%s (+https://github.com/sivamatic/atlas-starter)" % VERSION


class ProviderError(Exception):
    """The provider failed (network error, HTTP 429 "too many requests", or an HTTP 5xx server error).

    The caller decides whether to try again or use a fallback.
    """

    def __init__(self, message: str, status: int | None = None):
        super().__init__(message)
        self.status = status


class ReplayMiss(Exception):
    """Replay mode found no recording for this request.

    Fix it by recording again on purpose. Never switch to live calls without telling anyone.
    """


def request_key(req: dict) -> str:
    """A short, stable key for one request, used to find its recording.

    It is a hash of the parts that matter: model, messages, tools and token cap.
    The same request always gives the same key.
    """
    material = {k: req.get(k) for k in ("model", "messages", "tools", "max_tokens")}
    blob = json.dumps(material, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()[:16]


def load_tape(path: Path) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8")) if Path(path).exists() else {}


def save_tape(path: Path, tape: dict) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(tape, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


class Adapter:
    def __init__(self, mode: str, live=None, tape: dict | None = None, tape_path: Path | None = None):
        if mode not in ("live", "record", "replay"):
            raise ValueError("LLM_MODE must be live, record or replay, got " + repr(mode))
        self.mode = mode
        self.live = live
        self.tape = tape if tape is not None else (load_tape(tape_path) if tape_path else {})
        self.tape_path = tape_path

    def complete(self, req: dict) -> dict:
        """Return a normalised response for req according to the mode.

        The "tape" is the dict of saved recordings, keyed by request_key(req).

        replay: Return self.tape[key]["response"].
                If the key is missing, raise ReplayMiss(key).
                Never call self.live in replay mode.
        live:   Return self.live(req).
        record: 1. Call res = self.live(req).
                2. Store {"note": <last user message>, "response": res} in the tape under the key.
                3. If there is a tape_path, save the tape.
                4. Return res.
        """
        key = request_key(req)
        if self.mode == "replay":
            if key not in self.tape:
                raise ReplayMiss(key)
            return self.tape[key]["response"]
        res = self.live(req)
        if self.mode == "record":
            user = [m.get("content", "") for m in req.get("messages", []) if m.get("role") == "user"]
            self.tape[key] = {"note": user[-1] if user else "", "response": res}
            if self.tape_path:
                save_tape(self.tape_path, self.tape)
        return res

    def configured(self) -> bool:
        return bool(self.tape) if self.mode == "replay" else self.live is not None


def openai_compatible(base_url: str, api_key: str = "", timeout: float = 60.0):
    """Build a live() function for any OpenAI-compatible /chat/completions endpoint.

    Examples of such endpoints: Ollama, vLLM and many hosted APIs.
    It uses plain HTTP and no vendor **SDK** (a provider's own Python library).
    So you can change provider by changing configuration, not code.
    """
    def live(req: dict) -> dict:
        body = json.dumps({**req, "stream": False}).encode("utf-8")
        headers = {"Content-Type": "application/json", "User-Agent": USER_AGENT}
        if api_key:
            headers["Authorization"] = "Bearer " + api_key
        http = urllib.request.Request(base_url + "/chat/completions", data=body, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(http, timeout=timeout) as r:
                data = json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            raise ProviderError("provider returned HTTP %d" % e.code, e.code) from e
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            raise ProviderError("provider unreachable: %s" % e) from e
        msg = data["choices"][0]["message"]
        calls = [{"id": c.get("id") or "call_%d" % i, "name": c["function"]["name"],
                  "arguments": c["function"].get("arguments") if isinstance(c["function"].get("arguments"), str)
                  else json.dumps(c["function"].get("arguments") or {})}
                 for i, c in enumerate(msg.get("tool_calls") or [])]
        u = data.get("usage") or {}
        return {"text": msg.get("content") or "", "tool_calls": calls,
                "usage": {"input_tokens": u.get("prompt_tokens", 0), "output_tokens": u.get("completion_tokens", 0)}}
    return live


def from_settings(s) -> Adapter:
    if s.llm_mode == "stub":
        from . import stub_model
        return Adapter("live", live=stub_model.complete)
    live = openai_compatible(s.base_url, s.api_key) if s.base_url else None
    if s.llm_mode != "replay" and live is None:
        raise ValueError("LLM_BASE_URL is required when LLM_MODE is " + s.llm_mode)
    return Adapter(s.llm_mode, live=live, tape_path=s.recordings)
