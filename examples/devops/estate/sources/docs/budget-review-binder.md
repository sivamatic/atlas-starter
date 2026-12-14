---
id: budget-review-binder
title: 'Quarterly objective council: service charters and review evidence'
kind: memo
owner: sre
version: '2.0'
effective: '2026-12-10'
status: current
supersedes: ''
acl: engineering
render:
- pdf
defects:
- D-024
---
## Exhibit slo-checkout-api | checkout-api: good events and the rolling budget
### Objective
The checkout-api objective is 99.95% good eligible events over a rolling 28-day window. For 100,000 eligible checkout-api operations this permits 50 bad events. This charter measures the ability to submit an order; the budget unit is an operation, not a minute.

### Receipt boundary
A checkout starts when the service accepts a valid order submission. Count its completed attempt at the receipt boundary; loading a cart or fetching a product price is not a checkout. A success at the processor but a timeout before the receipt reaches the caller remains a bad checkout. Preserve the basket reference so that an internal retry is not counted as another customer's purchase.

### Worked window
From 15 November through 12 December 2026 inclusive, checkout-api recorded 3,837,334 eligible operations and 1,960 bad ones over 28 completed UTC days. The unrounded allowance was 1,918.667 events. Subtract the observed failures and report -41.33 remaining. The payments team owes a recovery review; negative balance pauses discretionary checkout-api changes.

### Decision evidence
Source: slo_measurements. Named query: `budget_remaining(service_id='checkout-api', start_day='2026-11-15', end_day='2026-12-12')`. Selected partition: checkout-api, 28 completed UTC days.

Do not buy back the deficit by excluding slow authorizations after the fact. Checkout owns the time to finish an order, including the portion spent waiting for its own client deadline.

## Exhibit release-checkout-api | CHG-8100: release 26.12.1 for checkout-api
### Release receipt
Change CHG-8100 allowed the team to switch the gateway client timeout profile. Deployment DEP-6100 landed in west at 2026-12-01T08:48:00Z. Release label: 26.12.1; service: checkout-api; accountable rotation: payments-primary.

### Timeout profile split
The reviewer wanted the first authorization attempt and a follow-up attempt to use their distinct deadlines. The canary test therefore needs a deliberately slow first authorization as well as a fast success. Looking only at immediate successes would exercise neither deadline. Keep the order receipt tied to its original basket when comparing the two paths.

### What would stop expansion
A worker refresh was not the experiment. Read the selected profile from the west release ring and compare it with the unchanged population. A processor that answers eventually can still leave too little time for checkout to write the receipt. Stop expansion if the new ring alone produces gateway timeouts.

### Incident annotation
INC-4100; west; impact began 2026-12-01T09:00:00Z, 12 minutes after DEP-6100. Observation: The canary used the short timeout even on the first attempt.

The failed checkout left a useful pair of receipts: the gateway saw an authorization attempt, while checkout did not produce the expected timely order receipt. The payments steward can replay that boundary without reusing any customer's purchase data.

## Exhibit review-inc-4100 | INC-4100: blameless review of checkout 5xx
### Customer impact
Customers in west had trouble trying to submit an order. Severity: Sev2. Impact began 2026-12-01T09:00:00Z and lasted 18 minutes. The service was checkout-api.

### What happened
CHG-8100 reached the west ring as DEP-6100, revision 26.12.1, at 2026-12-01T08:48:00Z. The canary used the short timeout even on the first attempt. The first failed customer check for checkout-api was at 09:00 UTC, not the moment of deployment.

### Action register
Action: pin a timeout contract test to the slow authorization fixture. Accountable role: payments release steward. Due: 2026-12-18. Evidence for closure: a test run on the affected ring with an independent check to watch the 5xx rate for 10 minutes.

### Timeline receipt
| Event | UTC | Evidence |
|---|---|---|
| Release reached west | 2026-12-01T08:48:00Z | DEP-6100 |
| Customer impact started | 2026-12-01T09:00:00Z | INC-4100 |
| Recovery observed | 2026-12-01T09:18:00Z | 18 minutes of impact |

