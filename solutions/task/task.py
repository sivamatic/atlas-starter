"""Bring your own task: structured output you can trust (POST /v1/task).

A **task** is one job you want a model to do on a piece of text, with an answer in a fixed shape.
For example: read a help desk ticket and return its type, urgency and a one-line summary.
Each task is a folder:

  tasks/<name>/schema.json     the shape of a correct answer, as a JSON Schema
  tasks/<name>/prompt.txt      what the job is, in plain words
  tasks/<name>/examples.jsonl  a few solved examples, one JSON object per line: {"input": "...", "output": {...}}
  tasks/<name>/tape.json       recordings for LLM_MODE=replay (made with LLM_MODE=record)

The flow:
  1. load() reads the folder and checks every example against the schema.
  2. build_messages() writes the prompt: the job, the schema, then the examples as **few-shot** turns
     (solved user/assistant pairs the model copies the pattern from), then the new input.
  3. One model call through the adapter, behind the budget guard.
  4. validate() parses the reply as JSON and checks it against the schema.
  5. If it is not valid, retry ONCE and tell the model exactly what was wrong.
  6. If the retry is not valid either, fail loudly: raise TaskFailed. The API turns it into HTTP 422.
     Never return an answer that does not match the schema.

Why "prompt-instructed JSON" and not the provider's JSON mode:
  Some providers accept response_format={"type": "json_schema", ...} and constrain the output for you.
  The course lab proxy passes response_format through, but whether the model behind it (deepseek.v3.2)
  honours a JSON schema is not documented, and Ollama and other providers differ.
  Asking for JSON in the prompt and validating the reply works with every model.
  Validation stays even if you turn on a JSON mode: it is the check you can trust.

Words used above:
  **JSON Schema**  A standard way to describe a JSON shape: types, required fields, allowed values.
"""
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal, Optional

from pydantic import ConfigDict, Field, ValidationError, create_model

from .budget import cost_usd
from .config import ROOT

TASKS_DIR = ROOT / "tasks"
NAME = re.compile(r"^[a-z0-9][a-z0-9-]{0,62}$")
FENCE = re.compile(r"^```(?:json)?\s*(.*?)\s*```$", re.S)


def _no_constants(name: str):
    raise ValueError("%s is not allowed: JSON numbers must be finite" % name)


def parse_json(text: str):
    """json.loads, but NaN, Infinity and -Infinity are errors. Python accepts them; standard JSON does not."""
    return json.loads(text, parse_constant=_no_constants)


class TaskNotFound(Exception):
    """No task folder with this name."""


class TaskFailed(Exception):
    """The model did not produce a valid answer, even after one retry."""

    def __init__(self, error: str, attempts: int, raw: str, cost: float = 0.0):
        super().__init__(error)
        self.error, self.attempts, self.raw, self.cost = error, attempts, raw, cost


@dataclass
class Task:
    name: str
    dir: Path
    schema: dict
    prompt: str
    examples: list[dict]
    model: type = field(repr=False, default=None)


# ---- JSON Schema -> pydantic model (provided) ----------------------------------------
# Supports the parts of JSON Schema a task needs: object, string, integer, number, boolean, array,
# enum, required, null in a type list, minLength/maxLength/pattern, minimum/maximum, minItems/maxItems.

def _field_type(spec: dict, name: str):
    if "enum" in spec:
        return Literal[tuple(spec["enum"])], {}
    types = spec.get("type", "string")
    types = types if isinstance(types, list) else [types]
    nullable = "null" in types
    kind = next((t for t in types if t != "null"), "string")
    limits = {}
    if kind == "string":
        py = str
        limits = {k2: spec[k1] for k1, k2 in (("minLength", "min_length"), ("maxLength", "max_length"),
                                              ("pattern", "pattern")) if k1 in spec}
    elif kind in ("integer", "number"):
        py = int if kind == "integer" else float
        limits = {k2: spec[k1] for k1, k2 in (("minimum", "ge"), ("maximum", "le")) if k1 in spec}
    elif kind == "boolean":
        py = bool
    elif kind == "array":
        item, _ = _field_type(spec.get("items", {}), name + "_item")
        py = list[item]
        limits = {k2: spec[k1] for k1, k2 in (("minItems", "min_length"), ("maxItems", "max_length")) if k1 in spec}
    elif kind == "object":
        py = model_from_schema(spec, name.title().replace("_", ""))
    else:
        raise ValueError("unsupported JSON Schema type %r for %s" % (kind, name))
    return (Optional[py] if nullable else py), limits


