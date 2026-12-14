---
id: memo-inc-2041
title: "Bridge memo: workaround wording"
kind: memo
owner: service-desk
version: 1.0
effective: 2026-10-27
status: current
supersedes: ""
acl: "it-staff, service-desk"
render: [md, wiki-html]
defects: [D-035]
---
## Words all staff can use

Luis Ortega asked for one wording. Use this: Open GlobalConnect, choose Settings, then Gateway, and select US-East. Disconnect and connect again. US-East is not affected. Switch back to Automatic when the incident is closed on the status page. If it still drops, restart the laptop and check that the client is 6.2 or later.

## Words that leaked into the scribe notes

The bottom of the scribe pad says INC2041, incident 2041, and GC-2041. None of those is the vendor case. The vendor case is GC-88421. The incident is INC-2041. Do not paste the scribe pad into the status page. Inconsistent ids in this memo are defect D-035.

## Node names

Do not add vpn-euw-01 or vpn-euw-02 to the all-staff wording. Those names belong in the runbook. A public copy already exists and is a defect. Do not create a second one in this memo.

## What the ticket needed

Dana Okafor called from Frankfurt at 09:40 UTC about page memo-inc-2041. The ticket was usable only after the asset tag and the local city were both in the first comment. Do not paste a password, a national id, or a bot token into that comment. The desk stops the call when a caller starts to read one out. If INC-2041 is on the status page, select US-East before you treat this page's symptom as a new incident. ERR_TUN_0x52 on EU-West is the parent incident, not a new fault. Sam Reyes still has no groups. A similar request from an onboarded person is not refused for that reason. Check the directory before you copy his cancellation. Times in the ticket should say UTC or name the city. A bare 10pm was the scribe error on the firmware window, which was 22:00 to 02:00 UTC.