### Imported sidebar
Space home / Search / Recently visited / People / Create / Starred / Request access / Back to space home

### Which time was the outage start?
At 08:48 the west controller recorded the release marker. The probe did not fail until 09:00. Counting both as impact would add 12 minutes and misstate the SLO loss. The scribe corrected the timeline instead of editing the original observation. The last confirmed failed purchase belonged to the short-timeout ring. By 09:18 the fresh basket probe and the user-facing receipt agreed. The recovery interval is not a standing authorization to run the same mitigation on another region.

## Exhibit slo-search-gateway | search-gateway: good events and the rolling budget
### Objective
The search-gateway objective is 99.9% good eligible events over a rolling 28-day window. For 100,000 eligible search-gateway operations this permits 100 bad events. This charter measures the ability to search the catalogue; the budget unit is an operation, not a minute.

### New TLS connection
For discovery, count an eligible search request at the customer-facing edge. A fresh client unable to negotiate the TLS chain cannot search and is a failure even if the origin answers a health check. Keep warm and cold connection diagnostics separate from the objective denominator. Maintenance probes used only to check a certificate are test traffic, not customer requests.

### Worked window
From 15 November through 12 December 2026 inclusive, search-gateway recorded 4,215,849 eligible operations and 5,309 bad ones over 28 completed UTC days. The unrounded allowance was 4,215.849 events. Subtract the observed failures and report -1,093.15 remaining. The discovery team owes a recovery review; negative balance pauses discretionary search-gateway changes.

### Decision evidence
Source: slo_measurements. Named query: `budget_remaining(service_id='search-gateway', start_day='2026-11-15', end_day='2026-12-12')`. Selected partition: search-gateway, 28 completed UTC days.

Report an empty fresh-connection sample as missing evidence, not perfect availability. The expiry alert from the September review still matters; it cannot measure December's failure to serve the intermediate.

## Exhibit release-search-gateway | CHG-8101: release 26.12.2 for search-gateway
### Release receipt
Change CHG-8101 allowed the team to rotate the staged certificate chain. Deployment DEP-6101 landed in east at 2026-12-02T08:50:00Z. Release label: 26.12.2; service: search-gateway; accountable rotation: discovery-primary.

### Empty-cache acceptance
The release artifact contained a staged chain. The change reviewer asked for a probe without cached intermediate certificates, directed to the actual regional edge. Record the certificate chain seen on the wire, not just its subject name. A leaf may have weeks of validity and still be unusable to a new client.

### What would stop expansion
Keep the old bundle available for comparison. Warm connections that survive a deployment cannot certify the new bundle. If the clean handshake and the pooled query disagree, hold the edge rollout while discovery inspects the served chain; do not treat a successful origin renewal as acceptance.

### Incident annotation
INC-4101; east; impact began 2026-12-02T09:03:00Z, 13 minutes after DEP-6101. Observation: One edge served the leaf certificate without its intermediate.

A reviewer opening the release receipt later should look for a trace from a fresh handshake at the named edge. A cached browser that displays search results is a useful control, but it does not demonstrate what was served on a new connection.

## Exhibit review-inc-4101 | INC-4101: blameless review of TLS negotiation failures
### Customer impact
Customers in east had trouble trying to search the catalogue. Severity: Sev2. Impact began 2026-12-02T09:03:00Z and lasted 20 minutes. The service was search-gateway.

### What happened
CHG-8101 reached the east ring as DEP-6101, revision 26.12.2, at 2026-12-02T08:50:00Z. One edge served the leaf certificate without its intermediate. The first failed customer check for search-gateway was at 09:03 UTC, not the moment of deployment.

### Action register
Action: test the full chain from an empty trust cache before promotion. Accountable role: discovery release steward. Due: 2026-12-19. Evidence for closure: a test run on the affected ring with an independent check to verify both chain and expiry from outside the edge.

### Timeline receipt
| Event | UTC | Evidence |
|---|---|---|
| Release reached east | 2026-12-02T08:50:00Z | DEP-6101 |
| Customer impact started | 2026-12-02T09:03:00Z | INC-4101 |
| Recovery observed | 2026-12-02T09:23:00Z | 20 minutes of impact |