def model_from_schema(schema: dict, name: str = "TaskOutput") -> type:
    """Build a pydantic model from an object JSON Schema. Extra fields are an error, not ignored."""
    if schema.get("type") != "object" or not isinstance(schema.get("properties"), dict):
        raise ValueError("a task schema must be an object with properties")
    required = set(schema.get("required", []))
    fields = {}
    for key, spec in schema["properties"].items():
        py, limits = _field_type(spec, key)
        default = ... if key in required else None
        fields[key] = (py if key in required else Optional[py], Field(default, description=spec.get("description"), **limits))
    extra = "allow" if schema.get("additionalProperties") is True else "forbid"
    return create_model(name, __config__=ConfigDict(extra=extra, strict=True), **fields)


# ---- Loading and prompting (provided) ------------------------------------------------

def load(name: str, tasks_dir: Path | None = None) -> Task:
    """Read tasks/<name>/ and check its examples. Raise TaskNotFound for an unknown or unsafe name."""
    base = Path(tasks_dir or TASKS_DIR)
    if not NAME.match(name or "") or not (base / name / "schema.json").is_file():
        raise TaskNotFound(name)
    d = base / name
    schema = json.loads((d / "schema.json").read_text(encoding="utf-8"))
    model = model_from_schema(schema)
    examples = []
    ex_file = d / "examples.jsonl"
    if ex_file.exists():
        for n, line in enumerate(ex_file.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                ex = parse_json(line)
            except ValueError as e:
                raise ValueError("%s/examples.jsonl line %d is not valid JSON: %s" % (name, n, e)) from e
            if not isinstance(ex, dict) or "input" not in ex or "output" not in ex:
                raise ValueError("%s/examples.jsonl line %d needs \"input\" and \"output\"" % (name, n))
            try:
                model.model_validate(ex["output"])
            except ValidationError as e:
                raise ValueError("%s/examples.jsonl line %d does not match schema.json: %s" % (name, n, explain(e))) from e
            examples.append(ex)
    return Task(name, d, schema, (d / "prompt.txt").read_text(encoding="utf-8").strip(), examples, model)


def names(tasks_dir: Path | None = None) -> list[str]:
    base = Path(tasks_dir or TASKS_DIR)
    return sorted(p.name for p in base.glob("*") if (p / "schema.json").is_file()) if base.exists() else []


def system_prompt(task: Task) -> str:
    return (task.prompt + "\n\nReply with one JSON object and nothing else: no prose, no code fence. "
            "It must match this JSON Schema:\n" + json.dumps(task.schema, sort_keys=True))


def build_messages(task: Task, text: str) -> list[dict]:
    msgs = [{"role": "system", "content": system_prompt(task)}]
    for ex in task.examples:
        msgs.append({"role": "user", "content": ex["input"]})
        msgs.append({"role": "assistant", "content": json.dumps(ex["output"], ensure_ascii=False)})
    msgs.append({"role": "user", "content": text})
    return msgs


def explain(e: ValidationError) -> str:
    """A short, model-readable list of what is wrong, e.g. "urgency: Input should be 'low', 'medium' or 'high'"."""
    return "; ".join("%s: %s" % (".".join(str(x) for x in err["loc"]) or "(root)", err["msg"]) for err in e.errors())


def validate(task: Task, text: str) -> tuple[dict | None, str | None]:
    """Return (output, None) if text is one valid JSON object for the task, else (None, what is wrong).

    A reply wrapped in a ```json code fence is accepted; anything else around the JSON is not."""
    raw = (text or "").strip()
    m = FENCE.match(raw)
    if m:
        raw = m.group(1)
    try:
        data = parse_json(raw)
    except json.JSONDecodeError as e:
        return None, "not valid JSON (%s)" % e.msg
    except ValueError as e:
        return None, "not valid JSON (%s)" % e
    if not isinstance(data, dict):
        return None, "expected one JSON object, got %s" % type(data).__name__
    try:
        # exclude_unset: an optional field the model left out stays out, instead of coming back as null.
        return task.model.model_validate(data).model_dump(exclude_unset=True), None
    except ValidationError as e:
        return None, explain(e)


def retry_message(error: str) -> str:
    return ("Your reply did not match the schema: " + error +
            ". Reply again with only the corrected JSON object.")


# ---- The task run: call, validate, retry once, fail loudly ---------------------------

def run(task: Task, text: str, adapter, budget, settings) -> dict:
    """Return {"task", "output", "attempts", "cost_usd"}.

    1. messages = build_messages(task, text)
    2. Up to 2 attempts. Before each model call: budget.authorize(settings.max_tokens_per_call).
       Call adapter.complete({"model": settings.model, "messages": messages, "tools": [],
                              "max_tokens": settings.max_tokens_per_call})
       then budget.record() its cost (cost_usd with the prices in settings). Add up the cost.
    3. output, error = validate(task, reply text). If valid, return the result.
    4. Not valid after attempt 1: append the model's reply as an "assistant" message and
       retry_message(error) as a "user" message, then try again.
    5. Not valid after attempt 2: raise TaskFailed(error, attempts=2, raw=<last reply text>, cost=<total>).
    """
    messages = build_messages(task, text)
    total, reply, error = 0.0, "", None
    for attempt in (1, 2):
        budget.authorize(settings.max_tokens_per_call)
        res = adapter.complete({"model": settings.model, "messages": messages, "tools": [],
                                "max_tokens": settings.max_tokens_per_call})
        cost = cost_usd(res.get("usage", {}), settings.price_in_per_m, settings.price_out_per_m)
        budget.record(cost)
        total += cost
        reply = res.get("text") or ""
        output, error = validate(task, reply)
        if error is None:
            return {"task": task.name, "output": output, "attempts": attempt, "cost_usd": total}
        messages = messages + [{"role": "assistant", "content": reply}, {"role": "user", "content": retry_message(error)}]
    raise TaskFailed(error, 2, reply, total)


def adapter_for(task: Task, settings):
    """The task's own recordings live next to it (tasks/<name>/tape.json), so each task replays offline."""
    from . import adapter
    if settings.llm_mode not in ("replay", "record"):
        return adapter.from_settings(settings)
    live = adapter.openai_compatible(settings.base_url, settings.api_key) if settings.base_url else None
    if settings.llm_mode == "record" and live is None:
        raise ValueError("LLM_BASE_URL is required when LLM_MODE is record")
    return adapter.Adapter(settings.llm_mode, live=live, tape_path=task.dir / "tape.json")


def main(argv=None) -> int:
    """python -m atlas.task <name> "<text>"   (LLM_MODE=record adds the call to tasks/<name>/tape.json)"""
    from . import config
    from .budget import Budget
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) < 2:
        print(main.__doc__ + "\ntasks: " + ", ".join(names()))
        return 2
    s = config.load()
    t = load(argv[0])
    try:
        out = run(t, " ".join(argv[1:]), adapter_for(t, s), Budget(s.max_cost_usd, s.max_tokens_per_call, s.kill_switch), s)
    except TaskFailed as e:
        print(json.dumps({"error": "invalid_output", "detail": e.error, "attempts": e.attempts, "raw": e.raw}, indent=2))
        return 1
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
