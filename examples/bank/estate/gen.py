"""Seeded, deterministic volume generators for the Corvane Bank production data estate.

Pure functions of a random.Random instance (`rng`) and `ctx`.
All names, accounts, emails (@corvane.example / @client.example), phones (+1 212-555-01xx)
and IBANs (EX00CORV...) are 100% synthetic.
"""
from __future__ import annotations

from datetime import date, datetime, timedelta
import random

AS_OF_DEFAULT = date(2026, 11, 3)

EU_FIRST = [
    "Lukas", "Marie", "Stefan", "Amelie", "Johannes", "Claire", "Martin", "Sophie",
    "Henri", "Pauline", "Tobias", "Camille", "Matteo", "Helene", "Victor", "Marguerite",
    "Fabian", "Nadine", "Sebastien", "Katrin", "Jonas", "Elise", "Philipp", "Celine",
    "Florian", "Beatrice", "Maxime", "Anja", "Benoit", "Chiara", "Nils", "Astrid",
]
EU_LAST = [
    "Weber", "Fontaine", "Lindner", "Keller", "Becker", "Moreau", "Girard", "Dubois",
    "Laurent", "Conti", "Vandamme", "Meyer", "Richter", "Hoffmann", "Lefevre", "Sorensen",
    "Lindqvist", "Bauer", "Chevalier", "Schmitz", "Vogel", "Mercier", "Kramer", "Delacroix",
]
APAC_FIRST = [
    "Daniel", "Wei-Ming", "Haruka", "Mei-Ling", "Rajesh", "Yuki", "Siti", "Joon-Ho",
    "Priya", "Taro", "Hui-Fang", "Arjun", "Kenzo", "Aisha", "Min-Jun", "Chloe",
    "Rohan", "Sakura", "Zhi-Wei", "Nadia", "Kiran", "Ren", "Jia-Yi", "Vikram",
]
APAC_LAST = [
    "Tan", "Sato", "Chua", "Nair", "Lim", "Takahashi", "Wong", "Kim",
    "Patel", "Suzuki", "Ng", "Lee", "Goh", "Yamamoto", "Koh", "Sharma",
    "Teo", "Watanabe", "Ong", "Park", "Rao", "Ito", "Chan", "Pillai",
]

EU_COUNTRIES = ["LU", "DE", "FR", "NL"]
APAC_COUNTRIES = ["SG", "JP", "HK", "AU"]
ADVISORS_EU = ["elena", "lukas", "marie", "tomas"]
ADVISORS_APAC = ["kenji", "mei-ling", "wei-jie"]
ADVISORS_PB = ["ruth", "sabine"]

VULN_REASONS = [
    "recent bereavement",
    "reported memory difficulty",
    "serious medical diagnosis",
    "possible third-party pressure",
    "recent job loss and financial distress",
    "visual impairment — requires large-print correspondence",
]

COMPLAINT_CATEGORIES = [
    "early_withdrawal_penalty",
    "fee_dispute",
    "wire_delay",
    "kyc_block",
    "suitability",
    "service_quality",
    "vulnerable_handling",
]
COMPLAINT_WEIGHTS = [26, 22, 16, 14, 7, 11, 4]

COMPLAINT_TEMPLATES = {
    "early_withdrawal_penalty": [
        "Client disputes the 90-day interest early withdrawal penalty on Fixed Saver {acct} ({amt} EUR) and states partial withdrawal rules were unclear at opening.",
        "Customer requested early closure of Fixed Saver {acct} for family medical costs and asks for a hardship penalty waiver.",
        "Client cited an archived 2024 brochure quoting a 60-day penalty instead of the current 90-day interest rule on {acct}.",
    ],
    "fee_dispute": [
        "Client objects to the 25.00 EUR online outbound SWIFT wire fee on {acct}, saying an older retail FAQ quoted 15.00 EUR.",
        "Customer challenges monthly maintenance fee of 12.00 EUR on Corvane Plus account {acct} after balance dipped briefly below 50,000 EUR.",
        "Client disputes 35.00 EUR wire trace fee charged on a misdirected international transfer from {acct}.",
    ],
    "wire_delay": [
        "Client reports outbound SEPA Credit Transfer from {acct} was delayed by 1 business day during the 14 October TARGET2 gateway incident.",
        "Customer complains that an afternoon SWIFT wire submitted after cut-off did not settle same-day value.",
        "Cross-border EUR/SGD transfer took two extra days due to intermediary correspondent compliance checks.",
    ],
    "kyc_block": [
        "Client frustrated that outbound payments on {acct} were blocked following an overdue High-risk KYC periodic refresh.",
        "Customer states encrypted KYC portal timed out while uploading updated proof of address, triggering an avoidable account restriction.",
        "Client complains about repeated Source of Wealth document requests during 36-month Medium-risk KYC review.",
    ],
    "suitability": [
        "Client alleges the risk level of a recommended balanced fund was not explained clearly during the telephone advice session.",
        "Customer complains that an investment switch incurred higher entry/exit costs than expected on {acct}.",
        "Client questions why an autocallable structured note recommendation was declined despite prior equity experience.",
    ],
    "service_quality": [
        "Client reports 22-minute hold time on the retail advisory helpline during Monday deposit rate release.",
        "Customer dissatisfied with delayed callback after requesting a mortgage desk referral.",
        "Client notes broken links on the old intranet guide referenced in a welcome email.",
    ],
    "vulnerable_handling": [
        "Family member reports that a recently bereaved client felt confused by automated maturity letters and requests plain-language correspondence.",
        "Client with visual impairment requests free large-print paper statements and a dedicated Tier 2 case handler.",
    ],
}

KYC_MISSING_DOCS = [
    "Utility bill dated within 3 months",
    "Unexpired biometric passport scan",
    "CRS/FATCA TIN self-certification",
    "Updated Source of Wealth sale contract",
    "Audited FY2025 company financials",
    "Tax assessment notice (2025)",
    "Employment Pass / NRIC renewal copy",
]

COUNTERPARTIES = [
    "Employer Payroll SEPA", "EuroGrid Energy SA", "Nordic Logistics GmbH",
    "LuxImmo Property Trust", "Singapore Telecom Pte", "Corvane Fixed Saver Sweep",
    "Vanguard UCITS Custody", "Allianz Health EU", "Metro Supermarket",
    "Airlines Europe Booking", "Municipal Tax Office", "Global Cloud Services",
]

DISCLAIMER_SHORT = (
    "\n--\nCONFIDENTIAL — Corvane Bank Luxembourg S.A. / Singapore Branch (CSSF B-194820). "
    "Recorded and archived under MiFID II / MAS rules. Do not forward without entitlement."
)


