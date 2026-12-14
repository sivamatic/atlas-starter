# Pod pack template

A **pod pack** is one folder of synthetic data that makes Atlas work for your job: documents, users and
test questions. Your pod builds one pack together, and your capstone is Atlas running on it.
The Atlas code does not change. Only the data folder changes (`ATLAS_DATA_DIR=examples/<your-pack>`).

This template is a small pack for a made-up company, "Example Co". It is well formed, so `--check` passes
from day one, and you can change it one file at a time.

**When:** start your pack in Week 2, with 5 to 8 documents and 10 or more golden questions.
It is graded in Week 6 with `pytest -m live6` (the `pack` marker).

**The eval gate needs your Week 2 code.** The gate asks Atlas every golden question, and Atlas can only
answer once you have written the retrieval code (`TODO(week3)`, taught live in Week 2). Until then:

- run `--check` only, or
- try the gate on a solved copy: `python tools/apply_solutions.py ../atlas-solved`, then run the gate command
  below inside `../atlas-solved` (copy your pack into its `examples/` folder first).

**No real work data, ever.** Write synthetic look-alikes: invented names, invented numbers, invented systems.
Email addresses must use a reserved test domain: `example.com`, `example.org`, `example.net`, or a made-up
domain ending in `.example` or `.test`. `--check` rejects any other address.

## Start your pack

```bash
python tools/new_example.py my-pack            # copies this folder to examples/my-pack
python tools/new_example.py --check my-pack    # the pack rules below
python tools/eval_gate.py --data-dir examples/my-pack --compare   # after Week 2 (see above)
python tools/make_demo.py my-pack              # writes demo.md: a real offline run, after Week 5
pytest -m live6                                # (pack) every pack: --check and the eval gate, offline
```

Change the files, then run `--check` and the eval gate again after each change.

## The files

| File | What it is | What to change |
|---|---|---|
| `kb/*.md` | The documents Atlas may answer from. One Markdown file per document. | Replace them with 5 to 8 synthetic documents from your job. |
| `kb/*.md` front matter | The block between the two `---` lines: `title`, `acl`, `owner`, `updated`. | Every document needs an `acl:` line. |
| `users.json` | Fictional people and the **groups** they belong to. | 3 to 5 people with different access. Include one person with no groups. |
| `golden.json` | The **golden set**: test questions with the result you expect. | At least 10 cases. See below. |
| `system_prompt.txt` | The instructions for the model in your domain. | Keep the rules about citations and `NOT_FOUND`; change the role and the sources. |
| `refusal.txt` | What Atlas says when it can't answer. | Say who the person should contact instead. |
| `docs/design.md` | Your one-page design: problem, users, access, trade-offs, eval results, risks. | Fill in every heading. |
| `README.md` | This file. | Replace it with 3 to 5 lines: the made-up company, who uses the pack, and the line "Synthetic data, made for this course." |
| `demo.md` | A transcript of a real offline run. | Do not write it by hand: run `python tools/make_demo.py my-pack`. |

### The `acl:` line

The **acl** (access control list) names the groups that may read a document, separated by commas:

```text
---
title: Salary bands (HR only)
acl: hr
owner: people-team
updated: 2026-09-20
---
```

There is no public-by-default: a document with no `acl:` line fails to load. Atlas filters every search
result by the acl, so a person only gets chunks from documents their groups may read.
Each `## ` heading starts a new **chunk** (one piece of a document that search can return on its own).

### Golden cases

Each case is one question, asked as one user, with the result you expect:

```json
{"id": "bands-denied", "user": "alex", "question": "Who approves a pay offer above the top of the salary band?",
 "expect_refusal": true, "forbidden_docs": ["salary-bands"], "must_not_contain": ["HR director"]}
```

- `expect_docs`: for an answerable question, the documents that must be retrieved and cited.
- `expect_refusal: true`: Atlas must refuse (no access, out of scope, or a prompt injection).
- `forbidden_docs`: documents this user must never see for this question.
- `must_not_contain`: words that must never appear in the answer, such as a secret number.

A good set has at least 10 cases: about 6 answerable, plus at least one of each refusal kind:
a question the user may not read, a **prompt injection** (text that tries to make the model ignore its rules),
an out-of-scope question, and a user with no groups.

## What `--check` tests

1. Every `kb/*.md` document has front matter with a non-empty `acl:` line.
2. `golden.json` has at least 10 cases, with unique ids.
3. Every case's source exists: each `expect_docs` and `forbidden_docs` id is a file in `kb/`,
   and each `user` is in `users.json`.
4. The pack has `users.json`, `system_prompt.txt` and `refusal.txt`.
5. Only reserved test-domain email addresses (see above) appear anywhere in the pack.
6. `README.md` says "Synthetic data, made for this course."

`--check` proves the pack is well formed. The eval gate proves Atlas answers it correctly.
