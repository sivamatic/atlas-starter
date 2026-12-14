# Pod pack: mortgage-docs

Synthetic data, made for this course. Every name, number and system here is invented.

Atlas works as the assistant for Harbor Lending, a made-up mortgage lender. Users: a loan processor, an underwriter, a QC auditor and a compliance officer.
Underwriting limits, the QC audit sample and fair lending reviews are each for one group only.

- 6 documents in `kb/`, 15 golden cases in `golden.json`, people and groups in `users.json`.
- `demo.md` is a real offline run of the solved build (`python tools/make_demo.py mortgage-docs`).
- Try it after Week 2 (the gate needs your retrieval code): `ATLAS_DATA_DIR=examples/mortgage-docs` (PowerShell: `$env:ATLAS_DATA_DIR="examples/mortgage-docs"`), then
  `python tools/eval_gate.py --data-dir examples/mortgage-docs --compare`.
