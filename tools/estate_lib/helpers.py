"""Helpers for gen.py authors. Every function takes a random.Random first, so output depends only on the seed.

In gen.py:  h = ctx.helpers;  name = h.full_name(rng);  phone = h.phone(rng)

All personal data made here is obviously synthetic: phones are in the fictional 555-01xx range, e-mails use
example.com (or a *.example domain), SSN-like numbers start with 9, card numbers use the 4000 00xx test range.
"""
from __future__ import annotations

import datetime as dt
import random
import string

FIRST_NAMES = (
    "Aarav", "Abena", "Adaeze", "Aiko", "Alejandro", "Amara", "Anika", "Arjun", "Astrid", "Bao", "Beatriz", "Bilal",
    "Camila", "Chen", "Chiara", "Dalia", "Daniel", "Deepa", "Diego", "Eamon", "Elif", "Emeka", "Esther", "Farah",
    "Felix", "Fatima", "Gabriel", "Grace", "Hana", "Hamid", "Ines", "Ingrid", "Isaac", "Jae", "Jamal", "Jana",
    "Joao", "Julia", "Kai", "Kavya", "Kenji", "Kofi", "Lars", "Leila", "Lena", "Luca", "Lucia", "Mai", "Malik",
    "Maren", "Mateo", "Maya", "Mehmet", "Mei", "Mila", "Nadia", "Naveen", "Nia", "Nikhil", "Noor", "Olga",
    "Omar", "Oskar", "Pablo", "Paula", "Quinn", "Rafael", "Rania", "Ravi", "Rhea", "Rosa", "Rohan", "Sade",
    "Samir", "Sanjay", "Sara", "Sean", "Shreya", "Sofia", "Soren", "Tariq", "Tessa", "Theo", "Tomas", "Uma",
    "Valentina", "Vikram", "Wei", "Yara", "Yusuf", "Zainab", "Zoe", "Ahmed", "Bianca", "Carlos", "Dmitri",
    "Eva", "Hugo", "Ivy", "Kiran", "Lin", "Marta", "Nora", "Owen", "Petra", "Ren", "Selin", "Tobias", "Wen",
)
LAST_NAMES = (
    "Abara", "Adeyemi", "Alvarez", "Andersen", "Bakshi", "Banerjee", "Barros", "Becker", "Bianchi", "Brennan",
    "Castillo", "Chandra", "Choi", "Costa", "Dahl", "Das", "Delgado", "Dubois", "Eriksen", "Farouk", "Fischer",
    "Fonseca", "Garcia", "Ghosh", "Haddad", "Hartmann", "Hossain", "Ibarra", "Iyer", "Jansen", "Joshi", "Kamau",
    "Kapoor", "Kato", "Keller", "Khan", "Kowalski", "Kumar", "Larsen", "Lindqvist", "Lopes", "Mahmoud", "Mansour",
    "Mehta", "Mendes", "Moreau", "Mwangi", "Nakamura", "Nguyen", "Novak", "Nwosu", "Okafor", "Olsen", "Ortiz",
    "Osei", "Park", "Patel", "Pereira", "Petrov", "Quispe", "Rahman", "Rao", "Reyes", "Rossi", "Sahin", "Santos",
    "Schmidt", "Sato", "Sharma", "Silva", "Singh", "Sokolova", "Suzuki", "Tan", "Tanaka", "Torres", "Tran",
    "Varga", "Verma", "Vogel", "Wagner", "Walsh", "Wong", "Yamamoto", "Yilmaz", "Zhang", "Zielinski", "Mensah",
)
COMPANY_A = ("Blue", "North", "Silver", "Granite", "Harbor", "Cedar", "Summit", "Bright", "Iron", "Maple", "Copper",
             "Pioneer", "Lumen", "Vertex", "Orchard", "Beacon", "Atlas", "Keystone", "Meridian", "Riverbend")
COMPANY_B = ("Logistics", "Systems", "Supply", "Labs", "Analytics", "Health", "Partners", "Industries", "Networks",
             "Foods", "Freight", "Components", "Software", "Services", "Energy", "Packaging", "Medical", "Data")
