---
id: runbook-cloudfax-ehr-bridge
title: Runbook - CloudFax EHR inbound and outbound referral bridge
kind: runbook
owner: it-ops
version: "2026.2"
effective: 2026-09-05
status: current
supersedes: kb-ehr-fax-gateway-2022
acl: staff, admin
render:
  - md
  - wiki-html
defects: []
---
## Architecture overview
Larchmere decommissioned the legacy RightFax v10 server in 2024. All clinic fax numbers — including central referral intake `206-555-0190` — route through the HIPAA-compliant **CloudFax EHR Bridge** (`fax.larchmere.example`) over TLS 1.3 directly into the EHR Document Intake Queue.

## Troubleshooting delayed faxes
1. Check `https://status.cloudfax.example` and the EHR Interface Monitor (`CFX-INBOUND-01`).
2. If inbound faxes queue for > 15 minutes, Samir Haddad restarts the `cloudfax-bridge-worker` systemd unit and verifies webhook delivery receipts.
3. For unreadable or skewed external faxes (common with 150-DPI thermal faxes), coordinators flag the document as `RESCAN_REQUIRED` and call the sending specialist office to request a clean digital PDF via Direct Secure Messaging (`referrals@larchmere.example`).
## Architecture and health monitoring
Larchmere replaced its legacy on-premise fax server with the HIPAA-compliant CloudFax EHR Bridge (`CFX-INBOUND-01`), which receives inbound specialist referrals, lab faxes, and payer bulletins over TLS 1.3 webhooks and deposits PDFs directly into the EHR Referral Intake Work Queue within 60 seconds.

## Standard troubleshooting steps for EHR Support (`samir`)
1. **Verify webhook heartbeat**: Check `CFX-INBOUND-01` health metrics; average delivery latency should remain under 60 seconds with HTTP 200 acknowledgements.
2. **Low-DPI or skewed fax handling**: When an external clinic transmits a noisy 150-DPI thermal fax causing OCR errors (`72148` -> `7214B`) or sideways orientation (`D-017`, `D-018`), do **not** retry automated OCR blindly; flag the queue item `RESCAN_REQUIRED` and ask Carlos Mendez to request a native digital PDF via Direct Secure Messaging.
3. **Outage fallback**: If CloudFax webhook delivery stalls for > 15 minutes, notify `#ehr-support` (zero PHI in chat) and activate the encrypted vendor portal download queue until automated webhook replay completes.
