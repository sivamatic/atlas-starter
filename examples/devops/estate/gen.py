"""Quillstone's fictional operational exports. No live services or credentials."""

from datetime import datetime, timedelta, timezone
from random import Random


# service, owner, tier, rotation, queue, objective in parts per million,
# customer operation, signal, change, mitigation gate, diagnostic observation
LANES = (
    ("checkout-api", "payments team", 1, "payments-primary", "PAY-ONCALL", 999500,
     "submit an order", "checkout 5xx", "switch the gateway client timeout profile",
     "watch the 5xx rate for 10 minutes", "The canary used the short timeout even on the first attempt."),
    ("search-gateway", "discovery team", 2, "discovery-primary", "DISCOVERY-ONCALL", 999000,
     "search the catalogue", "TLS negotiation failures", "rotate the staged certificate chain",
     "verify both chain and expiry from outside the edge", "One edge served the leaf certificate without its intermediate."),
    ("orders-db", "data platform team", 1, "data-primary", "DATA-ONCALL", 999500,
     "read the latest order", "replica lag", "move report readers into the bounded pool",
     "compare replay position on both read replicas", "A report held its snapshot while new orders continued to commit."),
    ("payment-gateway", "payments team", 1, "payments-primary", "PAY-ONCALL", 999500,
     "authorize a payment", "authorization deadline misses", "reduce the standby connector concurrency cap",
     "reconcile unknown outcomes before retry", "The standby connector queued attempts behind a slow settlement batch."),
    ("login-service", "identity team", 1, "identity-primary", "IDENTITY-ONCALL", 999900,
     "sign in", "session creation errors", "roll out the regional session cache",
     "test a fresh sign-in in each region", "Returning sessions masked the failure in the regional cold path."),
    ("token-service", "identity team", 1, "identity-primary", "IDENTITY-ONCALL", 999900,
     "refresh a session", "refresh latency", "shorten the signer metadata refresh interval",
     "compare the active key version on both rings", "A cache miss sent every worker to the same metadata reader."),
    ("report-worker", "data platform team", 2, "data-primary", "DATA-ONCALL", 995000,
     "download an order report", "oldest queued job age", "enable the fair-share scheduler",
     "measure queue age by customer rather than depth", "Large backfills occupied the small interactive work slots."),
    ("status-publisher", "platform team", 2, "platform-primary", "SRE-TRIAGE", 999000,
     "read an incident update", "publication delay", "move draft rendering to a separate queue",
     "read the published revision from a clean session", "A draft acknowledgement was counted as a public write."),
)
REGIONS = ("west", "east", "central")
DIAGNOSTICS = ("client.deadline.first_attempt", "tls.chain.incomplete", "reader.watermark.stalled",
               "connector.queue.deadline", "session.cold.unavailable", "signer.metadata.stampede",
               "queue.interactive.starved", "publisher.revision.behind")
EVIDENCE = (
    ("A receipt arrived after the browser timed out.", "The gateway authorized once; two client attempts shared a basket.", "The canary ring lost its retry allowance."),
    ("A new connection failed while a pooled one worked.", "The edge returned fewer certificates than the staged bundle.", "A regional handshake probe reached the wrong edge ring."),
    ("The commit was visible on primary but not in reports.", "Reader two stopped advancing while reader one caught up.", "A long report held the replay watermark."),
    ("The connector accepted the request after the client deadline.", "Distinct authorization references stayed flat during the retry spike.", "The standby queue drained when the settlement batch ended."),
    ("A fresh browser session hit the cold path.", "Warm sessions still validated during the cache error burst.", "The local session probe reused an existing session."),
    ("One signer ring served an older metadata version.", "Refresh workers retried on the same second boundary.", "A new worker read stale metadata while warm workers answered."),
    ("The oldest interactive job aged even as queue depth fell.", "One backfill occupied all small execution slots.", "Completed report count rose but the small-report fixture waited."),
    ("The editor acknowledgement preceded the public revision.", "The status cache served the previously approved body.", "The draft queue advanced before the publication worker caught up."),
)
UTC = timezone.utc
BASE = datetime(2026, 6, 1, tzinfo=UTC)
ANCHOR = datetime(2026, 12, 1, 9, 0, tzinfo=UTC)


def stamp(dt):
    return dt.isoformat(timespec="seconds").replace("+00:00", "Z")


