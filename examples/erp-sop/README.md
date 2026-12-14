# Pod pack: erp-sop

Synthetic data, made for this course. Every name, number and system here is invented.

Atlas works as the assistant for Northwind Manufacturing, a made-up company. Users: a buyer, accounts payable, a financial controller and a warehouse supervisor.
Vendor bank changes and the month-end close are for finance only.

- 6 documents in `kb/`, 15 golden cases in `golden.json`, people and groups in `users.json`.
- `demo.md` is a real offline run of the solved build (`python tools/make_demo.py erp-sop`).
- Try it after Week 2 (the gate needs your retrieval code): `ATLAS_DATA_DIR=examples/erp-sop` (PowerShell: `$env:ATLAS_DATA_DIR="examples/erp-sop"`), then
  `python tools/eval_gate.py --data-dir examples/erp-sop --compare`.