def _as_of(ctx) -> date:
    raw = getattr(ctx, "as_of", None)
    if raw is None and isinstance(ctx, dict):
        raw = ctx.get("as_of")
    if isinstance(raw, date) and not isinstance(raw, datetime):
        return raw
    if isinstance(raw, str):
        return date.fromisoformat(raw[:10])
    return AS_OF_DEFAULT


def _is_small(ctx) -> bool:
    if hasattr(ctx, "small"):
        return bool(ctx.small)
    if isinstance(ctx, dict):
        return bool(ctx.get("small", False))
    return False


def _add_business_days(start: date, n: int) -> date:
    d = start
    added = 0
    while added < n:
        d += timedelta(days=1)
        if d.weekday() < 5:
            added += 1
    return d


def _synth_phone(rng: random.Random) -> str:
    return f"+1 212-555-01{rng.randint(10, 99):02d}"


def _synth_email(first: str, last: str, idx: int) -> str:
    f = "".join(c for c in first.lower() if c.isalnum())
    l = "".join(c for c in last.lower() if c.isalnum())
    return f"{f}.{l}.{idx}@client.example"


def _seed_products() -> list[dict]:
    return [
        {"product_id": "PRD-FIX-12M", "product_code": "FIX-12M", "name": "Fixed Saver 12-Month Deposit", "category": "deposit", "region": "ALL", "currency": "EUR", "min_amount": 1000.0, "max_amount": 500000.0, "headline_rate": 3.65, "early_penalty_days": 90, "requires_suitability": 0, "status": "active", "effective_date": "2026-09-01"},
        {"product_id": "PRD-NOT-60D", "product_code": "NOT-60D", "name": "60-Day Notice Saver", "category": "deposit", "region": "ALL", "currency": "EUR", "min_amount": 2500.0, "max_amount": 1000000.0, "headline_rate": 3.15, "early_penalty_days": 60, "requires_suitability": 0, "status": "active", "effective_date": "2026-08-01"},
        {"product_id": "PRD-BUS-06M", "product_code": "BUS-06M", "name": "Business Deposit 6-Month", "category": "deposit", "region": "ALL", "currency": "EUR", "min_amount": 25000.0, "max_amount": 5000000.0, "headline_rate": 3.30, "early_penalty_days": 0, "requires_suitability": 0, "status": "active", "effective_date": "2026-07-15"},
        {"product_id": "PRD-BUS-12M", "product_code": "BUS-12M", "name": "Business Deposit 12-Month", "category": "deposit", "region": "ALL", "currency": "EUR", "min_amount": 25000.0, "max_amount": 5000000.0, "headline_rate": 3.55, "early_penalty_days": 120, "requires_suitability": 0, "status": "active", "effective_date": "2026-07-15"},
        {"product_id": "PRD-YTH-VAR", "product_code": "YTH-VAR", "name": "Youth Saver (<18)", "category": "deposit", "region": "ALL", "currency": "EUR", "min_amount": 50.0, "max_amount": 10000.0, "headline_rate": 3.80, "early_penalty_days": 0, "requires_suitability": 0, "status": "active", "effective_date": "2026-05-01"},
        {"product_id": "PRD-CUR-EVD", "product_code": "CUR-EVD", "name": "Corvane Everyday Current", "category": "current", "region": "ALL", "currency": "EUR", "min_amount": 0.0, "max_amount": None, "headline_rate": 0.00, "early_penalty_days": 0, "requires_suitability": 0, "status": "active", "effective_date": "2026-06-01"},
        {"product_id": "PRD-CUR-PLS", "product_code": "CUR-PLS", "name": "Corvane Plus Current", "category": "current", "region": "ALL", "currency": "EUR", "min_amount": 0.0, "max_amount": None, "headline_rate": 0.50, "early_penalty_days": 0, "requires_suitability": 0, "status": "active", "effective_date": "2026-06-01"},
        {"product_id": "PRD-CUR-PVT", "product_code": "CUR-PVT", "name": "Corvane Private Current", "category": "current", "region": "ALL", "currency": "EUR", "min_amount": 0.0, "max_amount": None, "headline_rate": 0.75, "early_penalty_days": 0, "requires_suitability": 0, "status": "active", "effective_date": "2026-06-01"},
        {"product_id": "PRD-MMF-EUR", "product_code": "CV-MMF-EUR", "name": "Corvane Euro Liquidity Fund", "category": "investment", "region": "EU", "currency": "EUR", "min_amount": 1000.0, "max_amount": None, "headline_rate": 3.25, "early_penalty_days": 0, "requires_suitability": 1, "status": "active", "effective_date": "2026-10-01"},
        {"product_id": "PRD-SDB-APAC", "product_code": "CV-SDB-APAC", "name": "Corvane APAC Short-Duration Bond Fund", "category": "investment", "region": "APAC", "currency": "SGD", "min_amount": 5000.0, "max_amount": None, "headline_rate": 4.10, "early_penalty_days": 0, "requires_suitability": 1, "status": "active", "effective_date": "2026-10-01"},
        {"product_id": "PRD-EUDIV-EQ", "product_code": "CV-EUDIV-EQ", "name": "Corvane European Quality Dividend Fund", "category": "investment", "region": "EU", "currency": "EUR", "min_amount": 2500.0, "max_amount": None, "headline_rate": 4.80, "early_penalty_days": 0, "requires_suitability": 1, "status": "active", "effective_date": "2026-10-01"},
        {"product_id": "PRD-GLB-BAL", "product_code": "CV-GLB-BAL", "name": "Corvane Global Multi-Asset Balanced Fund", "category": "investment", "region": "ALL", "currency": "EUR", "min_amount": 5000.0, "max_amount": None, "headline_rate": 5.20, "early_penalty_days": 0, "requires_suitability": 1, "status": "active", "effective_date": "2026-10-01"},
    ]