def episode(i):
    """The eight signed review packets have independent evidence in three exports."""
    lane = LANES[i]
    dt = ANCHOR + timedelta(days=i, minutes=i * 3)
    return dict(service=lane[0], incident=f"INC-{4100+i}", change=f"CHG-{8100+i}",
                deploy=f"DEP-{6100+i}", region=REGIONS[i % 3], start=dt,
                impact=18+i*2, version=f"26.12.{i+1}", severity="Sev1" if i == 4 else "Sev2")


def deploy_time(i):
    return episode(i)["start"]-timedelta(minutes=12+i) if i<8 else BASE+timedelta(hours=(i-8)*6)


def incidents(rng, count=1250, customer_count=48):
    for i in range(count):
        x = i % len(LANES)
        name, _, _, _, _, _, operation, signal, _, _, detail = LANES[x]
        region = REGIONS[i % 3]
        if i < 8:
            ep = episode(i)
            at, sev, duration = ep["start"], ep["severity"], ep["impact"]
            summary = f"{signal.capitalize()} in {region}. {detail} Impact lasted {duration} minutes."
        else:
            at = BASE + timedelta(minutes=(i-8)*205)
            duration = rng.choice([8, 14, 23, 38, 51])
            sev = rng.choices(["Sev2", "Sev3", "Sev4"], weights=[2, 6, 3])[0]
            if i == 8:
                name, region = "search-gateway", "west"
                at, sev, duration = datetime(2026,9,9,13,4,tzinfo=UTC), "Sev2", 47
                summary = "Search was down for 47 minutes. The TLS certificate expired after the renewal job had silently failed for three weeks."
            elif i == 1249:
                # The last intake falls after the closed history window.
                name, region, at, sev = "checkout-api", "global", datetime(2026,12,13,16,42,tzinfo=UTC), "Sev1"
                summary = "Checkout fails for every active customer; confirmed by all three regional probes."
            elif sev == "Sev4":
                summary = rng.choice([
                    f"Support desk: the {region} tenant can {operation}. The customer wants the timestamp displayed in UTC, not local time.",
                    f"Intake asks whether the {signal} label includes synthetic probes; no failed customer operation during the {rng.randrange(4,21)}-minute sample.",
                    f"Display issue only. The help text for '{operation}' wraps at a narrow width, but the operation completes.",
                    f"Question from shift {at:%H:%M}: why is the {signal} chart in {region} blank outside business hours? Customer confirmed the operation works."])
            else:
                observer = rng.choice(["Support reproduced", "The regional probe recorded", "The service desk confirmed"])
                note = rng.choice(["Request counts are from completed attempts.", "Sample excludes the overnight replay.", "Escalation owner has a trace exemplar."])
                extent = "widespread failures" if sev == "Sev2" else "intermittent failure with a manual workaround"
                sample = rng.randrange(41,321)
                failed = rng.randint(sample//3,sample-1) if sev=="Sev2" else rng.randint(1,5)
                evidence = rng.choice(EVIDENCE[x])
                summary = rng.choice([
                    f"{observer} {extent} for users trying to {operation} in {region}. {evidence} {failed} of {sample} checked operations failed. {note}",
                    f"{at:%H:%M} UTC, {region}: {failed}/{sample} unsuccessful attempts to {operation}. {evidence} Desk assessment: {extent}. {note}",
                    f"Caller saw {extent}. We checked {sample} regional attempts against the {signal} panel; {failed} failed. {evidence} {note}"])
        yield dict(id=f"INC-{4100+i}", service_id=name, customer_id=f"Q-{(i%customer_count)+1:03}",
                   opened_at=stamp(at), resolved_at=None if i == 1249 else stamp(at+timedelta(minutes=duration)),
                   severity=sev, region=region, summary=summary)


def tables(rng, ctx):
    small = bool(ctx.get("small"))
    customer_count = 8 if small else 48
    services = [dict(zip(("id","owner","tier","rotation","queue","target_ppm"), lane[:6])) for lane in LANES]
    customers = [dict(id=f"Q-{i+1:03}", alias=f"{('Alder','Flint','Moss','Cedar','Elm','Reed')[i%6]} {('Works','Studios','Press','Transit','Foundry','Labs','Market','Supply')[i//6]}",
                      region=REGIONS[i%3]) for i in range(customer_count)]
    changes, deployments = [], []
    for i in range(8 if small else 648):
        lane = LANES[i%8]
        at = deploy_time(i)
        cid = f"CHG-{8100+i}"
        changes.append(dict(id=cid, service_id=lane[0], approved_at=stamp(at-timedelta(hours=4)), reviewer=lane[3]+"-review",
                            summary=lane[8] if i < 8 else f"{rng.choice(['Canary','Expand','Verify','Rehearse'])} {lane[7]} guard in ring {i%4}."))
        deployments.append(dict(id=f"DEP-{6100+i}", change_id=cid, service_id=lane[0], deployed_at=stamp(at),
                                region=REGIONS[i%3], release=episode(i)["version"] if i<8 else f"26.{at.month}.{i}"))
    # Keep two exports of the same ledger consistent even if the engine gives
    # tables() and records() separate random streams.
    intake_rng = Random(f"{ctx.get('estate', {}).get('seed', 22119)}|intake")
    cases = list(incidents(intake_rng, 8 if small else 1250, customer_count))
    alerts = [dict(id=f"ALT-{31000+i}", incident_id=case["id"], service_id=case["service_id"],
                   fired_at=case["opened_at"], fingerprint=f'{case["service_id"]}:{case["region"]}:{case["id"]}',
                   detail=f'{intake_rng.choice(["Edge probe","Desk intake","Regional monitor"])} / {case["summary"]}')
              for i, case in enumerate(cases+cases[:350])]
    shifts, measures = [], []
    meter_rng = Random(f"{ctx.get('estate', {}).get('seed', 22119)}|daily-meter")
    for d in range(1 if small else 196):
        at = BASE+timedelta(days=d)
        for j, lane in enumerate(LANES):
            shifts.append(dict(id=f"S-{d:03}-{j}", service_id=lane[0], primary_alias=lane[3]+f"-{1+(d//7)%4}",
                               starts_at=stamp(at), ends_at=stamp(at+timedelta(days=1))))
            count = meter_rng.randint(82000, 221000)
            bad = meter_rng.randint(0,max(1,count*(1000000-lane[5])//600000))
            e = episode(j)
            if at.date() == e["start"].date():
                # The review sampled one region, not all service traffic.
                bad += count*e["impact"]//(1440*3)
            if j == 1 and at.date().isoformat()=="2026-09-09":
                bad += count*47//1440
            measures.append(dict(id=f"M-{d:03}-{j}", service_id=lane[0], day=at.date().isoformat(),
                                 eligible=count, bad=bad, complete=int(d < 195)))
    return dict(services=services, customers=customers, changes=changes, deployments=deployments,
                incidents=cases, alerts=alerts, oncall_shifts=shifts, slo_measurements=measures)


def records(rng, ctx):
    # Export the exact operational records, not a second random reconstruction.
    data = tables(rng, ctx)
    return {"incident-intake": data["incidents"], "pager-events": data["alerts"]}


def logs(rng, ctx):
    out = []
    for i, lane in enumerate(LANES):
        e = episode(i)
        for minute, emitter, message in [(-12-i,"deploy","canary published"),(0,"gateway",lane[10]),
                                         (e["impact"],"app","affected operation recovered")]:
            out.append(dict(at=stamp(e["start"]+timedelta(minutes=minute)), emitter=emitter, service=lane[0],
                            region=e["region"], incident=e["incident"], deployment=e["deploy"],
                            change=e["change"], release=e["version"], message=message,
                            diagnostic=DIAGNOSTICS[i] if minute==0 else None))
    small = bool(ctx.get("small"))
    if not small:
        for i in range(8,648):
            dt=deploy_time(i)
            out.append(dict(at=stamp(dt),emitter="deploy",level="info",service=LANES[i%8][0],region=REGIONS[i%3],
                            deployment=f"DEP-{6100+i}",change=f"CHG-{8100+i}",release=f"26.{dt.month}.{i}",
                            message="release controller observed desired revision on the target ring; approval recorded in change ledger"))
        lane_by_service={l[0]:l for l in LANES}
        intake_rng=Random(f"{ctx.get('estate', {}).get('seed', 22119)}|intake")
        for i,case in enumerate(incidents(intake_rng)):
            if i<8:
                continue
            lane=lane_by_service[case["service_id"]]
            out.append(dict(at=case["opened_at"],emitter="gateway",region=case["region"],service=lane[0],
                            level="info" if case["severity"]=="Sev4" else "warn",incident=case["id"],
                            measurement=lane[7],trace=f"edge-intake-{4100+i}",message=case["summary"]))
    remaining = (60 if small else 34524)-len(out)
    for i in range(remaining):
        j = rng.randrange(8)
        lane = LANES[j]
        dt = BASE + timedelta(seconds=i*420)
        ambiguous = i%109 == 18
        kind = rng.choices(["app","gateway","deploy"], weights=[6,4,1])[0]
        duration = rng.randrange(9,390)
        region = rng.choice(REGIONS)
        event = rng.choice({"app":(f"{lane[6]} completed; worker released the connection to its regional pool",
                                    "background reconciler advanced the completed-operation watermark","sampled operation closed without retry"),
                            "gateway":("upstream response accounted against the regional request counter",
                                       "client disconnected before eligibility boundary; excluded from SLI","upstream acknowledged after one bounded retry"),
                            "deploy":("controller compared desired and observed releases; no rollout in progress",
                                      "controller heartbeat: no change approval awaiting this ring","last successful release remains healthy on the control sample")}[kind])
        out.append(dict(at=dt.replace(tzinfo=None).isoformat() if ambiguous else stamp(dt),
                        emitter=kind, service=lane[0], region=region, collector="legacy-forwarder" if ambiguous else "regional-otel",
                        trace=f"sample-{i:06}-{rng.getrandbits(30):08x}", route=lane[6], measurement=lane[7],
                        duration_ms=duration, pool=f"{region}-ring-{i%4}", message=event))
    return out


def threads(rng, ctx):
    threads_out = []
    for i in range(3 if ctx.get("small") else 160):
        lane = LANES[i%8]
        at = BASE+timedelta(days=i, minutes=i%47)
        recipient = "support@example.com"
        case = f"VND-{9200+i}"
        subject, body = rng.choice([
            ("Counter reconciliation", f"Can you confirm which attempts your {lane[7]} series counts? The client records completion, not request start."),
            ("Regional evidence", f"Our replay in {REGIONS[i%3]} had {i%12+1} delayed requests. Please return the sample interval and local offset."),
            ("Maintenance receipt", f"We received a notice for {lane[0]}. Does the window include established connections, or only new sessions?"),
            ("Close-out request", f"We can {lane[6]} again. Please keep the trace bundle under this case rather than emailing the raw payload.")])
        observations = rng.choice(EVIDENCE[i%8])
        messages = [{"from":"desk@example.com","to":[recipient],"cc":[],"at":stamp(at),
                     "body":body+f"\nDesk observation: {observations}\nReference: {case}. Reply with aggregate observations only.", "attachments":[]}]
        if i%4==0:
            messages.append({"from":recipient,"to":["desk@example.com"],"cc":[],"at":stamp(at+timedelta(minutes=12+i%51)),
                             "body":rng.choice([f"We attached no tenant payloads. The observation window was {i%15+3} minutes, UTC. We cannot confirm a provider fault from that sample.",
                                                f"Please reconcile {case} against the service-side receipt. A successful provider probe does not cover the full customer operation."]),
                             "attachments":[]})
        threads_out.append(dict(id=f"vendor-{i+1:03}", kind="email", subject=f"{case} | {subject} | {lane[0]}", acl=["engineering"],
                                messages=messages, defects=[]))
    for i in range(1 if ctx.get("small") else 8):
        e, lane = episode(i), LANES[i]
        msgs = []
        for j in range(12 if ctx.get("small") else 84):
            at = e["start"]+timedelta(seconds=j*20)
            text = {0:f"{e['incident']} opened. {lane[7]} in {e['region']}.",
                    9:f"I see {e['deploy']} on the marker: {lane[10]}",
                    21:f"Correlated with {e['change']}; do not treat correlation alone as proof.",
                    82:f"Close the bridge after the independent impact check. Correct gate: {lane[9]}."}.get(j)
            if not text:
                text = rng.choice(["Audio check; I can hear the bridge now.","Same graph as the last link?","Following; no new sample yet.",
                                   "I'm taking notes in the timeline, not here.","Which dashboard tab was that?","The time picker was still on the previous hour.",
                                   "Thanks, that matches my view.","Support is here. Waiting for the next checkpoint."])
            msgs.append({"from":rng.choice(["ana","ben","lee"]),"to":[],"cc":[],"at":stamp(at),"body":text,"attachments":[]})
        threads_out.append(dict(id=f"war-{4100+i}",kind="chat",channel=f"inc-{4100+i}",threaded=True,acl=["engineering"],messages=msgs,defects=["D-053"]))
    return threads_out
