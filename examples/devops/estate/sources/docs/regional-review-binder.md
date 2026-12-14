---
id: regional-review-binder
title: 'Regional reliability review: engineering evidence book'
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
- D-023
---
## Exhibit architecture-checkout-api | checkout-api: request boundary and failure domains
### Contract
The service owner is the payments team. checkout-api is tier 1; its primary rotation is payments-primary. A green cart page is not a completed purchase. Follow a fresh synthetic basket from submit through the order receipt. The failed cohort returned a gateway timeout before the receipt became visible. Do not count page views or background price refreshes as checkout attempts.

### Current topology
The gateway timeout used to live inside the checkout process. A worker restart picked it up at boot. The client now gets the timeout profile from the release ring; restarting every worker does not change the selected profile.

### Evidence
Inspect completion rate on the canary and on the unchanged ring. A clean authorization probe rules out a processor outage, but says nothing about the time left to write the order.

### Incident intake
Route checkout-api intake to PAY-ONCALL. Ownership changes at the order boundary. When an authorization succeeds but the receipt is absent, give payments the same basket reference and the times of both observations. Do not send an entire payment payload. The team needs enough evidence to tell a slow write from an ambiguous authorization. A retry counter by itself cannot tell those outcomes apart.

### Change boundary
Reference rollout: DEP-6100, change CHG-8100, west ring, release 26.12.1.

The change affects the payment call as seen by checkout. Even if a processor is healthy, a canary can fail to leave time for receipt persistence. Put the client deadline beside the final receipt on the same trace before attributing the error.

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

## Exhibit architecture-search-gateway | search-gateway: request boundary and failure domains
### Contract
The service owner is the discovery team. search-gateway is tier 2; its primary rotation is discovery-primary. A query from a warm connection can succeed while the first query from a new customer never reaches the service. Start with a new TLS session. Collect chain length at the edge, not the expiration date shown in a browser with cached intermediates.

### Current topology
The discovery edge terminates TLS. The origin no longer owns the public handshake. A certificate renewed on the origin does not prove that the edge served the complete chain.

### Evidence
Compare the regional edge chain to the signed bundle. Count only handshakes from fresh connections; pooling can make the old dashboard look healthy until connections expire.

### Incident intake
Route search-gateway intake to DISCOVERY-ONCALL. Two certificates matter here: what the origin presents to its own client and what the public edge presents to a customer. Inventory belongs to discovery, but renewal success is not a handshake test. Compare an outside probe with a fresh connection, and save the chain length and edge identity together. An intermediate cached on the operator's laptop can hide a broken rollout.

### Change boundary
Reference rollout: DEP-6101, change CHG-8101, east ring, release 26.12.2.

Separate the edge presenting the certificate from the origin running the search query. The release reviewer needs a connection without local certificate caches. A screenshot from the origin does not describe the certificate a new customer saw.

### Imported sidebar
Space home / Search / Recently visited / People / Create / Starred / Request access / Back to space home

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

## Exhibit architecture-orders-db | orders-db: request boundary and failure domains
### Contract
The service owner is the data platform team. orders-db is tier 1; its primary rotation is data-primary. A report can be available and still be wrong. Compare the order watermark in a fresh report with the commit position on the primary. Separate a slow payment from a slow reader: the primary may already contain the new row.

### Current topology
There are two read replicas, not one. Report reads and search freshness share the read pool. The primary remains authoritative; a replica that is behind must not become the primary.

### Evidence
Read the replay positions twice before making a decision. A large but shrinking gap after a batch is different from a stalled reader. Capture the longest report transaction and its start time.

### Incident intake
Route orders-db intake to DATA-ONCALL. Lag belongs to a particular reader at a particular instant. Record the reader that actually served the stale report and the matching commit watermark. A chart averaged across both replicas throws away the distinction needed to drain one reader safely. Keep the primary available for the next order even when a reporting consumer cannot yet see the last one.

### Change boundary
Reference rollout: DEP-6102, change CHG-8102, central ring, release 26.12.3.

Separate the timestamp of a primary commit from the timestamp at which reports show it. Preserve both in the same timezone. A slow report reader can lag even while the primary keeps writing new orders normally.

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

## Exhibit architecture-payment-gateway | payment-gateway: request boundary and failure domains
### Contract
The service owner is the payments team. payment-gateway is tier 1; its primary rotation is payments-primary. A request can time out at our edge after the processor has accepted it. Separate rejected payments from unknown outcomes. For an unknown outcome, the reconciliation result matters more than a successful retry.

### Current topology
Payment traffic uses bounded active and standby connectors. They do not have independent settlement histories. The same logical payment must retain its reference when it crosses a connector boundary.

### Evidence
Ask support for the aggregate outcome bucket, not a customer's card details. Compare queued attempts with distinct payment references. High attempt volume is not proof of extra revenue or duplicate charges.

### Incident intake
Route payment-gateway intake to PAY-ONCALL. The gateway boundary includes a downstream processor acknowledgement, but the client deadline is ours. A late acknowledgement can settle an outcome the shopping session never saw. Keep the reference stable across a connector switch. If support asks whether money moved twice, check reconciliation by distinct reference; do not infer a duplicate charge from the number of HTTP attempts.

