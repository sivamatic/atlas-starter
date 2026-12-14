# Pod pack: bank

Synthetic data, made for this course. Every name, number and system here is invented.

Atlas works as the assistant for Corvane Bank, a made-up retail and private bank. Users: retail advisors, a private banker, a compliance officer and an intern with no access.
Research notes are split by region, private banking fees are for private bankers, and insider lists are for compliance.

- 7 documents in `kb/`, 17 golden cases in `golden.json`, people and groups in `users.json`.
- `demo.md` is a real offline run of the solved build (`python tools/make_demo.py bank`).
- Try it after Week 2 (the gate needs your retrieval code): `ATLAS_DATA_DIR=examples/bank` (PowerShell: `$env:ATLAS_DATA_DIR="examples/bank"`), then
  `python tools/eval_gate.py --data-dir examples/bank --compare`.
