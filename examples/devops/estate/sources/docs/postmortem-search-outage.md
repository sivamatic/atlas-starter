---
id: postmortem-search-outage
title: Postmortem - search outage on 9 September
kind: postmortem
owner: discovery-team
version: '2.0'
effective: '2026-09-16'
status: current
supersedes: ''
acl: engineering
render:
- md
- wiki-html
defects: []
---
## Summary
Search was down for 47 minutes on 9 September. The TLS certificate on search-gateway expired because the renewal job had been failing silently for three weeks.

## Root cause and actions
Root cause: the certificate renewal job had no alert on failure. Actions: alert when any certificate expires within 14 days, and add the renewal job to the weekly on-call checklist.

## Learning review
The weekly checklist catches a missed renewal, but a checklist alone depends on somebody noticing a gap. Alert on the remaining validity before the gap becomes a customer outage. The interval of 47 minutes measures user impact, not the age of the renewal fault. Preserve both clocks in the review. The later December chain problem is a different failure: a valid leaf without its intermediate can still break new connections. Do not merge the two incidents on the word certificate alone.

## Closure evidence
For the expiry alert, the discovery owner must show an alert delivery while a test certificate is inside the 14-day window and a clean check outside it. A screenshot of the alert rule alone does not demonstrate delivery. For the checklist action, attach a dated on-call review showing the last successful renewal and the next expected run. Do not mark the job fixed merely because someone installed a fresh certificate. That changes the immediate expiry date without restoring the renewal path.