### Why the expiry alarm stayed quiet
The active leaf still had validity left. The fault was an incomplete chain at the edge, so a successful renewal and a green expiry alert were both possible during impact. Cached clients could reuse an intermediate and hide the issue. The panel kept the September expiry action open for its own evidence, but did not call December a repeat of that root cause. The new acceptance test starts with an empty trust cache and requires a complete chain.

## Exhibit slo-orders-db | orders-db: good events and the rolling budget
### Objective
The orders-db objective is 99.95% good eligible events over a rolling 28-day window. For 100,000 eligible orders-db operations this permits 50 bad events. This charter measures the ability to read the latest order; the budget unit is an operation, not a minute.

### Fresh read boundary
Count completed order reads, not primary commit acknowledgements. A successful response containing an older order watermark fails the freshness contract when the customer asked for the latest order. A replica-lag gauge explains why reads may be bad; it is not itself a count of bad customer operations. Separate reads redirected to a healthy replica from responses still served by the lagging one.

### Worked window
From 15 November through 12 December 2026 inclusive, orders-db recorded 4,578,571 eligible operations and 2,807 bad ones over 28 completed UTC days. The unrounded allowance was 2,289.2855 events. Subtract the observed failures and report -517.71 remaining. The data platform team owes a recovery review; negative balance pauses discretionary orders-db changes.

### Decision evidence
Source: slo_measurements. Named query: `budget_remaining(service_id='orders-db', start_day='2026-11-15', end_day='2026-12-12')`. Selected partition: orders-db, 28 completed UTC days.

The ledger's bad-read count and the maximum replay lag have different units. An operator cannot convert seconds of lag into a number of failed reads without knowing which customer requests used that replica.

## Exhibit release-orders-db | CHG-8102: release 26.12.3 for orders-db
### Release receipt
Change CHG-8102 allowed the team to move report readers into the bounded pool. Deployment DEP-6102 landed in central at 2026-12-03T08:52:00Z. Release label: 26.12.3; service: orders-db; accountable rotation: data-primary.

### Reader pool rollout
The scheduler change redirected report reads, not order writes. Its release gate has two sides: completed writes must keep advancing on the primary and both readers must replay those commits. The owner selected reports with active snapshots because a warmed-up idle replica provides little evidence about contention.

### What would stop expansion
Observe a fresh order through each serving endpoint before moving more readers. An old report on one replica and a fresh report on the other point to different mitigations than a stalled primary. Preserve the reader identity when collecting samples, even if the operations dashboard normally groups them together.

### Incident annotation
INC-4102; central; impact began 2026-12-03T09:06:00Z, 14 minutes after DEP-6102. Observation: A report held its snapshot while new orders continued to commit.

Sign off only after the reporting path observes an order committed during the experiment. A query that succeeds against a pre-existing order gives no evidence that the redirected reader can replay a new write. Preserve the sample start and end watermarks.

## Exhibit review-inc-4102 | INC-4102: blameless review of replica lag
### Customer impact
Customers in central had trouble trying to read the latest order. Severity: Sev2. Impact began 2026-12-03T09:06:00Z and lasted 22 minutes. The service was orders-db.

### What happened
CHG-8102 reached the central ring as DEP-6102, revision 26.12.3, at 2026-12-03T08:52:00Z. A report held its snapshot while new orders continued to commit. The first failed customer check for orders-db was at 09:06 UTC, not the moment of deployment.

### Action register
Action: add a replay-watermark assertion to the report pool rollout. Accountable role: data reliability steward. Due: 2026-12-20. Evidence for closure: a test run on the affected ring with an independent check to compare replay position on both read replicas.

### Timeline receipt
| Event | UTC | Evidence |
|---|---|---|
| Release reached central | 2026-12-03T08:52:00Z | DEP-6102 |
| Customer impact started | 2026-12-03T09:06:00Z | INC-4102 |
| Recovery observed | 2026-12-03T09:28:00Z | 22 minutes of impact |

