"""Volume generators for the sample estate.

Each function is a pure function of (rng, ctx). The engine passes a seeded random.Random, so the same estate
always builds the same bytes. ctx.n(full, small) picks a size for a full or a --small build. ctx.helpers has
the shared fake-data helpers (names, phones in the 555-01xx range, ids, dates, typos).
"""

CITIES = ["Lisboa", "Zürich", "Ashburn", "Bengaluru"]
CATEGORIES = ["vpn", "wifi", "email", "laptop", "mfa", "access"]
STATUSES = ["open", "in_progress", "waiting_user", "resolved", "closed"]


def tables(rng, ctx):
    """DB rows. Keys are table names in db/schema.sql; values are lists of row dicts."""
    h = ctx.helpers
    people = [p for p in ctx.personas if p.get("groups")]
    tickets = []
    for i in range(ctx.n(100, 30)):
        opened = h.datetime_between(rng, "2026-02-01", ctx.as_of, business_hours=True)
        status = h.weighted(rng, {"open": 3, "in_progress": 2, "waiting_user": 1, "resolved": 4, "closed": 4})
        tickets.append({
            "ticket_id": h.make_id("TCK", 4100 + i, width=5),
            "opened_at": opened.isoformat(),
            "requester": rng.choice(people)["id"],
            "category": rng.choice(CATEGORIES),
            "priority": h.weighted(rng, {"P1": 1, "P2": 3, "P3": 8}),
            "status": status,
            "incident_id": "INC-2041" if rng.random() < 0.2 else None,
        })
    gateways = [
        {"gateway": "vpn-euw-01", "region": "EU-West", "firmware": "9.1.4", "max_sessions": 1200},
        {"gateway": "vpn-euw-02", "region": "EU-West", "firmware": "9.1.3", "max_sessions": 1200},
        {"gateway": "vpn-use-01", "region": "US-East", "firmware": "9.1.3", "max_sessions": 2500},
    ]
    return {"tickets": tickets, "gateways": gateways}


def threads(rng, ctx):
    """Extra generated e-mail threads (same shape as sources/threads/*.yaml)."""
    h = ctx.helpers
    out = []
    for i in range(ctx.n(6, 3)):
        who = h.pick_persona(rng, ctx, "all-staff")
        cat = rng.choice(CATEGORIES)
        at = h.datetime_between(rng, "2026-02-15", ctx.as_of, business_hours=True)
        out.append({
            "id": "GEN-TH-%03d" % (i + 1),
            "kind": "email",
            "subject": "%s problem - %s" % (cat.upper(), who["name"].split()[0]),
            "messages": [
                {"from": who["id"], "to": ["helpdesk@tailwind.example"], "at": at.isoformat(),
                 "body": h.noisy(rng, "Hi, my %s is not working since this morning. Can you help?" % cat)},
                {"from": "jo", "to": [who["id"]], "at": (at.replace(hour=min(at.hour + 1, 18))).isoformat(),
                 "body": "Thanks, I logged it as %s. Please try the steps in KB-101 first." % h.make_id("TCK", 4300 + i, width=5)},
            ],
        })
    return out


def logs(rng, ctx):
    """JSON-lines events. 'service' decides the output file (raw/logs/<service>.jsonl)."""
    h = ctx.helpers
    out = []
    for _ in range(ctx.n(300, 80)):
        t = h.datetime_between(rng, "2026-03-01", "2026-03-03")
        gw = rng.choice(["vpn-euw-01", "vpn-euw-02", "vpn-use-01"])
        bad = gw == "vpn-euw-01" and t.isoformat() >= "2026-03-02T01:10"
        out.append({
            "ts": t.isoformat().replace("+00:00", "Z"),
            "service": "vpn-gateway",
            "host": gw,
            "level": "WARN" if bad and rng.random() < 0.6 else "INFO",
            "event": "session_drop" if bad and rng.random() < 0.6 else "session_ok",
            "user": h.slug(h.full_name(rng)),
            "loss_pct": round(rng.uniform(4, 7), 1) if bad else round(rng.uniform(0, 0.3), 1),
        })
    out.sort(key=lambda e: e["ts"])
    return out


def records(rng, ctx):
    """Cases with free text. Keys become raw/records/<key>.jsonl."""
    h = ctx.helpers
    rows = []
    for i in range(ctx.n(60, 20)):
        name = h.full_name(rng)
        text = "VPN drops every few minutes in the %s office." % rng.choice(CITIES)
        if h.chance(rng, 0.25):
            text += " Call me back on %s." % h.phone(rng)
        if h.chance(rng, 0.1):
            text += " I work from home at %s." % h.address(rng)
        ref = rng.choice(["INC-2041", "INC2041", "inc-2041", "INC 2041"])
        rows.append({
            "case_id": h.make_id("CASE", 900 + i, width=4),
            "opened": h.date_text(rng, h.date_between(rng, "2026-03-02", ctx.as_of)),
            "reporter": name,
            "email": h.email(name, domain="tailwind.example"),
            "related": ref,
            "description": text,
        })
    return {"vpn_cases": rows}


def laptop_rows(rng, ctx):
    """Rows for the 'Laptops' sheet in SH-601 (lists in column order)."""
    h = ctx.helpers
    rows = []
    for i in range(ctx.n(40, 12)):
        d = h.date_between(rng, "2021-01-01", "2025-12-31")
        rows.append([
            "LT-%05d" % (10200 + i),
            rng.choice(["Latitude 7440", "ThinkPad T14", "MacBook Air 13", "EliteBook 840"]),
            h.full_name(rng),
            rng.choice(["4410", "5120", "6030"]),
            d,
            round(rng.uniform(1100, 1900), 2),
        ])
    return rows
