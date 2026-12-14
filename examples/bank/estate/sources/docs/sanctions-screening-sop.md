---
id: sanctions-screening-sop
title: "SOP: Sanctions Screening Hit Escalation"
kind: sop
owner: compliance
version: "2.1"
effective: "2026-09-01"
status: current
supersedes: ""
acl: advisors-all
render: [md]
defects: []
---

## Immediate hold on potential matches
When an inbound or outbound wire or a new client onboarding triggers a potential match against EU, UN, OFAC or MAS sanctions lists, the payment or onboarding is held automatically in the Sanctions Queue. Advisors see a status of `pending_compliance_review`.

## Advisor responsibilities
1. Do not promise the client a release time and do not disclose specific sanctions list match details while Compliance investigates.
2. If Compliance requests secondary identifiers (date of birth, passport number, full intermediary address) to discount a false positive, request those details neutrally through the encrypted client portal.
3. True matches are frozen immediately by the MLRO and reported to the Ministry of Finance / MAS within statutory deadlines.
## Escalation & Payment Hold Protocol

When an inbound or outbound wire triggers a potential sanctions name match, the payment is automatically quarantined in the Sanctions Filter queue and must never be manually released by branch or advisory staff. Operations analysts must document match-disposition evidence (date of birth, nationality, passport number, corporate ownership) within 4 business hours for false positives.

## True or Unresolved Matches

Any confirmed or unresolved match against EU, UN, OFAC, or MAS lists must be escalated immediately to Compliance Sanctions Advisory, with strict prohibition on alerting or tipping off the customer while regulatory review is underway.