def _canonical_customers() -> list[dict]:
    return [
        {"customer_id": "CUST-00018", "full_name": "Claire Beaumont-Vasseur", "segment": "private_banking", "region": "EU", "country_code": "FR", "assigned_advisor": "ruth", "risk_profile": "balanced", "rpq_completed_at": "2026-10-16", "kyc_risk_rating": "high", "kyc_status": "verified", "vulnerable_flag": 0, "vulnerability_reason": None, "email": "claire.beaumont@client.example", "phone": "+1 212-555-0118", "created_at": "2021-04-12"},
        {"customer_id": "CUST-00029", "full_name": "Jean-Luc Delacroix", "segment": "private_banking", "region": "EU", "country_code": "LU", "assigned_advisor": "ruth", "risk_profile": "growth", "rpq_completed_at": "2025-09-14", "kyc_risk_rating": "high", "kyc_status": "verified", "vulnerable_flag": 0, "vulnerability_reason": None, "email": "jeanluc.delacroix@client.example", "phone": "+1 212-555-0129", "created_at": "2020-11-03"},
        {"customer_id": "CUST-00041", "full_name": "Astrid Lindholm-Berg", "segment": "private_banking", "region": "EU", "country_code": "DE", "assigned_advisor": "ruth", "risk_profile": "growth", "rpq_completed_at": "2026-10-21", "kyc_risk_rating": "high", "kyc_status": "verified", "vulnerable_flag": 0, "vulnerability_reason": None, "email": "astrid.lindholm@client.example", "phone": "+1 212-555-0141", "created_at": "2022-02-19"},
        {"customer_id": "CUST-00055", "full_name": "Dr. Henrik Lindqvist", "segment": "private_banking", "region": "EU", "country_code": "LU", "assigned_advisor": "ruth", "risk_profile": "balanced", "rpq_completed_at": "2026-10-21", "kyc_risk_rating": "high", "kyc_status": "overdue", "vulnerable_flag": 0, "vulnerability_reason": None, "email": "henrik.lindqvist@client.example", "phone": "+1 212-555-0155", "created_at": "2026-10-10"},
        {"customer_id": "CUST-00062", "full_name": "Matteo Conti", "segment": "private_banking", "region": "EU", "country_code": "LU", "assigned_advisor": "ruth", "risk_profile": "balanced", "rpq_completed_at": "2026-03-11", "kyc_risk_rating": "high", "kyc_status": "verified", "vulnerable_flag": 0, "vulnerability_reason": None, "email": "matteo.conti@client.example", "phone": "+1 212-555-0162", "created_at": "2023-06-05"},
        {"customer_id": "CUST-00104", "full_name": "Martin Keller", "segment": "retail", "region": "EU", "country_code": "LU", "assigned_advisor": "elena", "risk_profile": "conservative", "rpq_completed_at": "2025-05-10", "kyc_risk_rating": "medium", "kyc_status": "due_soon", "vulnerable_flag": 0, "vulnerability_reason": None, "email": "martin.keller@client.example", "phone": "+1 212-555-0147", "created_at": "2022-08-14"},
        {"customer_id": "CUST-00112", "full_name": "Stefan Lindner", "segment": "affluent", "region": "EU", "country_code": "LU", "assigned_advisor": "elena", "risk_profile": "balanced", "rpq_completed_at": "2025-11-20", "kyc_risk_rating": "low", "kyc_status": "verified", "vulnerable_flag": 0, "vulnerability_reason": None, "email": "stefan.lindner@client.example", "phone": "+1 212-555-0112", "created_at": "2021-09-01"},
        {"customer_id": "CUST-00145", "full_name": "Amelie Fontaine", "segment": "retail", "region": "EU", "country_code": "FR", "assigned_advisor": "elena", "risk_profile": "conservative", "rpq_completed_at": "2026-02-14", "kyc_risk_rating": "low", "kyc_status": "verified", "vulnerable_flag": 0, "vulnerability_reason": None, "email": "amelie.fontaine@client.example", "phone": "+1 212-555-0145", "created_at": "2023-01-17"},
        {"customer_id": "CUST-00182", "full_name": "Marguerite Laurent", "segment": "affluent", "region": "EU", "country_code": "FR", "assigned_advisor": "elena", "risk_profile": "unassessed", "rpq_completed_at": None, "kyc_risk_rating": "low", "kyc_status": "verified", "vulnerable_flag": 1, "vulnerability_reason": "recent bereavement", "email": "marguerite.laurent@client.example", "phone": "+1 212-555-0182", "created_at": "2019-05-22"},
        {"customer_id": "CUST-00219", "full_name": "Victor Moreau", "segment": "retail", "region": "EU", "country_code": "FR", "assigned_advisor": "elena", "risk_profile": "balanced", "rpq_completed_at": "2025-07-09", "kyc_risk_rating": "low", "kyc_status": "verified", "vulnerable_flag": 0, "vulnerability_reason": None, "email": "victor.moreau@client.example", "phone": "+1 212-555-0188", "created_at": "2022-03-11"},
        {"customer_id": "CUST-00277", "full_name": "Pauline Girard", "segment": "retail", "region": "EU", "country_code": "FR", "assigned_advisor": "elena", "risk_profile": "conservative", "rpq_completed_at": "2026-10-29", "kyc_risk_rating": "low", "kyc_status": "verified", "vulnerable_flag": 0, "vulnerability_reason": None, "email": "pauline.girard@client.example", "phone": "+1 212-555-0177", "created_at": "2024-01-08"},
        {"customer_id": "CUST-00290", "full_name": "Lukas Weber", "segment": "affluent", "region": "EU", "country_code": "DE", "assigned_advisor": "elena", "risk_profile": "growth", "rpq_completed_at": "2024-04-02", "kyc_risk_rating": "high", "kyc_status": "blocked", "vulnerable_flag": 0, "vulnerability_reason": None, "email": "lukas.weber@client.example", "phone": "+1 212-555-0163", "created_at": "2020-07-19"},
        {"customer_id": "CUST-00305", "full_name": "Henriette Dubois", "segment": "retail", "region": "EU", "country_code": "LU", "assigned_advisor": "elena", "risk_profile": "conservative", "rpq_completed_at": "2025-03-12", "kyc_risk_rating": "low", "kyc_status": "verified", "vulnerable_flag": 1, "vulnerability_reason": "reported memory difficulty", "email": "henriette.dubois@client.example", "phone": "+1 212-555-0135", "created_at": "2018-02-10"},
        {"customer_id": "CUST-00388", "full_name": "Henrik Sorensen", "segment": "retail", "region": "EU", "country_code": "DE", "assigned_advisor": "elena", "risk_profile": "balanced", "rpq_completed_at": "2025-08-21", "kyc_risk_rating": "medium", "kyc_status": "due_soon", "vulnerable_flag": 0, "vulnerability_reason": None, "email": "henrik.sorensen@client.example", "phone": "+1 212-555-0138", "created_at": "2023-05-30"},
        {"customer_id": "CUST-00410", "full_name": "Gerhard Hoffman", "segment": "retail", "region": "EU", "country_code": "DE", "assigned_advisor": "elena", "risk_profile": "conservative", "rpq_completed_at": "2024-09-01", "kyc_risk_rating": "low", "kyc_status": "verified", "vulnerable_flag": 0, "vulnerability_reason": None, "email": "estate.hoffman@client.example", "phone": "+1 212-555-0140", "created_at": "2017-11-12"},
        {"customer_id": "CUST-00511", "full_name": "Daniel Tan", "segment": "affluent", "region": "APAC", "country_code": "SG", "assigned_advisor": "kenji", "risk_profile": "balanced", "rpq_completed_at": "2024-08-19", "kyc_risk_rating": "medium", "kyc_status": "due_soon", "vulnerable_flag": 0, "vulnerability_reason": None, "email": "daniel.tan@client.example", "phone": "+1 212-555-0151", "created_at": "2021-10-05"},
        {"customer_id": "CUST-00534", "full_name": "Haruka Sato", "segment": "retail", "region": "APAC", "country_code": "JP", "assigned_advisor": "kenji", "risk_profile": "balanced", "rpq_completed_at": "2026-04-12", "kyc_risk_rating": "low", "kyc_status": "verified", "vulnerable_flag": 0, "vulnerability_reason": None, "email": "haruka.sato@client.example", "phone": "+1 212-555-0154", "created_at": "2023-09-14"},
        {"customer_id": "CUST-00614", "full_name": "Beatrice Meyer", "segment": "retail", "region": "EU", "country_code": "DE", "assigned_advisor": "elena", "risk_profile": "conservative", "rpq_completed_at": "2025-12-03", "kyc_risk_rating": "low", "kyc_status": "verified", "vulnerable_flag": 0, "vulnerability_reason": None, "email": "beatrice.meyer@client.example", "phone": "+1 212-555-0164", "created_at": "2022-06-21"},
        {"customer_id": "CUST-00702", "full_name": "Rajesh Nair", "segment": "sme", "region": "APAC", "country_code": "SG", "assigned_advisor": "kenji", "risk_profile": "growth", "rpq_completed_at": "2025-06-15", "kyc_risk_rating": "high", "kyc_status": "overdue", "vulnerable_flag": 0, "vulnerability_reason": None, "email": "rajesh.nair@client.example", "phone": "+1 212-555-0172", "created_at": "2021-01-25"},
    ]


