# Pod pack: devops

Synthetic data, made for this course. Every name, number and system here is invented.

Atlas works as the assistant for Quillstone, a made-up software company. Users: an on-call engineer, a backend engineer, a security engineer and a product manager.
Runbooks are for on-call, and the credential-leak procedure is for security only.

- 6 documents in `kb/`, 14 golden cases in `golden.json`, people and groups in `users.json`.
- `demo.md` is a real offline run of the solved build (`python tools/make_demo.py devops`).
- Try it after Week 2 (the gate needs your retrieval code): `ATLAS_DATA_DIR=examples/devops` (PowerShell: `$env:ATLAS_DATA_DIR="examples/devops"`), then
  `python tools/eval_gate.py --data-dir examples/devops --compare`.
