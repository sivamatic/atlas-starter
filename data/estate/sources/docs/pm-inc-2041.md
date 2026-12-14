---
id: pm-inc-2041
title: INC-2041 postmortem (draft)
kind: postmortem
owner: it-network
version: 0.3
effective: 2026-10-28
status: draft
supersedes: ""
acl: "it-staff, it-network"
render: [md, wiki-html, pdf, pdf-scan]
defects: [D-009, D-035, D-036]
---
## Not ready to publish

The incident is open. This draft was exported to the wiki so the bridge could comment. Publishing a draft postmortem is a defect. Facts below are the bridge's best view on 28 October, not a closed record. Do not quote the 'root cause' line to all staff. There is no agreed root cause yet.

## Timeline in UTC

26 October 22:00 UTC, CHG-4418 window starts. 27 October 00:40 UTC, packet loss on vpn-euw-02 after firmware 6.2.14. 01:15 UTC, INC-2041 opened by Jo Alvarez. 01:40 UTC, vendor case GC-88421 opened. 08:10 UTC, US-East workaround posted for all staff. 28 October, still open, fix expected today on the status page. A line in the draft that says the window started at 10pm is ambiguous. 10pm Dublin is 21:00 UTC. 10pm Austin is 03:00 UTC the next day. The window was 22:00 UTC. Use that.

## Impact

EU-West sessions drop every few minutes. US-East is not affected. User tickets are linked to the parent, including Priya Nair's INC-2188. The resolve SLA on the parent was missed. That is a fact. The credit conversation with the vendor waits until the case closes.

## What we will not write yet

We will not write that rollback should have been immediate. The network lead has not approved a rollback. A draft that recommends rollback as the lesson conflicts with the live runbook. Delete that recommendation before this page leaves draft.

## Ids

The draft body also says INC2041 and GC-2041 in the scribe notes at the bottom. Those are not ids. The ids are INC-2041 and GC-88421. Inconsistent ids are a defect in this file. Fix the scribe notes before anyone embeds the page.