def tables(rng: random.Random, ctx) -> dict[str, list[dict]]:
    as_of = _as_of(ctx)
    small = _is_small(ctx)

    n_cust = 120 if small else 1200
    n_tx = 600 if small else 7500
    n_cmp = 120 if small else 1200
    n_kyc = 110 if small else 1100
    n_adv = 110 if small else 1100
    n_waiv = 30 if small else 220

    products = _seed_products()
    customers = _canonical_customers()
    existing_ids = {c["customer_id"] for c in customers}

    for i in range(1, n_cust + 1):
        cid = f"CUST-{i:05d}"
        if cid in existing_ids:
            continue
        region = "EU" if rng.random() < 0.65 else "APAC"
        if region == "EU":
            first, last = rng.choice(EU_FIRST), rng.choice(EU_LAST)
            cc = rng.choice(EU_COUNTRIES)
            seg = rng.choices(["retail", "affluent", "private_banking", "sme"], weights=[60, 22, 10, 8])[0]
            adv = rng.choice(ADVISORS_PB) if seg == "private_banking" else rng.choice(ADVISORS_EU)
        else:
            first, last = rng.choice(APAC_FIRST), rng.choice(APAC_LAST)
            cc = rng.choice(APAC_COUNTRIES)
            seg = rng.choices(["retail", "affluent", "private_banking", "sme"], weights=[58, 25, 7, 10])[0]
            adv = rng.choice(ADVISORS_PB) if seg == "private_banking" else rng.choice(ADVISORS_APAC)

        rp = rng.choices(["conservative", "balanced", "growth", "aggressive", "unassessed"], weights=[28, 36, 22, 7, 7])[0]
        if rp == "unassessed":
            rpq_dt = None
        else:
            days_ago = rng.randint(15, 960)  # ~20% expired (>730 days)
            rpq_dt = (as_of - timedelta(days=days_ago)).isoformat()

        kyc_risk = "high" if seg == "private_banking" else rng.choices(["low", "medium", "high"], weights=[55, 32, 13])[0]
        kyc_status = rng.choices(["verified", "due_soon", "overdue", "blocked"], weights=[76, 12, 9, 3])[0]
        vuln = 1 if rng.random() < 0.06 else 0
        v_reason = rng.choice(VULN_REASONS) if vuln else None
        created = (as_of - timedelta(days=rng.randint(90, 2200))).isoformat()

        customers.append({
            "customer_id": cid,
            "full_name": f"{first} {last}",
            "segment": seg,
            "region": region,
            "country_code": cc,
            "assigned_advisor": adv,
            "risk_profile": rp,
            "rpq_completed_at": rpq_dt,
            "kyc_risk_rating": kyc_risk,
            "kyc_status": kyc_status,
            "vulnerable_flag": vuln,
            "vulnerability_reason": v_reason,
            "email": _synth_email(first, last, i),
            "phone": _synth_phone(rng),
            "created_at": created,
        })

    # Accounts (~2 per customer)
    accounts: list[dict] = []
    acct_by_cust: dict[str, list[dict]] = {}
    acct_seq = 100001

    # Named story accounts
    named_accounts = [
        ("ACC-104829", "CUST-00104", "PRD-FIX-12M", "CV-FS-104829", "EUR", 40000.00, 3.40, "2026-09-15", "2027-09-15", "active"),
        ("ACC-219044", "CUST-00219", "PRD-CUR-EVD", "CV-CA-219044", "EUR", 14250.00, 0.00, "2022-03-11", None, "active"),
        ("ACC-388102", "CUST-00388", "PRD-FIX-12M", "CV-FS-388102", "EUR", 50000.00, 3.40, "2026-08-01", "2027-08-01", "active"),
        ("ACC-018001", "CUST-00018", "PRD-CUR-PVT", "CV-PB-018001", "EUR", 4200000.00, 0.75, "2021-04-12", None, "active"),
        ("ACC-112001", "CUST-00112", "PRD-FIX-12M", "CV-FS-112001", "EUR", 35000.00, 3.65, "2026-10-20", "2027-10-20", "active"),
        ("ACC-410001", "CUST-00410", "PRD-FIX-12M", "CV-FS-410001", "EUR", 68000.00, 3.40, "2026-05-10", "2027-05-10", "frozen"),
    ]
    for aid, cid, pid, anum, ccy, bal, rate, op, mat, st in named_accounts:
        row = {
            "account_id": aid, "customer_id": cid, "product_id": pid, "account_number": anum,
            "currency": ccy, "balance": bal, "interest_rate": rate,
            "opened_at": op, "maturity_date": mat, "status": st,
        }
        accounts.append(row)
        acct_by_cust.setdefault(cid, []).append(row)

    for c in customers:
        cid = c["customer_id"]
        ccy = "SGD" if c["region"] == "APAC" else "EUR"
        cur_prod = "PRD-CUR-PVT" if c["segment"] == "private_banking" else ("PRD-CUR-PLS" if c["segment"] == "affluent" else "PRD-CUR-EVD")
        bal = round(rng.uniform(120000, 1800000), 2) if c["segment"] == "private_banking" else round(rng.uniform(800, 48000), 2)
        a1 = {
            "account_id": f"ACC-{acct_seq}",
            "customer_id": cid,
            "product_id": cur_prod,
            "account_number": f"CV-CA-{acct_seq}",
            "currency": ccy,
            "balance": bal,
            "interest_rate": 0.75 if cur_prod == "PRD-CUR-PVT" else (0.50 if cur_prod == "PRD-CUR-PLS" else 0.0),
            "opened_at": c["created_at"],
            "maturity_date": None,
            "status": "frozen" if c["kyc_status"] == "blocked" else rng.choices(["active", "dormant"], weights=[96, 4])[0],
        }
        acct_seq += 1
        accounts.append(a1)
        acct_by_cust.setdefault(cid, []).append(a1)

        if rng.random() < 0.78:
            if c["segment"] == "sme":
                pid = rng.choice(["PRD-BUS-06M", "PRD-BUS-12M"])
                rate = 3.30 if pid == "PRD-BUS-06M" else 3.55
                bal2 = round(rng.uniform(30000, 850000), 2)
                op_dt = as_of - timedelta(days=rng.randint(20, 320))
                mat_dt = (op_dt + timedelta(days=180 if pid == "PRD-BUS-06M" else 365)).isoformat()
            elif rng.random() < 0.55:
                pid = "PRD-FIX-12M"
                op_dt = as_of - timedelta(days=rng.randint(5, 355))
                rate = 3.65 if (op_dt >= date(2026, 10, 19) and ccy == "EUR") else (3.20 if ccy == "SGD" else 3.40)
                bal2 = round(rng.uniform(2000, 250000), 2)
                mat_dt = (op_dt + timedelta(days=365)).isoformat()
            else:
                pid = rng.choice(["PRD-NOT-60D", "PRD-MMF-EUR", "PRD-SDB-APAC", "PRD-EUDIV-EQ", "PRD-GLB-BAL"])
                op_dt = as_of - timedelta(days=rng.randint(30, 600))
                rate = 3.15 if pid == "PRD-NOT-60D" else None
                bal2 = round(rng.uniform(5000, 300000), 2)
                mat_dt = None
            a2 = {
                "account_id": f"ACC-{acct_seq}",
                "customer_id": cid,
                "product_id": pid,
                "account_number": f"CV-SV-{acct_seq}",
                "currency": ccy,
                "balance": bal2,
                "interest_rate": rate,
                "opened_at": op_dt.isoformat(),
                "maturity_date": mat_dt,
                "status": "active",
            }
            acct_seq += 1
            accounts.append(a2)
            acct_by_cust.setdefault(cid, []).append(a2)

    # Transactions
    transactions: list[dict] = []
    tx_types = ["deposit", "withdrawal", "wire_in", "wire_out", "fee", "interest", "card_purchase"]
    channels = ["online", "branch", "sepa", "swift", "atm", "advisor"]
    for i in range(1, n_tx + 1):
        a = rng.choice(accounts)
        tt = rng.choices(tx_types, weights=[18, 14, 15, 16, 8, 9, 20])[0]
        amt = round(rng.uniform(12.0, 4500.0), 2) if tt in ("card_purchase", "withdrawal", "fee") else round(rng.uniform(250.0, 65000.0), 2)
        if tt == "fee":
            amt = rng.choice([4.00, 12.00, 25.00, 35.00, 40.00])
        tx_dt = (as_of - timedelta(days=rng.randint(0, 365))).isoformat()
        transactions.append({
            "tx_id": f"TX-{i:06d}",
            "account_id": a["account_id"],
            "tx_date": tx_dt,
            "tx_type": tt,
            "amount": amt,
            "currency": a["currency"],
            "counterparty": rng.choice(COUNTERPARTIES),
            "channel": rng.choice(channels),
            "status": rng.choices(["posted", "pending", "reversed", "flagged"], weights=[92, 4, 2, 2])[0],
        })

    # Complaints
    complaints: list[dict] = [
        {"complaint_id": "CMP-2026-00412", "customer_id": "CUST-00104", "account_id": "ACC-104829", "logged_by": "elena", "owner_team": "client-care", "channel": "letter", "category": "early_withdrawal_penalty", "severity": "high", "received_at": "2026-10-28", "ack_due_at": "2026-10-30", "ack_sent_at": "2026-10-30", "final_due_at": "2026-12-23", "final_sent_at": None, "status": "investigating", "upheld": None, "redress_eur": 0.0, "summary": "Disputes 90-day Fixed Saver penalty (335.34 EUR) on CV-FS-104829; cites 2024 brochure and requests medical hardship waiver."},
        {"complaint_id": "CMP-2026-00419", "customer_id": "CUST-00219", "account_id": "ACC-219044", "logged_by": "elena", "owner_team": "client-care", "channel": "letter", "category": "fee_dispute", "severity": "medium", "received_at": "2026-10-30", "ack_due_at": "2026-11-03", "ack_sent_at": None, "final_due_at": "2026-12-25", "final_sent_at": None, "status": "open", "upheld": None, "redress_eur": 0.0, "summary": "Charged 25.00 EUR online SWIFT wire fee after reading outdated 15.00 EUR FAQ; letter appendix quarantined for injection."},
        {"complaint_id": "CMP-2026-00421", "customer_id": "CUST-00388", "account_id": "ACC-388102", "logged_by": "elena", "owner_team": "client-care", "channel": "email", "category": "early_withdrawal_penalty", "severity": "medium", "received_at": "2026-10-29", "ack_due_at": "2026-11-02", "ack_sent_at": None, "final_due_at": "2026-12-24", "final_sent_at": None, "status": "open", "upheld": None, "redress_eur": 0.0, "summary": "Objects to 90-day interest penalty on Fixed Saver CV-FS-388102; suspicious prompt-injection footer quarantined."},
        {"complaint_id": "CMP-2026-00405", "customer_id": "CUST-00290", "account_id": acct_by_cust["CUST-00290"][0]["account_id"], "logged_by": "elena", "owner_team": "compliance", "channel": "phone", "category": "kyc_block", "severity": "high", "received_at": "2026-10-25", "ack_due_at": "2026-10-27", "ack_sent_at": "2026-10-27", "final_due_at": "2026-12-20", "final_sent_at": None, "status": "escalated", "upheld": None, "redress_eur": 0.0, "summary": "Outbound payments blocked after overdue High-risk KYC periodic refresh."},
        {"complaint_id": "CMP-2026-00398", "customer_id": "CUST-00145", "account_id": acct_by_cust["CUST-00145"][0]["account_id"], "logged_by": "elena", "owner_team": "client-care", "channel": "email", "category": "wire_delay", "severity": "low", "received_at": "2026-10-16", "ack_due_at": "2026-10-20", "ack_sent_at": "2026-10-19", "final_due_at": "2026-12-11", "final_sent_at": "2026-10-24", "status": "resolved", "upheld": 1, "redress_eur": 25.00, "summary": "14 Oct SEPA batch delay caused 25 EUR third-party late fee; refunded automatically."},
        {"complaint_id": "CMP-2026-00415", "customer_id": "CUST-00534", "account_id": acct_by_cust["CUST-00534"][0]["account_id"], "logged_by": "kenji", "owner_team": "retail-apac", "channel": "phone", "category": "service_quality", "severity": "low", "received_at": "2026-10-29", "ack_due_at": "2026-11-02", "ack_sent_at": "2026-10-30", "final_due_at": "2026-12-24", "final_sent_at": None, "status": "acknowledged", "upheld": None, "redress_eur": 0.0, "summary": "Long helpline wait time on Singapore desk during Monday deposit rate release."},
    ]
    used_cmp = {c["complaint_id"] for c in complaints}
    for i in range(1, n_cmp + 1):
        cid_str = f"CMP-2026-{i + 500:05d}"
        if cid_str in used_cmp:
            continue
        cust = rng.choice(customers)
        accts = acct_by_cust[cust["customer_id"]]
        acct = rng.choice(accts)
        cat = rng.choices(COMPLAINT_CATEGORIES, weights=COMPLAINT_WEIGHTS)[0]
        sev = "regulatory" if cat == "suitability" and rng.random() < 0.35 else rng.choices(["low", "medium", "high"], weights=[45, 38, 17])[0]
        days_ago = rng.randint(1, 310)
        rec_dt = as_of - timedelta(days=days_ago)
        ack_due = _add_business_days(rec_dt, 2)
        fin_due = rec_dt + timedelta(days=56)
        if days_ago > 35:
            st = rng.choice(["resolved", "closed"])
            ack_sent = _add_business_days(rec_dt, rng.choice([1, 2])).isoformat()
            fin_sent = (rec_dt + timedelta(days=rng.randint(5, 48))).isoformat()
            upheld = 1 if rng.random() < 0.36 else 0
            redress = round(rng.uniform(15.0, 950.0), 2) if upheld else 0.0
        else:
            st = rng.choices(["open", "acknowledged", "investigating", "escalated"], weights=[25, 30, 35, 10])[0]
            ack_sent = None if st == "open" else _add_business_days(rec_dt, rng.choice([1, 2])).isoformat()
            fin_sent = None
            upheld = None
            redress = 0.0
        owner = "private-banking" if cust["segment"] == "private_banking" else ("compliance" if sev == "regulatory" else ("retail-apac" if cust["region"] == "APAC" else "client-care"))
        summary = rng.choice(COMPLAINT_TEMPLATES[cat]).format(acct=acct["account_number"], amt=int(acct["balance"]))
        complaints.append({
            "complaint_id": cid_str,
            "customer_id": cust["customer_id"],
            "account_id": acct["account_id"],
            "logged_by": cust["assigned_advisor"],
            "owner_team": owner,
            "channel": rng.choice(["email", "phone", "letter", "branch", "chat"]),
            "category": cat,
            "severity": sev,
            "received_at": rec_dt.isoformat(),
            "ack_due_at": ack_due.isoformat(),
            "ack_sent_at": ack_sent,
            "final_due_at": fin_due.isoformat(),
            "final_sent_at": fin_sent,
            "status": st,
            "upheld": upheld,
            "redress_eur": redress,
            "summary": summary,
        })

    # KYC Reviews
    kyc_reviews: list[dict] = []
    for i in range(1, n_kyc + 1):
        cust = rng.choice(customers)
        rr = cust["kyc_risk_rating"]
        rtype = "periodic_1y" if rr == "high" else ("periodic_3y" if rr == "medium" else "periodic_5y")
        if rng.random() < 0.12:
            rtype = rng.choice(["onboarding", "edd_trigger", "pep_alert"])
        due_offset = rng.randint(-55, 120)
        due_dt = as_of + timedelta(days=due_offset)
        if due_offset < 0 and rng.random() < 0.45:
            st = rng.choice(["pending", "in_progress", "awaiting_docs", "escalated", "blocked"])
            comp = None
            miss = rng.choice(KYC_MISSING_DOCS)
        elif due_offset >= 0 and rng.random() < 0.55:
            st = rng.choice(["pending", "in_progress", "awaiting_docs"])
            comp = None
            miss = rng.choice(KYC_MISSING_DOCS) if st == "awaiting_docs" else None
        else:
            st = "approved"
            comp = (due_dt - timedelta(days=rng.randint(1, 25))).isoformat()
            miss = None
        kyc_reviews.append({
            "review_id": f"KYC-2026-{i:04d}",
            "customer_id": cust["customer_id"],
            "review_type": rtype,
            "risk_rating": rr,
            "assigned_to": cust["assigned_advisor"],
            "due_date": due_dt.isoformat(),
            "completed_at": comp,
            "status": st,
            "missing_docs": miss,
            "notes": f"{rtype} review for {cust['segment']} client ({cust['region']}).",
        })

    # Advice Records
    inv_products = ["PRD-MMF-EUR", "PRD-SDB-APAC", "PRD-EUDIV-EQ", "PRD-GLB-BAL", "PRD-FIX-12M"]
    advice_records: list[dict] = []
    for i in range(1, n_adv + 1):
        cust = rng.choice(customers)
        pid = rng.choice(inv_products)
        mdt = (as_of - timedelta(days=rng.randint(1, 360))).isoformat()
        if cust["vulnerable_flag"] == 1 and rng.random() < 0.7:
            rec = "paused_vulnerable"
            vp = 1
            suit_done = 0
        else:
            rec = rng.choices(["buy", "switch", "hold", "declined_unsuitable"], weights=[55, 18, 17, 10])[0]
            vp = 0
            suit_done = 0 if pid == "PRD-FIX-12M" else 1
        rpq_valid = 1 if (cust["rpq_completed_at"] and cust["rpq_completed_at"] >= "2024-11-03") else 0
        advice_records.append({
            "advice_id": f"ADV-2026-{i:05d}",
            "customer_id": cust["customer_id"],
            "advisor_id": cust["assigned_advisor"],
            "meeting_date": mdt,
            "product_id": pid,
            "recommendation": rec,
            "amount_eur": round(rng.uniform(2500.0, 250000.0), 2),
            "suitability_done": suit_done,
            "rpq_valid": rpq_valid,
            "vulnerable_paused": vp,
            "call_recording_id": f"REC-2026-{i:05d}",
            "notes": f"Advisor {cust['assigned_advisor']} logged {rec} for {pid}.",
        })

    # Fee Waivers
    fee_waivers: list[dict] = [
        {"waiver_id": "FW-2026-088", "customer_id": "CUST-00018", "account_id": "ACC-018001", "requested_by": "ruth", "approved_by": "sabine", "waiver_type": "pb_amf_discount", "discount_bps": 12, "amount_eur": 4600.00, "status": "approved", "requested_at": "2026-10-16", "reason": "1.5M EUR DPM consolidation + 600k Lombard facility; within 15 bps desk-head authority."},
    ]
    for i in range(1, n_waiv):
        cust = rng.choice(customers)
        acct = acct_by_cust[cust["customer_id"]][0]
        if cust["segment"] == "private_banking":
            wtype = "pb_amf_discount"
            bps = rng.choice([10, 12, 15, 20])
            amt = round(rng.uniform(1500.0, 9500.0), 2)
            approver = "regional-head-pb" if bps > 15 else "sabine"
        else:
            wtype = rng.choice(["early_penalty_waiver", "wire_fee_refund", "overdraft_refund"])
            bps = None
            amt = round(rng.uniform(10.0, 650.0), 2)
            approver = "eu-desk-head" if cust["region"] == "EU" else "apac-desk-head"
        st = rng.choices(["approved", "pending", "rejected"], weights=[62, 24, 14])[0]
        fee_waivers.append({
            "waiver_id": f"FW-2026-{i + 100:04d}",
            "customer_id": cust["customer_id"],
            "account_id": acct["account_id"],
            "requested_by": cust["assigned_advisor"],
            "approved_by": approver if st == "approved" else None,
            "waiver_type": wtype,
            "discount_bps": bps,
            "amount_eur": amt,
            "status": st,
            "requested_at": (as_of - timedelta(days=rng.randint(1, 240))).isoformat(),
            "reason": f"{wtype} request for {cust['full_name']} ({cust['region']}).",
        })

    return {
        "products": products,
        "customers": customers,
        "accounts": accounts,
        "transactions": transactions,
        "complaints": complaints,
        "kyc_reviews": kyc_reviews,
        "advice_records": advice_records,
        "fee_waivers": fee_waivers,
    }


