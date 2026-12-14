---
id: review-inc-4107
title: 'INC-4107: blameless review of publication delay'
kind: postmortem
owner: platform team
version: '2.0'
effective: '2026-12-10'
status: current
supersedes: ''
acl: engineering
render:
- md
- pdf
- docx
- pdf-scan
defects: []
---
## Customer impact
Customers in east had trouble trying to read an incident update. Severity: Sev2. Impact began 2026-12-08T09:21:00Z and lasted 32 minutes. The service was status-publisher.

## What happened
CHG-8107 reached the east ring as DEP-6107, revision 26.12.8, at 2026-12-08T09:02:00Z. A draft acknowledgement was counted as a public write. The first failed customer check for status-publisher was at 09:21 UTC, not the moment of deployment.

## Action register
Action: require public revision read-back in the communications drill. Accountable role: communications duty steward. Due: 2026-12-25. Evidence for closure: a test run on the affected ring with an independent check to read the published revision from a clean session.

## Timeline receipt
| Event | UTC | Evidence |
|---|---|---|
| Release reached east | 2026-12-08T09:02:00Z | DEP-6107 |
| Customer impact started | 2026-12-08T09:21:00Z | INC-4107 |
| Recovery observed | 2026-12-08T09:53:00Z | 32 minutes of impact |

## Acknowledgement was not delivery
The editor displayed a saved revision, and the draft worker legitimately acknowledged it. The public page still served the previous revision. The communication lead did not ask the editor operator to resend blindly: duplicate public writes would confuse the next update sequence. They retained the approved revision number, observed public revision and read-back clock. The recovery check was a new public session, not a second preview from the same signed-in browser.