### Change boundary
Reference rollout: DEP-6103, change CHG-8103, west ring, release 26.12.4.

Keep the settlement reference separate from the network attempt. When a client times out, reconcile using the original reference before sending any instruction to retry. Connector failover alone does not establish that the processor rejected the attempt.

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

## Exhibit architecture-login-service | login-service: request boundary and failure domains
### Contract
The service owner is the identity team. login-service is tier 1; its primary rotation is identity-primary. A user with a live session bypasses the path used by a new sign-in. Test with an empty session and measure by region. A failure across one whole region is Sev 1 even when the global traffic graph is mostly green.

### Current topology
Session creation now depends on a regional cache; an existing session may be validated locally. A health check that reuses yesterday's session never exercises the cold path.

### Evidence
Use a fresh identity fixture in the affected region. Compare creation errors with session validation separately. Do not attach real session material to a timeline or an email.

### Incident intake
Route login-service intake to IDENTITY-ONCALL. The identity team owns the creation path even when a customer initially describes a checkout failure. Determine whether the customer can start a fresh session before assigning the basket flow to payments. Separate the region in which the user tried to sign in from the location of the support desk; only the former identifies the affected cache.

### Change boundary
Reference rollout: DEP-6104, change CHG-8104, east ring, release 26.12.5.

Cold-session probes belong in each region. Leave the warm-session graph visible beside them so a responder can explain why traffic that was already signed in still succeeded. Global aggregation is the wrong scope for deciding regional sign-in severity.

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

## Exhibit architecture-token-service | token-service: request boundary and failure domains
### Contract
The service owner is the identity team. token-service is tier 1; its primary rotation is identity-primary. An active session may survive more than one signer refresh. Sample token refresh separately from first login. Bucket by signer version rather than by user, and never copy the token bytes into a graph label.

### Current topology
Workers read signer metadata from regional caches. The metadata reader is shared across rings. A low average latency can hide a burst in which every worker misses at the same time.

### Evidence
Compare cache age, refresh rate and reader latency at the same boundary. A good signature from a warm cache is not evidence that a worker starting now can load current metadata.

### Incident intake
Route token-service intake to IDENTITY-ONCALL. Validation of a live session, issuance of a new session and refresh of an existing token are separate operations. Record the signer version and the ring, not the credential. A shared metadata reader sits outside either worker ring. A deployment to just one ring can change load on the shared reader and alter the comparison ring without changing its release.

### Change boundary
Reference rollout: DEP-6105, change CHG-8105, central ring, release 26.12.6.

Inspect refresh cadence at the shared metadata reader. Later worker-ring promotions can change the total request burst without changing the reader release. Document the version carried by the worker rather than assuming it from a deployment label.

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

## Exhibit architecture-report-worker | report-worker: request boundary and failure domains
### Contract
The service owner is the data platform team. report-worker is tier 2; its primary rotation is data-primary. A background export has a finish deadline, not a request latency. Report the age of the oldest interactive job alongside completed jobs. Queue depth alone hides starvation when a few large backfills fill every slot.

### Current topology
The fair-share scheduler separates backfills from interactive work by class. A free backfill slot cannot serve an interactive job when the class assignment is wrong.

### Evidence
Track a small report from enqueue to download. If the result has not appeared, record its class and age, not its contents. Compare the tail with the age of the oldest interactive request.

### Incident intake
Route report-worker intake to DATA-ONCALL. Inside the scheduler, job class controls which work may occupy a slot. At the customer boundary the only useful completion is a downloadable result for that request. Keep the enqueue time and the first readable result time for a small interactive fixture. A backend counter that combines interactive work with backfills is not the contract the customer experiences.

### Change boundary
Reference rollout: DEP-6106, change CHG-8106, west ring, release 26.12.7.

Keep the scheduler class in the incident record. A backfill can finish during an interactive outage; success in the wrong class will send the investigation back to capacity instead of the fairness rule that controls the waiting job.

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

## Exhibit architecture-status-publisher | status-publisher: request boundary and failure domains
### Contract
The service owner is the platform team. status-publisher is tier 2; its primary rotation is platform-primary. A submitted draft is not a delivered customer notice. Read the public revision from a clean session and compare its number with the approved revision. The editor preview and the public status page do not share an acknowledgement.

### Current topology
Drafts and published revisions use separate queues. There is a human approval boundary between them. The editor may display a new draft while the customer still sees the previous public notice.

### Evidence
Get the approval receipt and the read-back timestamp. Do not paste customer addresses or unapproved cause language into the public body. If the public revision is old, keep the incident open.

### Incident intake
Route status-publisher intake to SRE-TRIAGE. The public cache serves the last approved revision. The editor and the publishing worker each have their own acknowledgement. Neither acknowledgement alone establishes what an anonymous reader sees. The communications team needs an approval receipt and an independent read-back linked by revision; a time match between two unrelated messages is not a delivery guarantee.

### Change boundary
Reference rollout: DEP-6107, change CHG-8107, east ring, release 26.12.8.

A draft-worker success should never advance the observed public revision. Compare the approval receipt with the value a fresh session reads. If they differ, the investigation needs a publisher or cache trace, not another edit in the draft window.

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