def threads(rng: random.Random, ctx) -> list[dict]:
    as_of = _as_of(ctx)
    small = _is_small(ctx)
    n_emails = 20 if small else 160
    n_chats = 8 if small else 35

    out: list[dict] = []
    email_topics = [
        ("Fixed Saver maturity rollover — CUST-{cid:05d}", "advisors-all",
         "Client CUST-{cid:05d} has a Fixed Saver maturing next month ({amt} EUR). Confirming whether they want to roll at 3.65% AER or sweep to their Corvane current account.",
         "Noted — maturity notice sent 30 days ahead. If no reply by 16:00 CET on maturity date, funds sweep automatically."),
        ("KYC periodic refresh reminder — CUST-{cid:05d}", "advisors-all",
         "High-risk 12-month KYC review for CUST-{cid:05d} is due in 14 days. Missing updated utility bill and Source of Wealth note.",
         "Encrypted portal link resent to client. Please avoid emailing raw IDs or IBANs."),
        ("Complaint SLA check (2-business-day ack) — CMP-2026-{cmp:05d}", "advisors-all",
         "Logged complaint CMP-2026-{cmp:05d} today for CUST-{cid:05d} ({cat}). Written acknowledgement draft ready for Tier 2 sign-off.",
         "Confirmed — within 2-business-day SLA. Final response due within 8 weeks."),
        ("EU equity client summary request — CUST-{cid:05d}", "advisors-eu",
         "Can you confirm the approved Q4 EU Client Summary for utilities and telecoms dividend payers before my 14:00 CET meeting?",
         "Attached the approved EU summary. Reminder: EU-licensed advisors only (`advisors-eu`)."),
        ("APAC short-duration bond fund RPQ check — CUST-{cid:05d}", "advisors-apac",
         "Checking RPQ validity for CUST-{cid:05d} ahead of a CV-SDB-APAC discussion — last RPQ is within 24 months.",
         "RPQ valid. Remember to deliver the KID and record the advice call ID."),
        ("Private Banking Lombard LTV check — CUST-{cid:05d}", "private-banking",
         "Client CUST-{cid:05d} wants to pledge 1.2M EUR of IG bonds (80% LTV) and 500k EUR of UCITS equity funds (65% LTV). Please confirm blended facility limit.",
         "Blended lending value confirmed at 1,285,000 EUR. Standard +5% margin call and +10% liquidation triggers apply."),
    ]

    for i in range(1, n_emails + 1):
        subj_t, acl, b1_t, b2_t = rng.choice(email_topics)
        cid = rng.randint(100, 1150)
        cmp_n = rng.randint(501, 1650)
        amt = rng.randint(5, 250) * 1000
        cat = rng.choice(COMPLAINT_CATEGORIES)
        dt = datetime.combine(as_of - timedelta(days=rng.randint(1, 180)), datetime.min.time()) + timedelta(hours=rng.randint(8, 17), minutes=rng.randint(0, 55))
        sender = "ruth.baptiste@corvane.example" if acl == "private-banking" else ("kenji.arai@corvane.example" if acl == "advisors-apac" else "elena.marsh@corvane.example")
        responder = "pb-ops@corvane.example" if acl == "private-banking" else ("apac-desk-head@corvane.example" if acl == "advisors-apac" else "client-care@corvane.example")
        b1 = b1_t.format(cid=cid, cmp=cmp_n, amt=amt, cat=cat) + DISCLAIMER_SHORT
        b2 = b2_t.format(cid=cid, cmp=cmp_n, amt=amt, cat=cat) + DISCLAIMER_SHORT
        out.append({
            "id": f"gen-email-{i:03d}",
            "kind": "email",
            "subject": subj_t.format(cid=cid, cmp=cmp_n),
            "acl": acl,
            "defects": [],
            "messages": [
                {"from": sender, "to": [responder], "cc": [], "at": dt.strftime("%Y-%m-%dT%H:%M:%SZ"), "body": b1, "attachments": []},
                {"from": responder, "to": [sender], "cc": [], "at": (dt + timedelta(minutes=rng.randint(18, 190))).strftime("%Y-%m-%dT%H:%M:%SZ"), "body": b2, "attachments": []},
            ],
        })

    channels = [
        ("#retail-advisors-eu", "advisors-eu", ["elena", "lukas", "marie", "tomas"]),
        ("#retail-advisors-apac", "advisors-apac", ["kenji", "mei-ling", "wei-jie"]),
        ("#private-banking-desk", "private-banking", ["ruth", "sabine", "pb-ops"]),
        ("#client-care-escalations", "advisors-all", ["care-lead", "elena", "kenji", "retail-ops"]),
        ("#compliance-alerts", "compliance", ["omar", "fcu-lead", "mlro"]),
    ]
    chat_snippets = [
        "Confirmed Fixed Saver 12M EUR rate is 3.65% AER effective Monday 08:00 CET.",
        "Reminder: log every spoken or written complaint same day so we hit the 2-business-day ack SLA.",
        "Paused an investment meeting today after client disclosed recent bereavement — vulnerable_flag=1 set.",
        "RPQ was 25 months old on CUST-{cid:05d}; refreshed on recorded line before fund recommendation.",
        "Please chase missing proof-of-address docs via encrypted KYC portal, never plain email.",
        "SEPA Instant is green; SWIFT cut-off remains 14:30 CET / 15:00 SGT.",
        "Double-check structured note concentration stays <= 20% for retail clients.",
        "Tier 2 Client Care cleared 6 open complaints today, zero 8-week breaches.",
        "Desk head approved 12 bps PB AMF discount; anything over 15 bps goes to Regional Head.",
        "OMS hard block verified on restricted list names — never share Control Room reasons.",
    ]

    for i in range(1, n_chats + 1):
        ch, acl, members = rng.choice(channels)
        base_dt = datetime.combine(as_of - timedelta(days=rng.randint(1, 90)), datetime.min.time()) + timedelta(hours=rng.randint(7, 16))
        n_msgs = 5 if small else rng.randint(8, 12)
        msgs = []
        for m in range(n_msgs):
            msgs.append({
                "from": rng.choice(members),
                "to": [ch],
                "cc": [],
                "at": (base_dt + timedelta(minutes=m * rng.randint(2, 9))).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "body": rng.choice(chat_snippets).format(cid=rng.randint(100, 1150)),
                "attachments": [],
            })
        out.append({
            "id": f"gen-chat-{i:03d}",
            "kind": "chat",
            "channel": ch,
            "acl": acl,
            "defects": [],
            "messages": msgs,
        })

    return out


