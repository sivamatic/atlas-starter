---
id: sop-wire-recall-fraud
title: "SOP: Urgent Wire Recall and APP Scam Response"
kind: sop
owner: fraud-ops
version: "3.0"
effective: "2026-09-15"
status: current
supersedes: ""
acl: advisors-all
render: [md]
defects: []
---

## The 15-minute recall window
When a client reports a suspected Authorised Push Payment (APP) scam or misdirected wire, every minute counts. Advisors must trigger the Urgent Wire Recall workflow in Payments Ops within **15 minutes** of notification, freeze all saved beneficiary templates, and place a temporary outbound block on the client's online banking session.

## Escalation and reimbursement
Log a Fraud Incident case linked to the exact `tx_id`, advise the client to file a local police report, and transfer the case to Fraud Operations for beneficiary-bank SWIFT `camt.056` recall messaging. Eligible retail APP scam claims are assessed for reimbursement up to 85,000 EUR within 15 business days.
## Immediate Containment & SWIFT Recall

Upon a client reporting an Authorised Push Payment (APP) scam or unauthorised wire transfer, the advisor must freeze online banking credentials if compromise is suspected, log a Fraud Incident ticket immediately, and instruct Payments Operations to issue an urgent SWIFT `camt.056` / SEPA recall message within 30 minutes of notification.

## Client Support & Reimbursement Assessment

Simultaneously, the advisor must check for vulnerability indicators, advise the client to file a local police report, and log a formal complaint record if the client disputes liability so statutory 2-business-day acknowledgement and 8-week resolution clocks are tracked accurately.
