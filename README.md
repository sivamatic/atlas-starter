# atlas-starter: the real Atlas, in Python

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/sivamatic/atlas-starter)

The browser labs teach each idea in small steps. In this repo you build the same ideas as a real service. It uses FastAPI (a Python web framework), real HTTP calls to a real model, and real tests.

## Make your own copy (private)

1. On GitHub, open this repo and click **Use this template**, then **Create a new repository**.
2. Choose your account, a name (for example `atlas`) and **Private**. Click **Create repository**.
3. In your new repo, open **Settings > Collaborators** and add **`sivamatic`** (the instructor). The instructor only reads your code, to review it and to check it for the certificate.

Do not **fork** this repo. A fork of a public repo is always public, so your work and any mistake in it would be public too.

Use **synthetic data only**: made-up names, made-up tickets, made-up numbers that look like your job data. Never real work data, even in a private repo. `python tools/scan_data.py` and the CI check this for you (see [Your CI](#your-ci)).

## The six live weeks

The repo grows by one milestone per live week. A **marker** is a label on a group of tests. Each live week has its own marker, so `pytest -m live2` runs exactly the tests for live week 2. The name in brackets is the marker inside the test files (the week sections below use it): `live2` is the same tests as `week3` and `ingest`, plus `pg`.

| Live week | Theme | Run | What you build | Core time |
|---|---|---|---|---|
| 1 | How AI apps work | `pytest -m live1` (`week0`, `task`) | **Hello Atlas.** Health and readiness checks. A provider adapter with record and replay. A budget guardrail and a kill switch. **Your own task:** one job from your work, with structured output through `POST /v1/task` | 6-8 h |
| 2 | Retrieval | `pytest -m live2` (`week3`, `ingest`, and `pg`, optional) | **From a messy estate to AI-ready data:** load, clean, deduplicate, redact and chunk a customer's documents; structured data to a read-only database; a report with tokens and cost before and after. **Answers with sources.** Hybrid search: keyword + vector, fused with RRF, on Postgres + pgvector. Permissions inside the search. Answers that cite their sources, or refuse | 6-8 h |
| 3 | Agents | `pytest -m live3` (`agent`) | **A bounded agent.** The agent loop with a read-only tool. A `propose_ticket` tool behind an approval step. A small MCP server that other AI tools can call | 6-8 h |
| 4 | Evals and observability | `pytest -m live4` (`week4`, `week6`) | **Evals and a merge gate.** A golden set, recall, citation precision, refusal accuracy and a permission-leak count. A reranker that measurably helps. **Tracing:** one trace per request, OpenTelemetry export, a `/metrics` endpoint | 6-8 h |
| 5 | Local models, fine-tuning and deployment | `pytest -m live5` (`week5`, `deploy`) | **Approved tickets, exactly once**, even with double clicks, races and a flaky ticket system. **Deploy:** a Dockerfile, Azure Container Apps, optional Kubernetes | 6-8 h |
| 6 | Security, production readiness and the capstone | `pytest -m live6` (`pack`) | **Your pod pack.** Atlas on your pod's synthetic data, passing the eval gate. You start it in live week 2; it is graded here. This is your capstone | 6-8 h |

**Core time** is about 3 hours of live class, 3 to 4 hours on this project and about 1 hour of lessons. Everything marked **stretch** (`pytest -m stretch`, the speech-to-text eval) is optional and not graded.

The industry examples in `examples/` show the same Atlas on fictional datasets (bank, clinic, on-call team and more). Each has a golden set, a design doc and a recorded demo.

## Words you will meet

Each word is explained again in the week where you first use it.

| Word | Meaning |
|---|---|
| **endpoint** | One URL of the service that you can call, like `POST /v1/ask`. |
| **model provider** | The company or server that runs the model, for example OpenAI, or Ollama on your laptop. |
| **adapter** | The one module (`atlas/adapter.py`) that talks to the provider. Changing provider changes only settings. |
| **record / replay** | Record saves a real model answer to a file. Replay reads it back later, with no network and no key. |
| **deterministic** | Same input, same output, every time. Tests need this. |
| **token** | A small piece of text, about three quarters of a word. Providers charge per million tokens. |
| **agent loop** | Ask the model, run the tools it asks for, give it the results, repeat. **Bounded** means it has a hard step limit. |
| **retrieval** | Finding the knowledge-base sections (**chunks**) that match a question. |
| **embedding** | A list of numbers that stands for a text. Texts with similar meaning get similar numbers. |
| **acl** | Access control list: the groups that may read an article. |
| **golden set** | A fixed list of questions with the right result for each. An **eval** runs them and scores Atlas. |
| **CI** | Continuous integration: GitHub runs the tests on every pull request. |
| **idempotency key** | A unique id the client sends with a request. If the same key arrives twice, the action happens only once. |
| **trace / span** | A trace is the record of one request. It is a tree of spans: one span per step, each with its timing. |
| **MCP** | Model Context Protocol: a standard way for an AI app (VS Code, Claude Desktop and others) to find and call tools from another program. |

## What is real and what is simulated

| Real | Simulated |
|---|---|
| The FastAPI service, the agent loop, the budget rules, and the HTTP calls to an OpenAI-compatible model API | The `check_status` tool reads `data/status.json`, not a real status page |
| `recordings/tape.json` was recorded from a real model (`llama3.2:3b` via Ollama) | Replay proves your code handles that conversation. It does **not** prove answer quality, resistance to prompt injection, or that another model behaves the same. Evals (Unit 4) check those. |
| Postgres full-text search, pgvector HNSW with iterative scans, and SQL that makes approval atomic. `tests/test_pg.py` runs all of it on a real database | The knowledge base is 7 short Markdown articles in `data/kb/`. A real one has thousands of articles. A scheduled job copies them in from Confluence or SharePoint |
| `EMBED_MODE=live` calls a real embedding model (`bge-m3` via Ollama, or any OpenAI-compatible `/embeddings`) | The default `EMBED_MODE=hash` embedder is deterministic, but it does not understand meaning. It keeps tests offline and replay stable. Don't judge retrieval quality with it |
| | Identity: the `X-Atlas-User` header and `data/users.json` stand in for a gateway. A real gateway checks a single sign-on (SSO) token and looks up the user's groups. In production, never trust a header that the client sets |
| | `FakeTicketSystem` stands in for ServiceNow, Jira Service Management or Zendesk. It is idempotent by key, and you can tell it to fail, so you can test retries |
| The eval metrics, the gate and the CI workflow. A drop below a threshold really fails the build | `LLM_MODE=stub` (`atlas/stub_model.py`) is a deterministic stand-in model for evals and demos. It answers from the best-matching sources, or says NOT_FOUND. It tests retrieval, permissions, rerank and refusals, not a real model's writing. Use `--live` for that |
| Traces are real OpenTelemetry spans when the SDK is installed. They reach Langfuse or Phoenix over OTLP | The industry examples (`examples/`) are fictional companies, people and policies |

## Set up (once, needs the internet)

You need Python 3.11 or later. Docker is optional. You use it for the Week 2 Postgres stretch (pg) and to build and run the container in Week 5; the graded tests don't need it. A codespace needs no Docker: Postgres already runs next to it.

### Default: GitHub Codespaces

A codespace is a ready-made computer in the cloud that you use from your browser. In **your** repo, click **Code > Codespaces > Create codespace on main**. (The badge at the top opens one on the course template; use your own repo instead, so your work is saved there.)

What you get:

- Python 3.12, with every dependency installed.
- Postgres with pgvector, already running.
- `ATLAS_DB_URL`, `ATLAS_TEST_PG_URL` and `LLM_MODE=replay`, already set.
- Nothing to install on your laptop.

Ports 8000 (Atlas) and 6006 (Phoenix) are forwarded for you. Open them from the **Ports** tab. The same `.devcontainer/` folder also works locally in VS Code: run **Dev Containers: Reopen in Container**.

**Free hours.** The codespace asks for a **2-core** machine. That is enough for the whole course. A free personal GitHub account includes 120 core hours a month. A 2-core machine uses 2 core hours per hour, so that is about **60 hours a month**, more than the core time of the course. ([Codespaces billing](https://docs.github.com/en/billing/managing-billing-for-your-products/managing-billing-for-github-codespaces/about-billing-for-github-codespaces).)

**Stop the codespace when you are done.** A running codespace uses your hours even when you are not typing. Click **Codespaces** in the bottom-left corner, then **Stop Current Codespace**. Your files stay. `.devcontainer/README.md` has the details.

In a codespace, use the macOS/Linux (bash) commands below.

### Your own machine

First `git clone` your repo, then open a terminal in its folder.

**Windows (PowerShell).** Install Python once with `winget install -e --id Python.Python.3.12` (or from python.org), then run one line at a time:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python tools/doctor.py
```

If PowerShell says running scripts is disabled, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then activate again. Windows PowerShell 5.1 has no `&&`, so this README never chains commands with it. Environment variables use `$env:NAME="value"`.

**macOS or Linux (bash or zsh):**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python tools/doctor.py
```

After that, everything below runs offline.

### Check your setup: doctor

`python tools/doctor.py` checks your machine and prints one line per check: Python version, dependencies, the Postgres driver (`psycopg`), Docker, Postgres (if `ATLAS_TEST_PG_URL` is set), your lab key (if one is set) and a replay test. Each line says `ok`, `info`, `warn`, `fail` or `skip`, with a tip. `info` means optional: nothing to fix.

The last line starts with `doctor:` and sums it all up. **Paste that line in the class chat when you ask for setup help.** It never contains your key or your passwords.

On day 1 a few `warn` lines are normal. For example `replay warn todo` means the week0 TODO is not done yet, and `docker info` only reminds you that Docker is optional. The first line shows what your Python was built for, such as `win-arm64`, `win-amd64` or `linux-x86_64`.

### Windows on ARM: Postgres

On Windows ARM64 (Snapdragon and similar), `requirements.txt` installs the pure-Python `psycopg`. There is no ARM64 wheel (ready-built package) for `psycopg[binary]`, and no ARM64 build of **libpq**, the Postgres client library. That is enough for every offline test, but it cannot connect to Postgres. doctor shows `psycopg warn no libpq`.

The fix, for the Postgres tests only: use an x64 Python with the binary wheel. Windows runs it under emulation.

```powershell
winget install -e --id Python.Python.3.12 --architecture x64 --scope user --force
py -0p
py -V:3.12 -m venv .venv-x64
.venv-x64\Scripts\python -m pip install -r requirements.txt
.venv-x64\Scripts\python -m pip install "psycopg[binary]>=3.2,<4"
.venv-x64\Scripts\python -c "import psycopg; print(psycopg.pq.__impl__)"
```

`py -0p` lists the Pythons you have: you should see both `3.12` (x64) and `3.12-arm64`. The last line should print `binary`. You need the second `pip install`: under emulation, x64 Python still reports ARM64, so `requirements.txt` picks the pure `psycopg`. Or use a codespace.

### Use the course model proxy (no key of your own)

Signed-in learners get a personal lab key. To make one:

1. Open **Account** on the course site.
2. In the **Lab key** card, press **Create a lab key**.
3. Copy the key now. It is shown only once. Creating a new key cancels the old one.

The proxy is OpenAI-compatible: it accepts the same requests as OpenAI's API. So Atlas needs no code change:

```
export LLM_MODE=live                                         # PowerShell: $env:LLM_MODE="live"
export LLM_BASE_URL=https://ai4e.phenome.app/api/lab/v1
export LLM_API_KEY=lab_...                                   # your key from the Account page
export LLM_MODEL=deepseek.v3.2                               # one of the allowed models
python -m atlas.cli "Is email down?"
```

`LLM_BASE_URL` and `LLM_API_KEY` are the two settings that matter. Set `LLM_MODEL` too, because Atlas defaults to the local `llama3.2:3b`.

- A wrong model name returns HTTP 400 with the list of allowed models. `curl -H "Authorization: Bearer $LLM_API_KEY" $LLM_BASE_URL/models` also lists them.
- Each key has three limits: a monthly budget, a `max_tokens` cap per request, and a rate limit per minute.
- HTTP 402 means this month's budget is spent. HTTP 429 means "slow down". Your spend is on the Account page.
- For real embeddings through the proxy, add `EMBED_MODE=live`. Set `EMBED_MODEL` to an allowed embedding model, if the course lists one.

Treat the key like a password. Never commit it. Put it in a Codespaces secret named `LLM_API_KEY`, not in a file.

Check it: with `LLM_BASE_URL` and `LLM_API_KEY` set, `python tools/doctor.py` calls the proxy's `/models` and shows `proxy ok 200`. Atlas reads settings from environment variables only, not from a `.env` file.

## Week 0: Hello Atlas (live week 1)

1. Run the tests. Most fail, because the code has `TODO(week0)` gaps:
   ```
   pytest -m week0
   ```
2. Fill in the TODOs, in this order. Each one matches a browser lab you have already done.

   | File | What to write | Browser lab |
   |---|---|---|
   | `atlas/app.py` | `readiness()` | Unit 0 · Health, readiness and your first service |
   | `atlas/budget.py` | `Budget.authorize()`, `Budget.record()` | Unit 0 · Fund it safely |
   | `atlas/adapter.py` | `Adapter.complete()` | Unit 0 · Record, replay and the provider adapter |

3. When `pytest -m week0` is green (all 11 tests pass), run the service:
   ```
   uvicorn atlas.app:app --port 8000
   ```
   Open http://127.0.0.1:8000/docs. Try `GET /v1/health` and `GET /v1/ready`. Your adapter already replays the recorded conversation, with no network and no key: the replay tests prove it.

   `POST /v1/chat` and `python -m atlas.cli` also need the agent loop. You write it in live week 3 (see [Agents](#agents-live-week-3)). Until then `/v1/chat` returns HTTP 500, and the log shows `NotImplementedError: TODO(agent): agent loop`. That is expected.

4. Optional: talk to a real model. Any OpenAI-compatible endpoint works. The free local option is [Ollama](https://ollama.com):
   ```
   ollama pull llama3.2:3b
   export LLM_MODE=live                    # PowerShell: $env:LLM_MODE="live"
   export LLM_BASE_URL=http://127.0.0.1:11434/v1
   python -m atlas.cli "Is email down?"
   ```
   This needs the agent loop too (live week 3). Use `LLM_MODE=record` to save new recordings for your tests.

   For a hosted provider, set `LLM_BASE_URL`, `LLM_API_KEY` and `LLM_MODEL`. Also set the prices from its pricing page (see `.env.example`). Set a budget alert first.

Stuck? Worked solutions are in `solutions/week0/`. Try the hints in the TODO comments first.

## Week 3: Answers with sources (live week 2)

Atlas now answers from the IT knowledge base and cites where each answer came from. Two users can ask the same question and get different answers. That is because each user sees only the articles their groups allow.

1. Run `pytest -m week3`. The new TODOs:

   | File | What to write | Browser lab |
   |---|---|---|
   | `atlas/retrieval.py` | `rrf()` | Unit 3 · Hybrid search with reciprocal rank fusion |
   | `atlas/retrieval.py` | `Retriever.search()` | Unit 3 · Permissions inside retrieval |
   | `atlas/ask.py` | `parse_citations()`, `ask()` | Unit 3 · Project: Atlas retrieval |

   These files are provided and worth reading:

   - `kb.py` splits articles into sections.
   - `embed.py` turns text into vectors.
   - `identity.py` finds out who is asking.
   - The two stores in `retrieval.py`. `MemoryStore` does BM25 (a keyword score) and cosine similarity (a vector score) in memory. `PgStore` has the same functions, on Postgres.

2. Try it with the recorded question (works offline):
   ```
   uvicorn atlas.app:app --port 8000
   ```
   Send `POST /v1/ask` with the header `X-Atlas-User: priya` and this body:
   `{"question": "My VPN keeps dropping every few minutes. What should I do?"}`

   Then try `X-Atlas-User: sam`. Sam has no groups, so Atlas refuses without calling the model.

3. Run it on Postgres, the way production would.

   - **In a codespace:** Postgres is already running and both URLs are set. Just run `pytest -m pg`.
   - **On your own machine:** you need [Docker](https://docs.docker.com/get-docker/):
     ```
     docker compose up -d
     $env:ATLAS_DB_URL="postgresql://atlas:atlas@127.0.0.1:5433/atlas"
     $env:ATLAS_TEST_PG_URL=$env:ATLAS_DB_URL
     pytest -m pg
     ```

   For real embeddings, first run `ollama pull bge-m3`. Then add `$env:EMBED_MODE="live"` and `$env:LLM_BASE_URL="http://127.0.0.1:11434/v1"`. Atlas makes one table per embedding model, because vectors from different models can't be compared.

**Look closely at the recording.** It is a real answer from `llama3.2:3b`, and it is not a good one.

- With the hash embedder, the keyword side matched common words ("every", "minutes", "keeps") in the email and laptop articles.
- Those chunks made the top 4, and the model cited them.
- Every citation is valid, so the grounding check passes. But two of them are not relevant.
- With `EMBED_MODE=live` (bge-m3) on Postgres, all four chunks were VPN sections.
- We asked the live 3B model the same question many times. Sometimes it cited sources and sometimes it didn't. When it didn't, Atlas refused.

Three lessons:

1. Citations prove *where* an answer came from, not that it is right.
2. Retrieval quality needs its own eval (Unit 3 · Recall).
3. Small models are inconsistent. That is why the evals in Unit 4 run many times.

## Week 2: from a messy estate to AI-ready data (live week 2)

A real customer does not hand you clean markdown. They hand you an **estate**: wiki exports, PDFs, scans, Word files, email threads, chat exports, spreadsheets, a database and logs. Some copies are old, some contradict each other, and some contain personal data. This week you turn an estate into data Atlas can safely use, and you measure what that saves.

1. Build the estate. An estate is committed as sources; the raw files are generated (`build/` is not in git):
   ```
   python tools/estate.py build core
   ```
2. Run `pytest -m ingest`. The tests use a small committed estate (`tests/fixtures/estate-mini`), so they need no build step. The new TODOs:

   | File | What to write |
   |---|---|
   | `atlas/ingest/clean.py` | `dedupe()`: one copy of each document, exact and near duplicates |
   | `atlas/ingest/clean.py` | `resolve_versions()`: only the version in force (superseded, draft, stale) |
   | `atlas/ingest/clean.py` | `redact()`: personal data and secrets out before anything is embedded |
   | `atlas/ingest/chunk.py` | `chunk()`: token-budgeted chunks that keep their heading and ACL |

   Provided, worth reading: the loaders for every format (`loaders.py`), the OCR adapter (`ocr.py`), ACL checks (deny by default), injection scanning, the SQLite store for structured data (`store.py`) and the report (`report.py`).
3. Run the pipeline and read its report:
   ```
   python -m atlas.ingest core --out var/curated/core
   ```
   It writes the KB, `db.sqlite` (tables, read-only) and `ingest-report.md`: what was kept, dropped and quarantined and why, the planted defects it found, and the tokens and cost per 1,000 questions before and after. OCR uses recorded text by default (`--ocr replay`). `--ocr tesseract` and `--ocr vision` are optional.
4. Point Atlas at the result:
   ```
   $env:ATLAS_DATA_DIR="var\curated\core"     # macOS/Linux: export ATLAS_DATA_DIR=var/curated/core
   ```
   Numbers questions go to the `query_data` tool. It runs only the named, parameterised queries in the estate's `queries.yaml`, on a read-only connection, with a row limit. There is no free-form text-to-SQL.

Stuck? Worked solutions are in `solutions/ingest/`.

## Agents (live week 3)

An **agent** is a model that can call tools in a loop. This week you write that loop, and you let the agent take one action that changes data, but only after a person says yes.

1. Run `pytest -m agent`. The TODOs are in `atlas/agent.py`:

   | What to write | What it does | Browser lab |
   |---|---|---|
   | the loop in `run()` | Ask the model, run the tools it asks for, give it the results, repeat. Stop at the step limit, on a budget stop, or when the model answers. A bad tool call or a provider outage must not crash it | Start here · Tool calls; Unit 2 · Build a bounded agent loop |
   | `ApprovalGate.call()` | Holds the `propose_ticket` tool until a person approves it. It asks once per request, and it writes the draft exactly once | Unit 4 · Guardrails and approvals for side effects |

   Provided, worth reading: `dispatch()` in `agent.py` (it sends each tool call to the right place), and in `atlas/tools.py` the tool specs, `parse_proposal()` (it checks the model's arguments) and `search_tickets()`.

2. Why a gate. `check_status` only reads, so it runs at once. `propose_ticket` writes a ticket draft, so:

   - The model cannot skip the gate. Without a gate, `propose_ticket` is not even offered, and a call to it is an unknown tool.
   - Bad arguments come back to the model as an error. The person is not asked.
   - "No", or any error while asking, means nothing is written.
   - A second `propose_ticket` in the same request gets the first answer again. No second question, no second draft.
   - "Yes" writes a **draft** only. A real ticket is still created only through the week 5 approval, with an idempotency key.

3. Try it on the recorded question:
   ```
   uvicorn atlas.app:app --port 8000
   ```
   Send `POST /v1/chat` with this body:
   `{"message": "My VPN keeps dropping every few minutes. What should I do?"}`

   That exact question is recorded, so it works with no model and no key. Any other question returns a clear `replay_miss` error. That is on purpose. `/v1/chat` runs the loop without a gate, so it only offers the read-only tool. The tests show how a gate is passed in.

4. **The MCP server.** `atlas/mcp_server.py` shares two read-only Atlas tools, `search_tickets` and `check_status`, with any app that speaks **MCP**. It talks JSON-RPC 2.0 over stdio, one message per line, and uses no SDK, so you can read all of it. It is already written. Read it (Unit 2 · Tool design and MCP), then connect it:

   - Every call runs as one user, and that user sees only their own drafts:
     ```
     python -m atlas.mcp_server --user priya
     ```
   - In VS Code, create `.vscode/mcp.json`:
     ```json
     {"servers": {"atlas": {"type": "stdio", "command": "python", "args": ["-m", "atlas.mcp_server", "--user", "priya"]}}}
     ```
     Then ask the chat to search Priya's ticket drafts. Drafts come from `ATLAS_DB_URL`. With no database set, the list is empty.

   Never give an MCP server a tool that writes without the same approval step.

5. **Autonomy tiers.** Every tool has a tier in `policy.yaml` (in the data folder; `atlas/policy.py` reads it):

   | Tier | Meaning | Example |
   |---|---|---|
   | T0 | read only | `check_status`, `search_tickets`, `query_data` |
   | T1 | a draft; a person sends it | `draft_message` |
   | T2 | small, reversible writes, without asking, behind guardrails | `subscribe_incident` |
   | T3 | writes that need a person's approval | `propose_ticket` |
   | T4 | never, whatever the model asks. Anything not listed is T4 (deny by default) | `reset_mfa`, `delete_ticket` |

   T2 runs only through `Guardrails.run()` (a TODO in `policy.py`): an idempotency key, a rate limit, an audit row, an `agent-created` label and a way to undo. `policy.yaml` can only make an action stricter, never looser. Check it with `pytest -m agent -k "policy or tier"`.

Stuck? Worked solutions are in `solutions/agent/`.

**Optional stretch (not graded).** Make the loop stop a model that repeats itself.

- Turn it on with `ATLAS_STOP_ON_REPEAT=1`.
- If the model asks for exactly the same tool calls as in the previous step (same names and arguments), `run()` stops with `stop_reason: "repeated"`.
- Every `repeated` or `max_steps` stop also returns `"handoff": {"expected", "saw", "tried"}`. This is a short note for the person who takes over: the same three lines as in Unit 2 · The check loop.

The rules are in the `run()` docstring. Check your work with `pytest -m stretch`. The stretch is off by default. So a model that retries the same call still stops at `max_steps`, as the agent tests expect.

## Week 4: Evals and a merge gate (live week 4)

A demo that works once proves little. Week 4 turns "it looks right" into numbers. Then it blocks any change that makes those numbers worse.

1. Run `pytest -m week4`. The new TODOs:

   | File | What to write | Browser lab |
   |---|---|---|
   | `atlas/evals.py` | `score_case()`, `summarize()`, `gate()` | Unit 4 · Evals and the golden set |
   | `atlas/rerank.py` | `overlap_score()`, `OverlapReranker.rerank()`, then set `DEFAULT = "overlap"` | Unit 4 · Rerank after fusion |

   Provided: `run_case()` and `evaluate()` in `evals.py`, the 22 cases in `data/golden.json`, `evals.thresholds.json` and `tools/eval_gate.py`.

2. A golden case names a user and a question. It also says what should happen:

   - `expect_docs`: the documents that must be cited, or
   - `expect_refusal: true`: Atlas must refuse.

   Refusal cases cover three things: questions outside the knowledge base, documents the user may not read, and a prompt injection. `forbidden_docs` and `must_not_contain` turn a quiet leak into a failed case.

   | Metric | Meaning |
   |---|---|
   | `recall_at_k` | share of expected documents in the top k retrieved chunks |
   | `mrr` | mean reciprocal rank: how high the first right chunk ranks (1.0 = always first) |
   | `citation_precision` | share of cited chunks that come from an expected document |
   | `refusal_accuracy` | Atlas refused exactly when it should |
   | `permission_leaks` | cases that retrieved, cited or said something the user may not see. Must be 0 |
   | `overall` | mean of recall, precision and refusal accuracy; 0 if anything leaked |

3. Run the gate:
   ```
   python tools/eval_gate.py --compare
   ```
   What it does:

   - It prints a table and writes `reports/eval-report.json` (ignored by git).
   - It exits with 0 on pass, 1 when a metric is below its threshold, and 2 on a setup error.
   - Offline it uses `LLM_MODE=stub` and hash embeddings, so the numbers are the same on every machine.
   - `--live --repeat 3` runs the same cases against your real model (`LLM_MODE`, `LLM_BASE_URL`) three times, because small models are inconsistent.

   Measured on the solved build (22 cases):

   | metric | rerank off | rerank overlap |
   |---|---|---|
   | recall_at_k | 1.0 | 1.0 |
   | mrr | 0.9688 | 1.0 |
   | citation_precision | 0.9286 | 0.9655 |
   | refusal_accuracy | 1.0 | 1.0 |
   | permission_leaks | 0 | 0 |
   | overall | 0.9762 | 0.9885 |

   How the reranker works:

   - It reads a bigger pool of candidates from fusion (`ATLAS_RERANK_POOL`, default 20).
   - It scores each chunk on three things: how many question terms it covers, whether they appear in the heading, and how close together they are.
   - It blends that score with the fused score.
   - It runs after the permission filter, so it can never show a chunk the user may not read.

   `ATLAS_RERANK=off` turns it off. `ATLAS_RERANK=cross-encoder` uses a small cross-encoder model instead. That is optional (`pip install sentence-transformers`) and never needed for the tests.

4. The gate in CI. Your repo already has the workflow: see [Your CI](#your-ci). When you finish this week, add `live4` to `MILESTONES` in `.github/workflows/ci.yml` (for example `"live1 or live2 or live3 or live4"`). From then on CI also runs `python tools/eval_gate.py`. A drop below `evals.thresholds.json`, or a single leak, fails the check.

   **Never merge a pull request with a red check.** A pull request that lowers recall or leaks a document must not reach `main`. GitHub can also block the merge for you if you make the check **required** with a ruleset (see [Your CI](#your-ci)). On GitHub Free, rulesets are not enforced on a private repo. GitHub Pro enforces them, and it is free for students through [GitHub Education](https://education.github.com/). Without it, the check still runs on every pull request: look at it before you merge.

   Why the workflow has no `paths` filter: say you add one and make the check required. Then a pull request that does not touch those paths never runs the check. It waits forever on a pending check ([skipped workflows and required checks](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onpushpull_requestpull_request_targetpathspaths-ignore)).

## Week 5: Approved tickets, exactly once (live week 5)

Atlas may draft a ticket on its own. Creating a ticket is a **side effect**: it changes data in another company's system. So a person approves it first. A double click, a retry or a timeout must never produce two tickets.

1. Run `pytest -m week5`. The TODO is `TicketService.approve()` in `atlas/tickets.py`. Its docstring lists the six rules, in order. Browser labs: Unit 4 · Guardrails and approvals, Unit 5 · Idempotent side effects.

2. The API:

   | Call | Result |
   |---|---|
   | `POST /v1/tickets/proposals` `{"summary", "details"}` | 201, a draft. Nothing is created yet |
   | `POST /v1/tickets/proposals/{id}/approve` with `Idempotency-Key` | 201 and a ticket id. Same key again: 200, same ticket |
   | same, with a different key | 409: this draft was already approved |
   | same, as another user | 403 |
   | same, while the ticket system is down | 503 after 3 tries. The approval is kept; retry with the same key |
   | `GET /v1/tickets/proposals/{id}` | the draft and its audit trail |

   Drafts expire after `ATLAS_TICKET_TTL_S` (900 s). With `ATLAS_DB_URL` set, drafts and the audit trail live in Postgres. Otherwise they live in SQLite, in memory.

The idea that makes this work has two parts:

1. Claim the draft with one **atomic** `UPDATE ... WHERE status = 'pending'`. Atomic means it happens all at once, so two requests can't both win.
2. Pass the same idempotency key to the ticket system on every retry. Then the ticket system can drop duplicates too.

## Week 6: Tracing and operations (live week 4)

Say a user reports: "Atlas gave me a wrong answer at 10:14". You need to find that request. Then you need to see what it retrieved, what the model was sent, how long each step took and what it cost.

1. Run `pytest -m week6`. The new TODOs are in `atlas/telemetry.py`:

   - `scrub()`: keep question and answer text out of spans.
   - `percentile()` and `Metrics.snapshot()`: the numbers for `/metrics`.

   The tracer, the middleware and the spans are provided. Read them.

2. Every request gets one trace:

   ```text
   atlas.request   http.route, http.response.status_code, atlas.tenant, atlas.user.role, atlas.latency_ms,
                   atlas.stop_reason, atlas.refusal_reason, atlas.cost_usd, atlas.citations
     retrieval     atlas.retrieval.k, .pool, .store, .hits
     rerank        atlas.rerank.name, .candidates, .kept, .doc_ids
     model.call    gen_ai.request.model, gen_ai.usage.input_tokens, gen_ai.usage.output_tokens,
                   atlas.cost_usd, atlas.cache_hit, atlas.latency_ms
     tool.call     gen_ai.tool.name, atlas.tool.ok, atlas.tool.error   (agent loop, POST /v1/chat)
   ```
   - When Atlas refuses, `atlas.refusal_reason` is `no_sources` or `ungrounded`.
   - Every response has an `X-Trace-Id` header with the trace id. Error bodies include it too.
   - Health, readiness and `/metrics` are not traced. Health checks run every few seconds and would hide the real traffic.

3. Privacy: question, prompt and answer text are not stored in spans. `ATLAS_TRACE_CONTENT=1` turns it on, and even then emails and long numbers are masked. Users paste personal data into questions. Your tracing backend should not collect it by default.

4. `GET /metrics` returns JSON: request count, error count, p50 and p95 latency, refusal rate, cost per resolved request, and requests by route. (p95 latency: 95% of requests were this fast or faster.) `GET /metrics?format=prometheus` returns the same numbers in Prometheus text format.

5. Where spans go:

   | Setting | Result |
   |---|---|
   | nothing set | in-memory tracer (tests, `/metrics`) |
   | `ATLAS_TRACE_FILE=var/traces.jsonl` | also append each span as one JSON line |
   | `pip install -r requirements-otel.txt` and `OTEL_EXPORTER_OTLP_ENDPOINT` set | OpenTelemetry SDK with the OTLP HTTP exporter (`ATLAS_TRACER=auto`, the default) |

   The OpenTelemetry packages are optional. Without them, Atlas uses the built-in tracer. **OTLP** is the OpenTelemetry protocol: the standard way to send traces to a backend. The OTLP exporter reads the standard variables:

   - With `OTEL_EXPORTER_OTLP_ENDPOINT`, it adds `/v1/traces` to the URL.
   - `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT` is used exactly as given.
   - Sources: [OTLP exporter spec](https://opentelemetry.io/docs/specs/otel/protocol/exporter/), [Python exporter](https://opentelemetry-python.readthedocs.io/en/latest/exporter/otlp/otlp.html).

   Set `OTEL_SERVICE_NAME=atlas` to name the service ([SDK configuration](https://opentelemetry.io/docs/languages/sdk-configuration/general/)). Attribute names follow the [GenAI semantic conventions](https://github.com/open-telemetry/semantic-conventions-genai) where one exists.

   **Arize Phoenix, local** ([Docker deployment](https://arize.com/docs/phoenix/self-hosting/deployment-options/docker), [configuration](https://arize.com/docs/phoenix/self-hosting/configuration)). Port 6006 serves the web UI, and also OTLP over HTTP at `/v1/traces`. Port 4317 is OTLP over gRPC.
   ```
   docker compose --profile phoenix up -d phoenix
   pip install -r requirements-otel.txt
   $env:OTEL_EXPORTER_OTLP_ENDPOINT="http://localhost:6006"
   $env:OTEL_SERVICE_NAME="atlas"
   uvicorn atlas.app:app --port 8000
   ```
   Send a few `/v1/ask` requests, then open http://localhost:6006. Stop Phoenix with `docker compose --profile phoenix down`.

   In a codespace there is no Docker inside the workspace. So run Phoenix as a Python process instead:

   1. `pip install arize-phoenix`
   2. `phoenix serve &`
   3. `export OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:6006`

   Port 6006 is already forwarded.

   **Langfuse** ([OpenTelemetry integration](https://langfuse.com/integrations/native/opentelemetry)). Langfuse takes OTLP over HTTP only (no gRPC), at `/api/public/otel`. It uses Basic auth, made from your public key and secret key:
   ```
   $auth = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("pk-lf-...:sk-lf-..."))
   $env:OTEL_EXPORTER_OTLP_ENDPOINT="https://cloud.langfuse.com/api/public/otel"      # US: https://us.cloud.langfuse.com/api/public/otel; self-hosted: http://localhost:3000/api/public/otel
   $env:OTEL_EXPORTER_OTLP_HEADERS="Authorization=Basic%20$auth,x-langfuse-ingestion-version=4"
   ```
   Write the space after `Basic` as `%20`, because the Python exporter URL-decodes header values. Keep the keys out of the repository.

## Deploy (live week 5)

One real cloud path, and Kubernetes if you want it. The image runs the solved build. First run `python tools/apply_solutions.py var/deploy-build`, then build from that folder.

1. **Container.** What the `Dockerfile` does ([Dockerfile reference](https://docs.docker.com/reference/dockerfile/)):

   - starts from `python:3.12-slim`,
   - installs dependencies in a separate layer, so code changes don't reinstall them,
   - runs as a non-root user (uid 10001),
   - has a `HEALTHCHECK` on `/v1/health`.

   `.dockerignore` keeps `.git`, virtual environments, `.env`, `var/`, `reports/` and `deploy/` out of the image.
   ```
   python tools/apply_solutions.py var/deploy-build
   docker build -t atlas:dev var/deploy-build
   docker run --rm -p 8000:8000 -e LLM_MODE=stub atlas:dev
   ```
   Then run `curl http://127.0.0.1:8000/v1/ready`.

2. **Azure Container Apps** (`deploy/azure-container-apps/`). `deploy.ps1` creates:

   - a resource group,
   - an Azure Database for PostgreSQL flexible server, with `vector` on the extension allow-list,
   - the container app, with `az containerapp up`. The database URL is stored as a secret.

   Run it with `-Plan` first. That prints every command without running it. The folder README explains the cost: a Burstable B1ms server bills all month, even when idle. It also explains the teardown: `az group delete --name <group> --yes --no-wait`. Every command and flag there links to Microsoft Learn.

3. **Kubernetes, optional** (`deploy/k8s/`). The manifests contain:

   - a deployment with a liveness probe on `/v1/health` and a readiness probe on `/v1/ready`,
   - resource requests and limits,
   - a security context: non-root, read-only filesystem, no extra Linux capabilities,
   - a service, an HPA (Horizontal Pod Autoscaler: 2 to 6 replicas at 70% CPU), a configmap and an example secret.

   The folder README walks through kind or minikube.

`pytest -m deploy` checks the Dockerfile and manifests. They must parse, the probes must point at real routes, the pod must run as non-root, and the example secret must hold no values. None of these tests needs Docker: they only read the files.

## Industry examples

The same Atlas code on three fictional companies. Only the data changes: `ATLAS_DATA_DIR=examples/<name>`. Each one is also published on its own, finished and ready to run: [atlas-bank](https://github.com/sivamatic/atlas-bank), [atlas-healthcare](https://github.com/sivamatic/atlas-healthcare), [atlas-devops](https://github.com/sivamatic/atlas-devops).

| Example | Who uses it | What it shows |
|---|---|---|
| `examples/bank` | advisors at a fictional retail and private bank | research limited by region, fee schedules by role, no personal advice |
| `examples/healthcare` | staff at a fictional community clinic | role-based policies, refusal of any patient health information |
| `examples/devops` | engineers on call at a fictional software company | runbooks for the on-call team only, exact commands, incident tickets through the approval flow |

Each folder has:

- `kb/*.md`: the documents.
- `users.json`: the fictional staff and their groups.
- `golden.json`: the eval cases.
- `system_prompt.txt` and `refusal.txt`: the dataset's own instructions and refusal message.
- `docs/design.md`: problem, users, architecture, trade-offs, eval results, risks.
- `demo.md`: a transcript recorded by `python tools/make_demo.py --all`, from real CLI and HTTP runs.

```
$env:ATLAS_DATA_DIR="examples/devops"; $env:LLM_MODE="stub"
python -m atlas.cli ask --user ana "How do I roll back the last checkout-api deploy?"
python tools/eval_gate.py --data-dir examples/devops --compare
```

Run them on the solved build: `python tools/apply_solutions.py var/solved`, then `cd var/solved`. In CI, `test_each_industry_example_passes_its_gate` runs every example's gate.

To make your own example:

1. Copy a folder.
2. Write the documents, each with an `acl:` line.
3. Write the users and at least ten golden cases.
4. Run the gate.

## Your pod pack (start in live week 2, graded in live week 6)

A **pod pack** is one folder of synthetic data that makes Atlas work for your job: documents, users and golden questions. Your pod builds one together, and your capstone is Atlas running on it. The code does not change, only `ATLAS_DATA_DIR`.

- **Start** in live week 2: 5 to 8 documents and 10 or more golden questions.
- **Graded** in live week 6: `pytest -m live6` (the `pack` marker) runs `--check` and the eval gate on every pack.

```
python tools/new_example.py my-pack
python tools/new_example.py --check my-pack
python tools/eval_gate.py --data-dir examples/my-pack --compare
pytest -m live6
```

The eval gate needs your retrieval code (`TODO(week3)`, live week 2). Until that passes, run `--check` only, or try the gate on a solved copy: `python tools/apply_solutions.py ../atlas-solved`, copy your pack into `../atlas-solved/examples/`, and run the gate there.

`examples/_template/README.md` explains every file and every `--check` rule. `examples/icm-triage`, `examples/erp-sop` and `examples/mortgage-docs` are finished packs to learn from.

## Your own task (live week 1)

A **task** is one job from your work that a model does on a piece of text, with an answer in a fixed shape (a JSON Schema). For example: read a help desk ticket and return its type, urgency and a one-line summary. Atlas serves it at `POST /v1/task`, checks every answer against the schema, retries once, and fails loudly rather than return a wrong shape.

1. Write `run()` in `atlas/task.py` (the `TODO(task)`). The docstring at the top of the file explains the flow. `pytest -m task` turns green when it is right.
2. Copy a folder in `tasks/` to `tasks/<yours>/`, for example `tasks/leave-request/`. Change `schema.json`, `prompt.txt` and `examples.jsonl` (3 or more solved examples, synthetic data only).
3. Record one real model call, so your task also replays offline. Set up a model first (see [Use the course model proxy](#use-the-course-model-proxy-no-key-of-your-own)), then:
   ```powershell
   $env:LLM_MODE="record"
   python -m atlas.task <yours> "<a new piece of text>"
   ```
   On macOS or Linux: `LLM_MODE=record python -m atlas.task <yours> "<a new piece of text>"`. The answer is saved in `tasks/<yours>/tape.json`. Set `LLM_MODE` back to `replay` afterwards.
4. Call it through the API: `POST /v1/task` with `{"task": "<yours>", "input": "<text>"}`. A valid answer is HTTP 200; an answer that still does not match the schema after one retry is HTTP 422.

`pytest -m task` also checks every folder in `tasks/`, including yours: it loads, has 3 or more examples and a `tape.json`, and replays through `POST /v1/task`. It is part of `live1`, so your CI runs it from the start.

## Check your progress

```
python tools/progress.py
```

It runs each milestone's tests and the eval gate, and prints one line per milestone with `PASS`, `FAIL` or `NONE` (no tests found), then one line for the eval gate. It takes about 3 minutes. **`FAIL` or `ERROR` is normal for weeks you have not reached yet**: those TODOs are still empty.

At the end it prints a short block to paste in your pod channel, such as `Atlas progress <date>: 3/9 core milestones pass`. The count is core milestones only: stretch and speech are shown but never counted. Add `--pack my-pack` to run the eval gate on your pod pack too, or `--only week0 agent` to run just those.

## Your CI

`.github/workflows/ci.yml` runs on every push to `main` and on every pull request. It tests **your** code, so it starts red and turns green milestone by milestone. It has two jobs:

| Job | What it runs |
|---|---|
| `milestones` | `pytest -m "$MILESTONES"`, and from live week 4 on, `python tools/eval_gate.py` |
| `data-and-secrets` | `python tools/scan_data.py` and [gitleaks](https://github.com/gitleaks/gitleaks) on the new commits |

**Edit one line as you go.** At the top of the file, `MILESTONES: "live1"` lists the tests CI runs. After each live week, add that week with `or`, for example `"live1 or live2 or live3"`. The comments in the file list every week, with the marker each name stands for. `live1` already includes your own task (`task`). The eval gate step turns on by itself when the list contains `live4`.

**No real data.** `python tools/scan_data.py` looks through every file git tracks, including `recordings/tape.json` and `examples/`. It flags anything that looks like real data:

- email addresses outside the reserved test domains (`example.com`, `example.org`, `example.net`, and made-up domains ending in `.example` or `.test`),
- phone numbers (including Indian mobile numbers, with or without `+91`), Aadhaar-like and SSN-like numbers, and account or loan numbers of 8 or more digits,
- internal host names (`*.corp`, `*.internal`, `*.local`),
- API keys (`sk-...`, `AKIA...`, `ghp_...`) and private key blocks (`-----BEGIN ... PRIVATE KEY-----`).

It prints `file:line` for each finding and exits with 1. If a finding is really synthetic, add a line to `.scan-data-allow` (the file explains the format) rather than turning the check off.

gitleaks scans the commits of each push and pull request, so a key that was added and then deleted is still caught. To scan the whole history once, open **Actions > ci > Run workflow**. gitleaks is free for a repo owned by your personal account. A repo owned by an organization needs a free license from [gitleaks.io](https://gitleaks.io), saved as the secret `GITLEAKS_LICENSE` (**Settings > Secrets and variables > Actions**).

**Never merge a red build.** GitHub can enforce this with a ruleset: **Settings > Rules > Rulesets**, add a rule for `main`, and require the `milestones` and `data-and-secrets` checks. On GitHub Free, rulesets are not enforced on a private repo. GitHub Pro enforces them, and it is free for students through [GitHub Education](https://education.github.com/). Without it, the checks still run and show red or green on every pull request, so look before you merge.

## How this maps to the project rubric

| Rubric line | Proven by |
|---|---|
| Health and readiness behave as specified | `test_readiness_*`, `test_health_*`, `test_ready_endpoint` |
| Chat goes through the adapter; no vendor SDK outside it | `test_no_vendor_sdk_outside_adapter` |
| Replay passes with zero keys and zero network | every test runs with the network blocked |
| Budget guardrail: cap, ceiling, kill switch | `test_budget_*`, `test_kill_switch_stops_everything` |
| The agent loop is bounded and survives bad tool calls and outages | `test_step_limit_*`, `test_malformed_*`, `test_provider_outage_*` |
| A write action waits for a person and runs at most once | `test_propose_ticket_waits_for_approval_and_runs_once`, `test_declined_*`, `test_a_crashing_approval_screen_counts_as_no`, `test_without_a_gate_the_write_tool_does_not_exist` |
| Other AI apps can use Atlas tools over MCP | `test_mcp_*` |
| Hybrid search beats either half alone on exact codes | `test_rrf_*`, `test_keyword_side_finds_exact_identifiers` |
| Users never see sources they can't read, and still get k results | `test_priya_never_sees_*`, `test_filtering_inside_the_search_still_fills_k`, `test_search_drops_a_chunk_*` |
| Answers cite real sources or refuse | `test_ungrounded_answers_are_refused_not_shown`, `test_no_sources_means_no_model_call` |
| Exactly one ticket per approval, with an audit trail | `test_double_click_*`, `test_racing_approvals_*`, `test_outage_keeps_the_approval_*`, `test_api_end_to_end` |
| The golden set passes the gate with zero leaks, and rerank measurably helps | `test_golden_set_passes_the_gate_with_no_leaks`, `test_rerank_measurably_improves_the_golden_set`, `test_score_case_counts_every_kind_of_leak` |
| A regression fails the build | `test_eval_gate_cli_writes_a_report_and_fails_below_threshold`, `test_gate_reports_every_broken_or_missing_metric`, the eval gate step in your CI |
| One trace per request, with the right parent and child spans and attributes | `test_ask_produces_a_span_tree_and_returns_its_trace_id`, `test_spans_carry_the_attributes_on_call_needs`, `test_otel_tracer_builds_the_same_tree` |
| No question text in traces unless you opt in | `test_question_and_answer_text_never_reach_a_span_by_default`, `test_content_capture_is_an_explicit_opt_in` |
| Metrics are correct | `test_percentile_is_nearest_rank`, `test_metrics_snapshot_math`, `test_metrics_endpoint_counts_real_requests` |
| The container and manifests are production-shaped | `pytest -m deploy` |
| The same code serves other industries | `test_each_industry_example_passes_its_gate` |
| The same behaviour on real Postgres | `pytest -m pg` |
| Atlas works on your pod's synthetic data | `pytest -m pack` |
| Your own task returns only answers that match its schema | `pytest -m task` |
| No real data and no secrets in the repo | `python tools/scan_data.py` and gitleaks in your CI |

## For maintainers

`python tools/check_starter.py` checks three things: the starter fails each milestone's tests, the starter plus solutions passes them, and every `live1`..`live6` alias selects tests. The optional `stretch` tests (in `solutions/agent/agent.py`) run only in the full suite on the solved build. It runs in the course monorepo's own workflow (`.github/workflows/atlas-starter.yml`), not in the learner CI: on a learner's repo the starter is supposed to fail.

How solutions are applied:

- They stack up, in the order week0, week3, ingest, agent, week4, week5, week6, then any other folder (such as `task`) by name. The order is `ORDER` in `tools/apply_solutions.py`.
- `python tools/apply_solutions.py <dir>` builds a solved copy anywhere. `--upto week4` stops early.
- A new TODO must not sit on an earlier week's code path. If it did, that week's tests would fail too. That is why `rerank.DEFAULT` is `"off"` in the starter.

Recordings are keyed by a hash of the request. Reranking changes the prompt. So the week 3 recorded test pins `ATLAS_RERANK=off`, and week 4 has its own recorded entry. To add a recording:

1. In a solved copy, run `LLM_MODE=record LLM_BASE_URL=http://127.0.0.1:11434/v1 python -m atlas.cli ask --user priya "<question>"`.
2. Copy `recordings/tape.json` back.

After you change an example, run `python tools/make_demo.py --all` to record the demos again. Then update the eval table in that example's `docs/design.md` from the new transcript.

---

Part of [AI for Engineers](https://ai4e.phenome.app). The course explains every piece of this code, week by week.