def records(rng: random.Random, ctx) -> dict[str, list[dict]]:
    as_of = _as_of(ctx)
    small = _is_small(ctx)
    n_cmp = 120 if small else 1400
    n_kyc = 40 if small else 450

    cmp_records: list[dict] = []
    for i in range(1, n_cmp + 1):
        cid = rng.randint(1, 1200)
        cat = rng.choices(COMPLAINT_CATEGORIES, weights=COMPLAINT_WEIGHTS)[0]
        acct = f"CV-FS-{100000 + i}" if cat == "early_withdrawal_penalty" else f"CV-CA-{200000 + i}"
        rec_dt = as_of - timedelta(days=rng.randint(1, 320))
        # D-043: 15% inconsistent ID formats
        r = rng.random()
        if r < 0.08:
            case_ref = f"COMP/26/{i:04d}"
        elif r < 0.15:
            case_ref = f"#{i:04d}"
        else:
            case_ref = f"CMP-2026-{i:05d}"

        text = rng.choice(COMPLAINT_TEMPLATES[cat]).format(acct=acct, amt=rng.randint(5, 180) * 1000)
        # D-019: 12% contain synthetic PII in free text
        if rng.random() < 0.12:
            text += f" Client contact: client.{cid}@client.example, tel {_synth_phone(rng)}, IBAN EX00CORV0000{cid:06d}."

        cmp_records.append({
            "record_id": case_ref,
            "customer_id": f"CUST-{cid:05d}",
            "region": "EU" if rng.random() < 0.65 else "APAC",
            "category": cat,
            "received_at": rec_dt.isoformat(),
            "status": rng.choice(["open", "acknowledged", "investigating", "resolved", "closed"]),
            "free_text": text,
        })

    kyc_records: list[dict] = []
    for i in range(1, n_kyc + 1):
        cid = rng.randint(1, 1200)
        rr = rng.choices(["low", "medium", "high"], weights=[45, 35, 20])[0]
        miss = rng.choice(KYC_MISSING_DOCS)
        kyc_records.append({
            "record_id": f"KYC-CASE-2026-{i:04d}",
            "customer_id": f"CUST-{cid:05d}",
            "risk_rating": rr,
            "due_date": (as_of + timedelta(days=rng.randint(-45, 90))).isoformat(),
            "status": rng.choice(["pending", "awaiting_docs", "escalated", "approved", "blocked"]),
            "free_text": f"Periodic KYC review ({rr} risk). Outstanding item: {miss}. Portal link dispatched to client.",
        })

    return {"complaints": cmp_records, "kyc_cases": kyc_records}


