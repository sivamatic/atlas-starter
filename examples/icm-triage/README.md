# Pod pack: icm-triage

Synthetic data, made for this course. Every name, number and system here is invented.

Atlas works as the assistant for Quillstone, a made-up software company. Users: an incident manager, engineers, a security engineer and a support lead.
The Sev 1 bridge commands are for incident managers only, and the breach procedure is for security only.

The full data estate for this pack is the incident-management slice of the [DevOps estate](../devops/estate).

- 6 documents in `kb/`, 15 golden cases in `golden.json`, people and groups in `users.json`.
- `demo.md` is a real offline run of the solved build (`python tools/make_demo.py icm-triage`).
- Try it after Week 2 (the gate needs your retrieval code): `ATLAS_DATA_DIR=examples/icm-triage` (PowerShell: `$env:ATLAS_DATA_DIR="examples/icm-triage"`), then
  `python tools/eval_gate.py --data-dir examples/icm-triage --compare`.