### Reconciling two dashboards
The write graph counted committed orders on the primary. The reporting check waited until a fresh order was visible through the read pool. They were measuring different boundaries, and neither graph needed to be wrong. The review retained both values with their replica IDs rather than publishing an average delay. The corrected report identified a long-held snapshot. Future reviews must retain the serving endpoint whenever a replica lag sample is submitted as customer impact evidence.

## Exhibit slo-payment-gateway | payment-gateway: good events and the rolling budget
### Objective
The payment-gateway objective is 99.95% good eligible events over a rolling 28-day window. For 100,000 eligible payment-gateway operations this permits 50 bad events. This charter measures the ability to authorize a payment; the budget unit is an operation, not a minute.

### Definitive authorization outcome
For each accepted customer authorization, count the outcome within the promised request deadline. A definitive decline is a valid service response, not an outage. A timeout with unknown settlement is bad even when reconciliation later locates the accepted payment. Keep the logical reference stable so that one late response does not become two distinct paid operations.

### Worked window
From 15 November through 12 December 2026 inclusive, payment-gateway recorded 4,400,606 eligible operations and 2,107 bad ones over 28 completed UTC days. The unrounded allowance was 2,200.303 events. Subtract the observed failures and report 93.30 remaining. The payment-gateway balance is positive. There is no budget freeze from this window, but PAY-ONCALL still requires the normal change approval.

### Decision evidence
Source: slo_measurements. Named query: `budget_remaining(service_id='payment-gateway', start_day='2026-11-15', end_day='2026-12-12')`. Selected partition: payment-gateway, 28 completed UTC days.

Do not rewrite historical timeout outcomes to success simply because settlement completed later. Reconciliation resolves money movement; the SLO records the service response that the customer received at the deadline.

## Exhibit release-payment-gateway | CHG-8103: release 26.12.4 for payment-gateway
### Release receipt
Change CHG-8103 allowed the team to reduce the standby connector concurrency cap. Deployment DEP-6103 landed in west at 2026-12-04T08:54:00Z. Release label: 26.12.4; service: payment-gateway; accountable rotation: payments-primary.

### Standby concurrency cap
This rollout changes how much work may enter the standby connector. Test a delayed settlement batch alongside normal authorizations. The relevant counters are queue age, distinct logical payments and unknown outcomes. Comparing request throughput alone rewards repeated client attempts without showing whether a payment eventually settled.

### What would stop expansion
The integration owner asked the canary reviewer to follow one delayed reference through reconciliation. If the originating client times out and the processor later accepts the reference, keep the outcome unknown until the ledger resolves it. A blind replay under a new reference is not part of this release.

### Incident annotation
INC-4103; west; impact began 2026-12-04T09:09:00Z, 15 minutes after DEP-6103. Observation: The standby connector queued attempts behind a slow settlement batch.

Compare the unknown-outcome bucket before and after the standby cap changes. Apparent growth in authorization volume is not enough to call the rollout successful; a surge of retries from the same few delayed payments can produce that pattern. The release reviewer needs a resolved outcome, not another retry count.

## Exhibit review-inc-4103 | INC-4103: blameless review of authorization deadline misses
### Customer impact
Customers in west had trouble trying to authorize a payment. Severity: Sev2. Impact began 2026-12-04T09:09:00Z and lasted 24 minutes. The service was payment-gateway.

### What happened
CHG-8103 reached the west ring as DEP-6103, revision 26.12.4, at 2026-12-04T08:54:00Z. The standby connector queued attempts behind a slow settlement batch. The first failed customer check for payment-gateway was at 09:09 UTC, not the moment of deployment.

### Action register
Action: exercise a delayed settlement batch against the standby cap. Accountable role: payments integration steward. Due: 2026-12-21. Evidence for closure: a test run on the affected ring with an independent check to reconcile unknown outcomes before retry.

### Timeline receipt
| Event | UTC | Evidence |
|---|---|---|
| Release reached west | 2026-12-04T08:54:00Z | DEP-6103 |
| Customer impact started | 2026-12-04T09:09:00Z | INC-4103 |
| Recovery observed | 2026-12-04T09:33:00Z | 24 minutes of impact |