COMPANY_C = ("Inc.", "LLC", "Ltd", "GmbH", "Pvt Ltd", "S.A.", "Corp.", "Co.", "")
STREETS = ("Oak", "Maple", "Cedar", "Pine", "Elm", "Lake", "Hill", "Park", "River", "Station", "Mill", "Church",
           "Harbor", "Market", "Bridge", "Spring", "Union", "Chestnut", "Willow", "Meadow")
STREET_TYPES = ("St", "Ave", "Rd", "Blvd", "Lane", "Way", "Drive", "Court")
CITIES = (("Springfield", "IL", "627"), ("Riverton", "WA", "983"), ("Fairview", "OR", "970"),
          ("Lakewood", "CO", "802"), ("Greenville", "NC", "278"), ("Franklin", "TN", "370"),
          ("Clinton", "MA", "015"), ("Madison", "WI", "537"), ("Georgetown", "TX", "786"),
          ("Salem", "NH", "030"), ("Ashland", "VA", "230"), ("Dover", "DE", "199"))
AREA_CODES = ("206", "312", "415", "512", "617", "646", "702", "720", "801", "919")
ABBREVIATIONS = {
    "please": "pls", "thanks": "thx", "with": "w/", "without": "w/o", "because": "bc", "regarding": "re",
    "information": "info", "approximately": "approx", "customer": "cust", "account": "acct", "number": "no.",
    "management": "mgmt", "department": "dept", "required": "req'd", "received": "rcvd", "as soon as possible": "ASAP",
    "for your information": "FYI", "end of day": "EOD", "by the way": "btw", "message": "msg", "minutes": "mins",
    "configuration": "config", "environment": "env", "production": "prod", "application": "app",
}
TZ_NAMES = ("PST", "EST", "CET", "IST", "UTC", "GMT", "BST", "local", "")


def first_name(rng: random.Random) -> str:
    return rng.choice(FIRST_NAMES)


def last_name(rng: random.Random) -> str:
    return rng.choice(LAST_NAMES)


def full_name(rng: random.Random) -> str:
    return "%s %s" % (first_name(rng), last_name(rng))


def slug(text: str, sep: str = ".") -> str:
    out = "".join(c.lower() if c.isalnum() else " " for c in text)
    return sep.join(out.split())


def email(name_or_rng, domain: str = "example.com", style: str = "first.last") -> str:
    """E-mail for a name on a reserved domain. style: first.last | flast | first_last | first."""
    if isinstance(name_or_rng, random.Random):
        name = full_name(name_or_rng)
    else:
        name = str(name_or_rng)
    parts = [p for p in slug(name, " ").split() if p]
    if not parts:
        parts = ["user"]
    first, last = parts[0], parts[-1]
    local = {"flast": first[0] + last, "first_last": first + "_" + last, "first": first}.get(style, first + "." + last)
    if not (domain.endswith(".example") or domain.split(".")[-2:] in (["example", "com"], ["example", "org"],
                                                                      ["example", "net"])):
        domain = domain.split(".")[0] + ".example"
    return "%s@%s" % (local, domain)


def phone(rng: random.Random, style: str | None = None) -> str:
    """US-format phone in the fictional 555-0100..0199 range, in a few real-world spellings."""
    area = rng.choice(AREA_CODES)
    line = "01%02d" % rng.randrange(100)
    style = style or rng.choice(("dash", "paren", "e164", "dots"))
    if style == "paren":
        return "(%s) 555-%s" % (area, line)
    if style == "e164":
        return "+1 %s-555-%s" % (area, line)
    if style == "dots":
        return "%s.555.%s" % (area, line)
    return "%s-555-%s" % (area, line)


def ssn_like(rng: random.Random) -> str:
    """SSN-shaped number that can never be real (area 900-999 is never issued)."""
    return "9%02d-%02d-%04d" % (rng.randrange(100), rng.randrange(1, 100), rng.randrange(1, 10000))


def _luhn_digit(digits: str) -> int:
    total = 0
    for i, ch in enumerate(reversed(digits)):
        d = int(ch)
        if i % 2 == 0:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return (10 - total % 10) % 10


