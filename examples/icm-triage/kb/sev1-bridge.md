---
title: Sev 1 bridge procedure (incident managers only)
acl: incident-managers
owner: incident-management
updated: 2026-11-08
---
## Opening the bridge
Open the bridge with: icmctl bridge open --sev 1 --incident <id>. Invite the owning team, the communications lead and the support lead.

## Executive escalation
If a Sev 1 lasts longer than 60 minutes, page the duty director with: icmctl escalate --level director. Record every decision in the incident timeline.
