# Pod pack: healthcare

Synthetic data, made for this course. Every name, number and system here is invented.

Atlas works as the assistant for Larchmere Community Clinic, a made-up clinic. Users: front desk, billing, a physician, a nurse and an agency temp with no access.
Lab result rules are for clinical staff and billing claims for billing. There is no patient data, so a question about a patient must be refused.

- 6 documents in `kb/`, 18 golden cases in `golden.json`, people and groups in `users.json`.
- `demo.md` is a real offline run of the solved build (`python tools/make_demo.py healthcare`).
- Try it after Week 2 (the gate needs your retrieval code): `ATLAS_DATA_DIR=examples/healthcare` (PowerShell: `$env:ATLAS_DATA_DIR="examples/healthcare"`), then
  `python tools/eval_gate.py --data-dir examples/healthcare --compare`.