def card_number(rng: random.Random, valid_luhn: bool = False, sep: str = " ") -> str:
    """16-digit card number in the 4000 00xx test range. By default the check digit is wrong (fails Luhn)."""
    body = "400000" + "".join(str(rng.randrange(10)) for _ in range(9))
    check = _luhn_digit(body)
    if not valid_luhn:
        check = (check + 1 + rng.randrange(8)) % 10
    num = body + str(check)
    return sep.join(num[i:i + 4] for i in range(0, 16, 4))


def account_number(rng: random.Random, prefix: str = "ACC", digits: int = 8) -> str:
    return "%s-%s" % (prefix, "".join(str(rng.randrange(10)) for _ in range(digits)))


def company_name(rng: random.Random, suffix: bool = True) -> str:
    name = "%s %s" % (rng.choice(COMPANY_A), rng.choice(COMPANY_B))
    if suffix:
        s = rng.choice(COMPANY_C)
        if s:
            name += " " + s
    return name


def address(rng: random.Random, one_line: bool = True):
    city, state, zip3 = rng.choice(CITIES)
    a = {
        "street": "%d %s %s" % (rng.randrange(10, 9900), rng.choice(STREETS), rng.choice(STREET_TYPES)),
        "unit": rng.choice(("", "", "", "Suite %d" % rng.randrange(100, 900), "Apt %d" % rng.randrange(1, 40))),
        "city": city, "state": state, "zip": "%s%02d" % (zip3, rng.randrange(100)),
    }
    if not one_line:
        return a
    street = a["street"] + (", " + a["unit"] if a["unit"] else "")
    return "%s, %s, %s %s" % (street, a["city"], a["state"], a["zip"])


def person(rng: random.Random, domain: str = "example.com") -> dict:
    name = full_name(rng)
    return {"name": name, "first": name.split()[0], "last": name.split()[-1], "email": email(name, domain),
            "phone": phone(rng)}


def date_between(rng: random.Random, start, end) -> dt.date:
    start, end = _d(start), _d(end)
    days = max(0, (end - start).days)
    return start + dt.timedelta(days=rng.randrange(days + 1))


def datetime_between(rng: random.Random, start, end, business_hours: bool = False,
                     tz: dt.tzinfo | None = dt.timezone.utc) -> dt.datetime:
    """Random moment in [start, end]. business_hours=True picks Mon-Fri 08:00-18:00 (mostly)."""
    d = date_between(rng, start, end)
    if business_hours:
        for _ in range(7):
            if d.weekday() < 5:
                break
            d = d - dt.timedelta(days=1)
        hour = min(17, max(8, int(rng.gauss(12.5, 2.6))))
    else:
        hour = rng.randrange(24)
    return dt.datetime(d.year, d.month, d.day, hour, rng.randrange(60), rng.randrange(60), tzinfo=tz)


def weighted(rng: random.Random, choices):
    """weighted(rng, {"low": 70, "high": 30}) or weighted(rng, [("low", 70), ("high", 30)])."""
    items = list(choices.items()) if isinstance(choices, dict) else list(choices)
    values = [v for v, _ in items]
    weights = [w for _, w in items]
    return rng.choices(values, weights=weights, k=1)[0]


def chance(rng: random.Random, p: float) -> bool:
    return rng.random() < p


_NEAR = {"a": "s", "s": "a", "e": "r", "r": "e", "i": "o", "o": "i", "n": "m", "m": "n", "t": "y", "y": "t",
         "l": "k", "k": "l", "d": "f", "f": "d", "u": "i", "c": "v", "h": "j", "g": "h"}


def typo(rng: random.Random, text: str, rate: float = 0.03) -> str:
    """Keyboard-style typos: swapped, doubled, dropped or neighbouring letters, at about `rate` per word."""
    words = text.split(" ")
    for i, w in enumerate(words):
        if len(w) < 4 or not w.isalpha() or rng.random() >= rate:
            continue
        j = rng.randrange(1, len(w) - 1)
        op = rng.randrange(4)
        if op == 0:
            w = w[:j] + w[j + 1] + w[j] + w[j + 2:]
        elif op == 1:
            w = w[:j] + w[j] + w[j:]
        elif op == 2:
            w = w[:j] + w[j + 1:]
        else:
            w = w[:j] + _NEAR.get(w[j], w[j]) + w[j + 1:]
        words[i] = w
    return " ".join(words)


