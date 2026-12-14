"""Volume generators for the mini estate (a pure function of the seeded rng and ctx; see ESTATE.md)."""

CATEGORIES = ["vpn", "wifi", "laptop", "mfa", "access"]


def tables(rng, ctx):
    h = ctx.helpers
    people = [p for p in ctx.personas if p.get("groups")]
    staff = [{"person_id": p["id"], "name": p["name"], "email": h.email(p["name"], "meridian.example"),
              "site": rng.choice(["London", "Lisbon", "Austin"])} for p in people]
    tickets = []
    for i in range(30):
        opened = h.datetime_between(rng, "2026-10-01", ctx.as_of, business_hours=True)
        tickets.append({
            "ticket_id": h.make_id("TCK", 7100 + i, width=5),
            "opened_at": opened.isoformat(),
            "requester": rng.choice(people)["id"],
            "category": rng.choice(CATEGORIES),
            "status": h.weighted(rng, {"open": 3, "in_progress": 2, "resolved": 4}),
            "incident_id": "INC-2041" if i % 4 == 0 else None,
        })
    return {"staff": staff, "tickets": tickets}


def records(rng, ctx):
    """VPN case notes from the old case tool: free text, mixed id spellings, phone numbers typed by users."""
    h = ctx.helpers
    spellings = ["INC-2041", "INC2041", "INC 2041"]
    cases = []
    for i in range(8):
        note = "VPN drops on EU-West, linked to %s." % spellings[i % 3]
        if i % 3 == 1:
            note += " User asked for a call back on %s." % h.phone(rng)
        cases.append({"case_id": "CASE-%03d" % (i + 1), "opened": "2026-10-27", "note": note})
    return {"vpn_cases": cases}