### What we could not infer
A timeout from Quillstone did not tell the desk whether the authorization had reached the processor. The incident record therefore kept unknown outcomes separate from definitive declines. A retry could make the front-end probe green without settling the customer's first attempt. The panel did not claim duplicated charges. It assigned a delayed-settlement rehearsal and required reconciliation by the original logical payment reference before accepting the follow-up as done.

## Exhibit slo-login-service | login-service: good events and the rolling budget
### Objective
The login-service objective is 99.99% good eligible events over a rolling 28-day window. For 100,000 eligible login-service operations this permits 10 bad events. This charter measures the ability to sign in; the budget unit is an operation, not a minute.

### Regional creation path
Measure eligible new sign-ins at session creation. Correctly rejected invalid credentials do not demonstrate an availability failure. Exclude synthetic health polls and look at existing-session validation on a separate chart; a high volume of warm validations can conceal an outage for new sign-ins in a less busy region. Use the region breakdown to assess severity even when the global budget is still positive.

### Worked window
From 15 November through 12 December 2026 inclusive, login-service recorded 4,262,257 eligible operations and 1,597 bad ones over 28 completed UTC days. The unrounded allowance was 426.2257 events. Subtract the observed failures and report -1,170.77 remaining. The identity team owes a recovery review; negative balance pauses discretionary login-service changes.

### Decision evidence
Source: slo_measurements. Named query: `budget_remaining(service_id='login-service', start_day='2026-11-15', end_day='2026-12-12')`. Selected partition: login-service, 28 completed UTC days.

The incident commander can declare a full regional sign-in outage without waiting for the monthly target to fail. The rolling balance governs release discretion; it does not determine the urgency of restoring fresh sessions.

## Exhibit release-login-service | CHG-8104: release 26.12.5 for login-service
### Release receipt
Change CHG-8104 allowed the team to roll out the regional session cache. Deployment DEP-6104 landed in east at 2026-12-05T08:56:00Z. Release label: 26.12.5; service: login-service; accountable rotation: identity-primary.

### Cold-session canary
The new cache participates when the customer starts a session. The release reviewer rejected a test that logged in once before the deployment and kept reusing that browser. It measured validation of an existing session, not the cold creation path. Stage a fresh fixture in the target region and hold a working fixture elsewhere for comparison.

### What would stop expansion
The region matters even when the global availability graph is green. If a returning user can continue but a new user in the release region cannot sign in, stop expanding. Keep the login error and ring label in the release receipt without copying session cookies.

### Incident annotation
INC-4104; east; impact began 2026-12-05T09:12:00Z, 16 minutes after DEP-6104. Observation: Returning sessions masked the failure in the regional cold path.

Before promoting beyond the regional cache, review two clearly labeled checks: one creates a session in the canary region and one validates an existing session there. The second may stay green even when the first is blocking every new customer.

## Exhibit review-inc-4104 | INC-4104: blameless review of session creation errors
### Customer impact
Customers in east had trouble trying to sign in. Severity: Sev1. Impact began 2026-12-05T09:12:00Z and lasted 26 minutes. The service was login-service.

### What happened
CHG-8104 reached the east ring as DEP-6104, revision 26.12.5, at 2026-12-05T08:56:00Z. Returning sessions masked the failure in the regional cold path. The first failed customer check for login-service was at 09:12 UTC, not the moment of deployment.

### Action register
Action: introduce a regional cold-session gate for every identity release. Accountable role: identity duty steward. Due: 2026-12-22. Evidence for closure: a test run on the affected ring with an independent check to test a fresh sign-in in each region.

### Timeline receipt
| Event | UTC | Evidence |
|---|---|---|
| Release reached east | 2026-12-05T08:56:00Z | DEP-6104 |
| Customer impact started | 2026-12-05T09:12:00Z | INC-4104 |
| Recovery observed | 2026-12-05T09:38:00Z | 26 minutes of impact |

