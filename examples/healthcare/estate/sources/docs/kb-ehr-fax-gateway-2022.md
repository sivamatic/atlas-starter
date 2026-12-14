---
id: kb-ehr-fax-gateway-2022
title: Troubleshooting RightFax v10 inbound referral gateway
kind: kb
owner: it-ops
version: "2022.1"
effective: 2022-06-14
status: stale
supersedes: ""
acl: staff, admin
render:
  - wiki-html
defects:
  - D-010
extract: true
---
## Restarting the RightFax v10 spooler
When inbound specialist faxes stop appearing in the shared `\\FAX-SRV-01\Inbound` folder, log into the legacy Windows Server 2016 RightFax v10 console and restart the `RFDocTransport` service.

## Paper jam fallback
If the physical Brooktrout T1 fax board drops carrier, print queued referrals on Tray 2 of the Main Clinic copier and hand-carry them to the referral coordinator desk.
## Legacy appliance troubleshooting notes (Archived — 2022)
During 2021–2022, Main Clinic and Eastside Annex ran an on-premise analog FaxServer v4.1 box connected to two copper POTS phone lines in the basement telecom closet. Common failures included busy-signal drops after 3:00 PM when regional radiology clinics batched reports, jammed thermal tray headers, and manual TIFF-to-PDF folder imports into the legacy EHR document inbox.

## Decommissioning status
This hardware appliance was physically retired in May 2024 and replaced by the cloud-hosted CloudFax EHR Bridge (`CFX-INBOUND-01`, documented in `runbook-cloudfax-ehr-bridge`). None of the IP addresses, local SMB shares, or service restart commands on this stale page apply to Larchmere's current 2026 infrastructure (`D-009`). Staff experiencing inbound fax delays should contact Samir Haddad in `#ehr-support` rather than following these 2022 instructions.