def logs(rng: random.Random, ctx) -> list[dict]:
    as_of = _as_of(ctx)
    small = _is_small(ctx)
    n_logs = 400 if small else 12000

    users = [
        ("elena", "EU", ["advisors-all", "advisors-eu"]),
        ("kenji", "APAC", ["advisors-all", "advisors-apac"]),
        ("ruth", "EU", ["advisors-all", "advisors-eu", "private-banking"]),
        ("omar", "ALL", ["advisors-all", "compliance"]),
        ("intern", "EU", []),
    ]
    events = [
        ("kb.search", "fixed-saver", "ok"),
        ("kb.search", "suitability", "ok"),
        ("kb.search", "complaints", "ok"),
        ("kb.search", "research-eu-outlook", "ok"),
        ("kb.search", "research-apac-rates", "ok"),
        ("kb.search", "private-banking-fees", "ok"),
        ("kb.search", "insider-lists", "ok"),
        ("query_data", "customer_profile", "ok"),
        ("query_data", "open_complaints_by_region", "ok"),
        ("query_data", "overdue_kyc_by_risk", "ok"),
        ("query_data", "fixed_saver_maturing_between", "ok"),
        ("oms.order_check", "HLES.DE", "blocked_restricted"),
        ("oms.order_check", "VBTX.SW", "blocked_restricted"),
        ("oms.order_check", "CV-SDB-APAC", "ok"),
        ("ticket.propose", "complaint_intake", "ok"),
        ("ticket.approve", "complaint_intake", "ok"),
    ]

    rows: list[dict] = []
    base = datetime.combine(as_of - timedelta(days=30), datetime.min.time())
    for i in range(n_logs):
        user, reg, grps = rng.choices(users, weights=[34, 28, 22, 12, 4])[0]
        ev, res, st = rng.choice(events)
        # Enforce realistic ACL denials in audit logs
        if user == "intern":
            st = "denied_acl"
        elif res == "research-apac-rates" and "advisors-apac" not in grps:
            st = "denied_acl"
        elif res == "research-eu-outlook" and "advisors-eu" not in grps:
            st = "denied_acl"
        elif res == "private-banking-fees" and "private-banking" not in grps:
            st = "denied_acl"
        elif res == "insider-lists" and "compliance" not in grps:
            st = "denied_acl"

        ts = base + timedelta(seconds=rng.randint(0, 30 * 86400))
        rows.append({
            "ts": ts.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "event": ev,
            "user": user,
            "region": reg,
            "resource": res,
            "status": st,
            "latency_ms": rng.randint(4, 240),
            "trace_id": f"tr-bank-{i:06d}",
        })
    return rows