### Why the first aggregate looked healthy
The warm-session monitor answered through an already established session. During the first bridge turn support reported failure on new sign-in, not every request carrying an identity. The manager used the regional cold-session evidence to declare Sev 1. The original R-14 remained a draft; support verified R-14b independently after approval. The review counted the 26 minutes that fresh users could not sign in, rather than using the public notice time as the start of impact.

## Exhibit slo-token-service | token-service: good events and the rolling budget
### Objective
The token-service objective is 99.99% good eligible events over a rolling 28-day window. For 100,000 eligible token-service operations this permits 10 bad events. This charter measures the ability to refresh a session; the budget unit is an operation, not a minute.

### Refresh boundary
Use valid customer refresh attempts, not the number of signer-metadata fetches. Many workers may fetch metadata to serve one wave of refresh traffic. A valid refresh that misses its deadline is bad, while an invalid or expired credential denied as designed is not a signer outage. Keep key versions in diagnostics but never preserve the credential in the SLI ledger.

### Worked window
From 15 November through 12 December 2026 inclusive, token-service recorded 3,986,793 eligible operations and 1,043 bad ones over 28 completed UTC days. The unrounded allowance was 398.6793 events. Subtract the observed failures and report -644.32 remaining. The identity team owes a recovery review; negative balance pauses discretionary token-service changes.

### Decision evidence
Source: slo_measurements. Named query: `budget_remaining(service_id='token-service', start_day='2026-11-15', end_day='2026-12-12')`. Selected partition: token-service, 28 completed UTC days.

Track reader load as an explanation for correlated failures, not an extra source of customer events. Counting each metadata retry in the denominator would change the target simply by changing the client's retry policy.

## Exhibit release-token-service | CHG-8105: release 26.12.6 for token-service
### Release receipt
Change CHG-8105 allowed the team to shorten the signer metadata refresh interval. Deployment DEP-6105 landed in central at 2026-12-06T08:58:00Z. Release label: 26.12.6; service: token-service; accountable rotation: identity-primary.

### Signer reader load
A shorter refresh interval changes traffic at the metadata reader as well as cache freshness. The canary must include workers that start with an empty cache. Compare their observed signer version with a warm worker’s version. A successful signature from cached metadata is not evidence about the first read.

### What would stop expansion
Stage the new interval on one ring and examine the distribution of refresh times, not just its average. A cluster of misses in the same second can overwhelm a shared reader. Keep token bytes out of the acceptance evidence; key versions and reader timings answer the release question.

### Incident annotation
INC-4105; central; impact began 2026-12-06T09:15:00Z, 17 minutes after DEP-6105. Observation: A cache miss sent every worker to the same metadata reader.

An operator can compare rollout rings without copying credentials. Keep a version label, the cache age and the observed reader duration for each probe. A trace that contains an actual token is not an acceptable release attachment. Check whether the worker was cold when its sample began.

## Exhibit review-inc-4105 | INC-4105: blameless review of refresh latency
### Customer impact
Customers in central had trouble trying to refresh a session. Severity: Sev2. Impact began 2026-12-06T09:15:00Z and lasted 28 minutes. The service was token-service.

### What happened
CHG-8105 reached the central ring as DEP-6105, revision 26.12.6, at 2026-12-06T08:58:00Z. A cache miss sent every worker to the same metadata reader. The first failed customer check for token-service was at 09:15 UTC, not the moment of deployment.

### Action register
Action: jitter the metadata refresh schedule in the canary test. Accountable role: identity platform steward. Due: 2026-12-23. Evidence for closure: a test run on the affected ring with an independent check to compare the active key version on both rings.

### Timeline receipt
| Event | UTC | Evidence |
|---|---|---|
| Release reached central | 2026-12-06T08:58:00Z | DEP-6105 |
| Customer impact started | 2026-12-06T09:15:00Z | INC-4105 |
| Recovery observed | 2026-12-06T09:43:00Z | 28 minutes of impact |

### A false lead the review retained
A successful refresh using cached metadata first made the team suspect the caller. The second sample started a worker without a warm cache; its request reached the shared metadata reader alongside the other refreshes. The panel kept the early hypothesis and the later evidence as separate entries. Reviewers do not need token contents to compare key versions. The next canary test must exercise cold and warm cache paths without logging session material.

