---
id: sop-major-incident
title: Major incident SOP
kind: sop
owner: service-desk
version: 3.0
effective: 2026-09-01
status: current
supersedes: ""
acl: "it-staff, service-desk"
render: [md, pdf, docx, pdf-scan]
defects: []
---
## When it is major

A major incident is sev1: one service down or degraded for many people, a security event, or a vendor outage that blocks a region. INC-2041 is major. A single laptop is not, even if the caller is a director. The desk lead, Luis Ortega, confirms severity within 15 minutes of the first signal.

## Roles

Incident lead runs the bridge. For a network sev1 the incident lead is the network lead, Chris Okonkwo, or a delegate he names. Communications is the service desk. Scribe writes times in UTC. A scribe who writes '10pm' with no zone creates the timezone defect the October bridge actually hit. Say 22:00 UTC or 17:00 Austin.

## First 30 minutes

Open the parent ticket. Set the status page. Publish a workaround if one exists, in language all staff can follow, with no node names. For INC-2041 that workaround is GlobalConnect, Settings, Gateway, US-East. Start a bridge channel #vpn-incident. Page the vendor if the change window just ended. Do not roll back firmware in these 30 minutes.

## Vendor

GlobalConnect sev1 response in the contract is 15 minutes, and the resolve target is 4 hours. The vendor case id looks like GC-88421. The case id is not the incident id. INC-2041 and GC-88421 are a pair, not aliases. A memo that writes INC2041 or GC-2041 is the inconsistent-id defect.

## Status cadence

Update the status page every 60 minutes while the workaround is the only mitigation, even if the text does not change. 'Fix expected today' must be removed if the day ends. Do not leave 'today' up on the next morning. That sentence is already a risk on 28 October.

## Close

Close only when the gateway holds sessions on Automatic for 60 minutes and the vendor case is resolved or explicitly deferred by the network lead. Then tell users to switch back to Automatic. Leaving a company on US-East after the close wastes the EU-West capacity and hides the next fault.

## After

A postmortem draft may be started. It must not be published as current while the incident is open. The October draft that is already in the wiki is a defect. Review actions have owners and dates. 'Be more careful' is not an action.