def abbreviate(rng: random.Random, text: str, rate: float = 0.5) -> str:
    """Chat-style shortening: 'please' -> 'pls', 'configuration' -> 'config', at about `rate` per match."""
    out = text
    for long, short in ABBREVIATIONS.items():
        idx = out.lower().find(long)
        while idx >= 0:
            if rng.random() < rate:
                out = out[:idx] + short + out[idx + len(long):]
                idx = out.lower().find(long, idx + len(short))
            else:
                idx = out.lower().find(long, idx + len(long))
    return out


def noisy(rng: random.Random, text: str, level: float = 0.3) -> str:
    """Typos + abbreviations + casual casing, for chat and free-text fields. level 0..1."""
    t = abbreviate(rng, text, rate=level)
    t = typo(rng, t, rate=0.06 * level)
    if rng.random() < level * 0.5:
        t = t[0].lower() + t[1:] if t else t
    if rng.random() < level * 0.4:
        t = t.rstrip(".")
    return t


def ambiguous_timestamp(rng: random.Random, when: dt.datetime, style: str | None = None) -> str:
    """A timestamp a human wrote: no offset, a bare zone abbreviation, or day/month order you cannot tell."""
    style = style or rng.choice(("us", "eu", "abbr", "naive", "12h"))
    if style == "us":
        return when.strftime("%m/%d/%Y %H:%M")
    if style == "eu":
        return when.strftime("%d/%m/%Y %H:%M")
    if style == "abbr":
        return when.strftime("%Y-%m-%d %H:%M ") + rng.choice(TZ_NAMES[:-2])
    if style == "12h":
        return when.strftime("%b %d, %I:%M %p").replace(" 0", " ")
    return when.strftime("%Y-%m-%dT%H:%M:%S")


def date_text(rng: random.Random, d, style: str | None = None) -> str:
    """One date in one of the formats real spreadsheets mix: ISO, US, EU, '4-Mar-26', 'March 4, 2026'."""
    d = _d(d)
    style = style or rng.choice(("iso", "us", "eu", "dmy-short", "long"))
    return {"iso": d.isoformat(), "us": d.strftime("%m/%d/%Y"), "eu": d.strftime("%d.%m.%Y"),
            "dmy-short": "%d-%s" % (d.day, d.strftime("%b-%y")),
            "long": "%s %d, %d" % (d.strftime("%B"), d.day, d.year)}.get(style, d.isoformat())


def make_id(prefix: str, n: int, width: int = 5, sep: str = "-") -> str:
    return "%s%s%0*d" % (prefix, sep, width, n)


def id_variants(rng: random.Random, canonical: str) -> str:
    """The same id written the ways people actually write it: 'INC-2041' -> 'INC2041', 'inc-2041', 'INC 2041'..."""
    prefix = canonical.rstrip(string.digits).rstrip("-_ ")
    num = canonical[len(canonical.rstrip(string.digits)):]
    if not prefix or not num:
        return canonical
    return rng.choice((canonical, prefix + num, prefix.lower() + "-" + num, prefix + " " + num,
                       prefix + "-" + num.zfill(len(num) + 1), "#" + num))


def money(rng: random.Random, low: float, high: float, step: float = 0.01) -> float:
    steps = int(round((high - low) / step))
    return round(low + rng.randrange(steps + 1) * step, 2)


def pick_persona(rng: random.Random, ctx, group: str | None = None) -> dict:
    people = [p for p in ctx["estate"].get("personas", []) if not group or group in (p.get("groups") or [])]
    return rng.choice(people) if people else {"id": "user", "name": full_name(rng), "role": "", "groups": []}


def _d(v) -> dt.date:
    if isinstance(v, dt.datetime):
        return v.date()
    if isinstance(v, dt.date):
        return v
    return dt.date.fromisoformat(str(v)[:10])


__all__ = [
    "first_name", "last_name", "full_name", "slug", "email", "phone", "ssn_like", "card_number", "account_number",
    "company_name", "address", "person", "date_between", "datetime_between", "weighted", "chance", "typo",
    "abbreviate", "noisy", "ambiguous_timestamp", "date_text", "make_id", "id_variants", "money", "pick_persona",
]