## Exhibit slo-report-worker | report-worker: good events and the rolling budget
### Objective
The report-worker objective is 99.5% good eligible events over a rolling 28-day window. For 100,000 eligible report-worker operations this permits 500 bad events. This charter measures the ability to download an order report; the budget unit is an operation, not a minute.

### Downloadable report
One accepted interactive report is an eligible operation. Queue acceptance is only the start: the requested report must become downloadable within the service deadline. Backfill jobs and probes belong in separate diagnostic series. When a retry resumes the same customer job, follow the original job identity through completion rather than counting a new success for each attempt.

### Worked window
From 15 November through 12 December 2026 inclusive, report-worker recorded 4,304,565 eligible operations and 17,321 bad ones over 28 completed UTC days. The unrounded allowance was 21,522.825 events. Subtract the observed failures and report 4,201.83 remaining. The report-worker balance is positive. There is no budget freeze from this window, but DATA-ONCALL still requires the normal change approval.

### Decision evidence
Source: slo_measurements. Named query: `budget_remaining(service_id='report-worker', start_day='2026-11-15', end_day='2026-12-12')`. Selected partition: report-worker, 28 completed UTC days.

Report oldest waiting age by customer in the operational dashboard. The budget denominator still counts completed eligible jobs under the charter, not the number of customers shown in that dashboard.

## Exhibit release-report-worker | CHG-8106: release 26.12.7 for report-worker
### Release receipt
Change CHG-8106 allowed the team to enable the fair-share scheduler. Deployment DEP-6106 landed in west at 2026-12-07T09:00:00Z. Release label: 26.12.7; service: report-worker; accountable rotation: data-primary.

### Interactive fairness
The release changed class selection rather than adding workers. Exercise the canary while a backfill is running, enqueue a short interactive report, and follow that report until it is downloadable. Total completed jobs may rise throughout this experiment even if no interactive customer gets a result.

### What would stop expansion
Check the class assigned at intake against the class served at dispatch. When those disagree, a free backfill slot may not help the oldest interactive job. The reviewer asked for age by customer because one noisy customer must not conceal starvation of a quieter one.

### Incident annotation
INC-4106; west; impact began 2026-12-07T09:18:00Z, 18 minutes after DEP-6106. Observation: Large backfills occupied the small interactive work slots.

The review packet needs a completed download from the short-job fixture while a larger backfill is still active. If the backfill finishes first, the experiment no longer tests contention between the two classes. Repeat the check under the intended load before expanding. Preserve the two job classes in the acceptance evidence; total throughput cannot distinguish them.

## Exhibit review-inc-4106 | INC-4106: blameless review of oldest queued job age
### Customer impact
Customers in west had trouble trying to download an order report. Severity: Sev2. Impact began 2026-12-07T09:18:00Z and lasted 30 minutes. The service was report-worker.

### What happened
CHG-8106 reached the west ring as DEP-6106, revision 26.12.7, at 2026-12-07T09:00:00Z. Large backfills occupied the small interactive work slots. The first failed customer check for report-worker was at 09:18 UTC, not the moment of deployment.

### Action register
Action: add an interactive fixture during a large backfill rehearsal. Accountable role: reporting duty steward. Due: 2026-12-24. Evidence for closure: a test run on the affected ring with an independent check to measure queue age by customer rather than depth.

### Timeline receipt
| Event | UTC | Evidence |
|---|---|---|
| Release reached west | 2026-12-07T09:00:00Z | DEP-6106 |
| Customer impact started | 2026-12-07T09:18:00Z | INC-4106 |
| Recovery observed | 2026-12-07T09:48:00Z | 30 minutes of impact |

### What recovery looked like to a small customer
The aggregate completed-jobs graph rose during the incident because large backfills were still running. That made adding more general workers an attractive but untested intervention. A tiny interactive fixture remained queued. The customer-impact check ended only after an interactive job became downloadable and the oldest interactive age fell. Future release evidence must identify the scheduler class and the age of the oldest waiting job; a total queue count is not enough.

## Exhibit slo-status-publisher | status-publisher: good events and the rolling budget
### Objective
The status-publisher objective is 99.9% good eligible events over a rolling 28-day window. For 100,000 eligible status-publisher operations this permits 100 bad events. This charter measures the ability to read an incident update; the budget unit is an operation, not a minute.

### Verified publication
Count an approved public notice revision when it becomes readable to a fresh public session. An unapproved editor draft is deliberately excluded. A saved draft or an internal queue receipt cannot be used as evidence that the approved notice reached its audience. Use the observed public revision and timestamp to distinguish delivery delay from a late editorial approval.

### Worked window
From 15 November through 12 December 2026 inclusive, status-publisher recorded 4,119,922 eligible operations and 3,819 bad ones over 28 completed UTC days. The unrounded allowance was 4,119.922 events. Subtract the observed failures and report 300.92 remaining. The status-publisher balance is positive. There is no budget freeze from this window, but SRE-TRIAGE still requires the normal change approval.

### Decision evidence
Source: slo_measurements. Named query: `budget_remaining(service_id='status-publisher', start_day='2026-11-15', end_day='2026-12-12')`. Selected partition: status-publisher, 28 completed UTC days.

The status team cannot earn good events by saving extra drafts. Check the approval revision before including a notice in either counter; otherwise editor training activity can hide real public delivery failures.

## Exhibit release-status-publisher | CHG-8107: release 26.12.8 for status-publisher
### Release receipt
Change CHG-8107 allowed the team to move draft rendering to a separate queue. Deployment DEP-6107 landed in east at 2026-12-08T09:02:00Z. Release label: 26.12.8; service: status-publisher; accountable rotation: platform-primary.

### Separate draft and publish queues
This rollout separates draft rendering from public delivery. Use two different revisions in the test. Save one without approval and confirm that it remains absent from the public page. Approve the other, then read the public revision from a clean session. A successful negative test is as important as the positive publication receipt.

### What would stop expansion
Retain the editor acknowledgement for troubleshooting, not for signing off delivery. A public read that still shows the previous revision is an unresolved publication delay. Do not enqueue a second notice until the release reviewer can distinguish a stalled worker from a stale public cache.

### Incident annotation
INC-4107; east; impact began 2026-12-08T09:21:00Z, 19 minutes after DEP-6107. Observation: A draft acknowledgement was counted as a public write.

A second successful draft save could leave the public page unchanged again. For release evidence, the useful observation is a new public session reading the approved revision after the worker ran. Keep the approval receipt available to distinguish a delivery delay from missing authorization.

## Exhibit review-inc-4107 | INC-4107: blameless review of publication delay
### Customer impact
Customers in east had trouble trying to read an incident update. Severity: Sev2. Impact began 2026-12-08T09:21:00Z and lasted 32 minutes. The service was status-publisher.

### What happened
CHG-8107 reached the east ring as DEP-6107, revision 26.12.8, at 2026-12-08T09:02:00Z. A draft acknowledgement was counted as a public write. The first failed customer check for status-publisher was at 09:21 UTC, not the moment of deployment.

### Action register
Action: require public revision read-back in the communications drill. Accountable role: communications duty steward. Due: 2026-12-25. Evidence for closure: a test run on the affected ring with an independent check to read the published revision from a clean session.

### Timeline receipt
| Event | UTC | Evidence |
|---|---|---|
| Release reached east | 2026-12-08T09:02:00Z | DEP-6107 |
| Customer impact started | 2026-12-08T09:21:00Z | INC-4107 |
| Recovery observed | 2026-12-08T09:53:00Z | 32 minutes of impact |

### Acknowledgement was not delivery
The editor displayed a saved revision, and the draft worker legitimately acknowledged it. The public page still served the previous revision. The communication lead did not ask the editor operator to resend blindly: duplicate public writes would confuse the next update sequence. They retained the approved revision number, observed public revision and read-back clock. The recovery check was a new public session, not a second preview from the same signed-in browser.
