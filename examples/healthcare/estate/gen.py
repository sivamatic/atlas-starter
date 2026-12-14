"""Seeded, deterministic volume generators for the Larchmere Community Clinic estate.

All patient and staff data is 100% synthetic (MRN prefix SYN-, phones 206-555-01xx,
emails @larchmere.example / @patient.example / @*.example).
"""
from __future__ import annotations

import datetime as dt
import random
from typing import Any


SITES = ["Main Clinic", "Eastside Annex", "Harborview Satellite"]
SITE_WEIGHTS = [0.52, 0.28, 0.20]

PAYERS = [
    "Cascadia Health Plan",
    "PacificCare Commercial",
    "Rainier Medicaid",
    "Medicare Part B",
    "Evergreen EPO",
]
PAYER_WEIGHTS = [0.28, 0.22, 0.30, 0.13, 0.07]

LANGUAGES = ["English", "Spanish", "Mandarin", "Vietnamese", "Somali", "Russian", "Arabic", "ASL"]
LANG_WEIGHTS = [0.68, 0.14, 0.05, 0.04, 0.03, 0.02, 0.02, 0.02]

FIRST_NAMES = [
    "Mateo", "Mei-Ling", "Darnell", "Amina", "Robert", "Linh", "Clara", "Samuel",
    "Nadia", "Hector", "Priya", "Arthur", "Thomas", "Evelyn", "Kenneth", "Victor",
    "Fatima", "Patricia", "Daniel", "Marcus", "Hannah", "Gregory", "Sofia", "Omar",
    "Yuki", "Kwame", "Elena", "David", "Grace", "Carlos", "Rachel", "Sanjay",
    "Miriam", "Isaac", "Nora", "Tariq", "Beatriz", "Owen", "Keiko", "Lukas",
]

LAST_NAMES = [
    "Rivera", "Wu", "Washington", "Hassan", "Kowalczyk", "Nguyen", "Bennett", "Osei",
    "Petrova", "Ramirez", "Deshmukh", "MacLeod", "Alvarez", "Morales", "Okafor", "Reyes",
    "Al-Mansoor", "Lindholm", "Park", "Bell", "Lind", "Vance", "Gomez", "Farouk",
    "Tanaka", "Mensah", "Novak", "Kim", "Chen", "Patel", "Solis", "Bauer",
    "Abdi", "Sato", "Kaur", "Rossi", "Diaz", "Haddad", "Cho", "Silva",
]

ICD10_PROFILES = [
    ("E11.65", "Type 2 diabetes mellitus with hyperglycaemia", "99214", 16280),
    ("I10", "Essential primary hypertension", "99213", 11460),
    ("I48.0", "Paroxysmal atrial fibrillation", "99214", 16280),
    ("M54.16", "Radiculopathy, lumbar region", "99214", 16280),
    ("J45.40", "Moderate persistent asthma, uncomplicated", "99213", 11460),
    ("E03.9", "Hypothyroidism, unspecified", "99213", 11460),
    ("F32.1", "Major depressive disorder, moderate", "99214", 16280),
    ("M17.11", "Unilateral primary osteoarthritis, right knee", "99213", 11460),
    ("G47.33", "Obstructive sleep apnoea", "99214", 16280),
    ("N39.0", "Urinary tract infection, site not specified", "99213", 11460),
    ("Z00.00", "General adult medical examination", "99203", 14850),
    ("E78.5", "Hyperlipidaemia, unspecified", "99213", 11460),
]

PA_SERVICES = [
    ("72148", "M54.16", "imaging", "MRI lumbar spine without contrast"),
    ("70551", "G43.909", "imaging", "MRI brain without contrast"),
    ("71250", "R91.8", "imaging", "CT thorax without contrast"),
    ("93247", "I48.0", "cardiac_diagnostics", "14-day ambulatory ECG Zio monitor"),
    ("J3490", "E11.65", "specialty_pharmacy", "Semaglutide GLP-1 receptor agonist"),
    ("J0135", "M05.79", "specialty_pharmacy", "Adalimumab biosimilar"),
    ("J0517", "L20.9", "specialty_pharmacy", "Dupilumab biologic"),
    ("E2103", "E11.65", "dme", "Continuous glucose monitor (CGM)"),
    ("E0601", "G47.33", "dme", "CPAP continuous positive airway pressure"),
]

SPECIALTIES = [
    ("Cardiology", "Harborview Cardiology Associates"),
    ("Orthopaedics", "Cascade Orthopaedic Specialists"),
    ("Endocrinology", "Soundview Diabetes & Endocrine"),
    ("Neurology", "Pacific Northwest Neuro Clinic"),
    ("Gastroenterology", "Puget Digestive Health"),
    ("Dermatology", "Emerald City Dermatology"),
    ("Ophthalmology", "Rainier Eye Institute"),
    ("Physical Therapy", "Eastside Spine & Rehab PT"),
]

LAB_ORDERS = [
    ("83036", "Hemoglobin A1c (HbA1c)"),
    ("80048", "Basic Metabolic Panel (BMP)"),
    ("80061", "Lipid Panel"),
    ("84443", "Thyroid Stimulating Hormone (TSH)"),
    ("85610", "Prothrombin Time / INR"),
    ("85025", "Complete Blood Count (CBC)"),
    ("82043", "Urine Albumin-to-Creatinine Ratio (uACR)"),
]

DENIAL_CODES = ["CO-16", "CO-197", "CO-50", "CO-29", "PR-1", "CO-18"]
DENIAL_WEIGHTS = [0.28, 0.25, 0.22, 0.08, 0.11, 0.06]

HIPAA_EMAIL_FOOTER = (
    "\n\n---\nCONFIDENTIALITY NOTICE: This electronic mail transmission and any accompanying "
    "attachments are intended solely for the use of the named addressee(s) and may contain "
    "privileged, confidential, or legally protected information under HIPAA (45 CFR Parts 160 and 164). "
    "If you are not the intended recipient, any review, copying, disclosure, or distribution is strictly "
    "prohibited. Please notify privacy@larchmere.example immediately and permanently delete this message."
)


def _as_of_date(ctx: Any) -> dt.date:
    val = getattr(ctx, "as_of", None)
    if val is None and isinstance(ctx, dict):
        val = ctx.get("as_of")
    if isinstance(val, dt.datetime):
        return val.date()
    if isinstance(val, dt.date):
        return val
    if isinstance(val, str) and val:
        return dt.date.fromisoformat(val[:10])
    return dt.date(2026, 11, 3)


def _is_small(ctx: Any) -> bool:
    if hasattr(ctx, "small"):
        return bool(getattr(ctx, "small"))
    if isinstance(ctx, dict):
        return bool(ctx.get("small", False))
    return False


def _wchoice(rng: random.Random, items: list[Any], weights: list[float]) -> Any:
    return rng.choices(items, weights=weights, k=1)[0]


def _synth_phone(rng: random.Random) -> str:
    return f"206-555-01{rng.randint(0, 99):02d}"


def _staff_rows() -> list[dict[str, Any]]:
    return [
        {"staff_id": "STF-001", "username": "maria", "full_name": "Maria Santos", "role": "Front desk coordinator", "department": "Patient Access", "site": "Main Clinic", "acl_group": "staff", "active": 1},
        {"staff_id": "STF-002", "username": "devon", "full_name": "Devon Price", "role": "Billing specialist", "department": "Revenue Cycle", "site": "Main Clinic", "acl_group": "billing", "active": 1},
        {"staff_id": "STF-003", "username": "okoye", "full_name": "Dr. Ada Okoye", "role": "Physician", "department": "Primary Care", "site": "Main Clinic", "acl_group": "clinical", "active": 1},
        {"staff_id": "STF-004", "username": "lin", "full_name": "Lin Zhou", "role": "Practice nurse", "department": "Nursing", "site": "Main Clinic", "acl_group": "clinical", "active": 1},
        {"staff_id": "STF-005", "username": "temp", "full_name": "Jordan Blake", "role": "Agency temp, not yet credentialed", "department": "Patient Access", "site": "Harborview Satellite", "acl_group": "none", "active": 0},
        {"staff_id": "STF-006", "username": "priya_nair", "full_name": "Priya Nair, PharmD", "role": "Clinical pharmacist", "department": "Pharmacy", "site": "Eastside Annex", "acl_group": "pharmacy", "active": 1},
        {"staff_id": "STF-007", "username": "carlos", "full_name": "Carlos Mendez", "role": "Prior authorization coordinator", "department": "Prior Auth & Referrals", "site": "Main Clinic", "acl_group": "prior-auth", "active": 1},
        {"staff_id": "STF-008", "username": "hannah", "full_name": "Hannah Osei", "role": "Privacy and compliance officer", "department": "Privacy & Compliance", "site": "Main Clinic", "acl_group": "privacy", "active": 1},
        {"staff_id": "STF-009", "username": "samir", "full_name": "Samir Haddad", "role": "EHR and clinical informatics analyst", "department": "IT & Informatics", "site": "Main Clinic", "acl_group": "admin", "active": 1},
        {"staff_id": "STF-010", "username": "elena", "full_name": "Dr. Elena Kowalski", "role": "Medical director", "department": "Clinical Governance", "site": "Main Clinic", "acl_group": "clinical", "active": 1},
        {"staff_id": "STF-011", "username": "garcia", "full_name": "Dr. Jose Garcia", "role": "Physician", "department": "Primary Care", "site": "Eastside Annex", "acl_group": "clinical", "active": 1},
        {"staff_id": "STF-012", "username": "tanya_b", "full_name": "Dr. Tanya Brooks", "role": "Physician", "department": "Primary Care", "site": "Harborview Satellite", "acl_group": "clinical", "active": 1},
        {"staff_id": "STF-013", "username": "nina_p", "full_name": "Nina Patel, NP", "role": "Nurse practitioner", "department": "Primary Care", "site": "Main Clinic", "acl_group": "clinical", "active": 1},
        {"staff_id": "STF-014", "username": "keith_w", "full_name": "Keith Morales, PA-C", "role": "Physician assistant", "department": "Primary Care", "site": "Eastside Annex", "acl_group": "clinical", "active": 1},
        {"staff_id": "STF-015", "username": "sara_k", "full_name": "Sara Kim, LCSW", "role": "Behavioural health clinician", "department": "Behavioural Health", "site": "Main Clinic", "acl_group": "clinical", "active": 1},
        {"staff_id": "STF-016", "username": "diego_r", "full_name": "Diego Ruiz, RN", "role": "Practice nurse", "department": "Nursing", "site": "Eastside Annex", "acl_group": "clinical", "active": 1},
        {"staff_id": "STF-017", "username": "amina_f", "full_name": "Amina Farah, RN", "role": "Float practice nurse", "department": "Nursing", "site": "Harborview Satellite", "acl_group": "clinical", "active": 1},
        {"staff_id": "STF-018", "username": "rachel_m", "full_name": "Rachel Meyer", "role": "Prior authorization coordinator", "department": "Prior Auth & Referrals", "site": "Eastside Annex", "acl_group": "prior-auth", "active": 1},
        {"staff_id": "STF-019", "username": "omar_s", "full_name": "Omar Siddiqui", "role": "Billing specialist", "department": "Revenue Cycle", "site": "Eastside Annex", "acl_group": "billing", "active": 1},
        {"staff_id": "STF-020", "username": "chloe_t", "full_name": "Chloe Tran", "role": "Front desk coordinator", "department": "Patient Access", "site": "Eastside Annex", "acl_group": "staff", "active": 1},
        {"staff_id": "STF-021", "username": "ben_o", "full_name": "Ben Okafor", "role": "Front desk coordinator", "department": "Patient Access", "site": "Harborview Satellite", "acl_group": "staff", "active": 1},
        {"staff_id": "STF-022", "username": "lucia_v", "full_name": "Lucia Vargas", "role": "Care navigator", "department": "Patient Access", "site": "Main Clinic", "acl_group": "staff", "active": 1},
        {"staff_id": "STF-023", "username": "grant_h", "full_name": "Grant Holloway", "role": "Medical coder", "department": "Revenue Cycle", "site": "Main Clinic", "acl_group": "billing", "active": 1},
        {"staff_id": "STF-024", "username": "mei_c", "full_name": "Mei Chen, PharmD", "role": "Staff pharmacist", "department": "Pharmacy", "site": "Main Clinic", "acl_group": "pharmacy", "active": 1},
    ]


def _seed_named_patients() -> list[dict[str, Any]]:
    """Anchor synthetic patients referenced across forms, scans, and threads."""
    return [
        {"mrn": "SYN-100412", "full_name": "Daniel Park", "dob": "1974-08-03", "phone": "206-555-0114", "email": "daniel.park@patient.example", "primary_site": "Main Clinic", "payer_name": "Cascadia Health Plan", "member_id": "MBR-440412", "preferred_language": "English", "needs_interpreter": 0, "portal_enrolled": 1, "active": 1},
        {"mrn": "SYN-104218", "full_name": "Thomas Alvarez", "dob": "1958-07-14", "phone": "206-555-0148", "email": "thomas.alvarez@patient.example", "primary_site": "Main Clinic", "payer_name": "Cascadia Health Plan", "member_id": "MBR-444218", "preferred_language": "English", "needs_interpreter": 0, "portal_enrolled": 1, "active": 1},
        {"mrn": "SYN-104821", "full_name": "Marcus Bell", "dob": "1968-05-19", "phone": "206-555-0142", "email": "marcus.bell@patient.example", "primary_site": "Main Clinic", "payer_name": "PacificCare Commercial", "member_id": "MBR-444821", "preferred_language": "English", "needs_interpreter": 0, "portal_enrolled": 1, "active": 1},
        {"mrn": "SYN-107740", "full_name": "Hannah Lind", "dob": "1983-03-21", "phone": "206-555-0149", "email": "hannah.lind@patient.example", "primary_site": "Eastside Annex", "payer_name": "Rainier Medicaid", "member_id": "MBR-447740", "preferred_language": "English", "needs_interpreter": 0, "portal_enrolled": 1, "active": 1},
        {"mrn": "SYN-108934", "full_name": "Evelyn Morales", "dob": "1972-11-09", "phone": "206-555-0152", "email": "evelyn.morales@patient.example", "primary_site": "Main Clinic", "payer_name": "Cascadia Health Plan", "member_id": "MBR-448934", "preferred_language": "Spanish", "needs_interpreter": 1, "portal_enrolled": 1, "active": 1},
        {"mrn": "SYN-109112", "full_name": "Gregory Vance", "dob": "1961-10-11", "phone": "206-555-0153", "email": "gregory.vance@patient.example", "primary_site": "Harborview Satellite", "payer_name": "Cascadia Health Plan", "member_id": "MBR-449112", "preferred_language": "English", "needs_interpreter": 0, "portal_enrolled": 1, "active": 1},
    ]


def tables(rng: random.Random, ctx: Any) -> dict[str, list[dict[str, Any]]]:
    """Generate ~13,600 synthetic DB rows matching db/schema.sql (scaled down when ctx.small=True)."""
    as_of = _as_of_date(ctx)
    small = _is_small(ctx)

    n_patients = 120 if small else 1500
    n_appts = 280 if small else 3600
    n_encounters = 220 if small else 2800
    n_orders = 180 if small else 2400
    n_pas = 75 if small else 850
    n_referrals = 75 if small else 850
    n_claims = 140 if small else 1600

    staff = _staff_rows()
    providers = [s for s in staff if s["role"] in ("Physician", "Nurse practitioner", "Physician assistant", "Medical director")]
    pa_coordinators = [s for s in staff if s["acl_group"] == "prior-auth"]

    patients = _seed_named_patients()
    used_mrns = {p["mrn"] for p in patients}
    seq = 100001
    while len(patients) < n_patients:
        mrn = f"SYN-{seq:06d}"
        seq += 1
        if mrn in used_mrns:
            continue
        used_mrns.add(mrn)
        fn = rng.choice(FIRST_NAMES)
        ln = rng.choice(LAST_NAMES)
        dob_year = rng.randint(1938, 2022)
        dob_day = rng.randint(1, 28)
        dob_month = rng.randint(1, 12)
        lang = _wchoice(rng, LANGUAGES, LANG_WEIGHTS)
        needs_interp = 1 if (lang != "English" and rng.random() < 0.78) else 0
        patients.append({
            "mrn": mrn,
            "full_name": f"{fn} {ln}",
            "dob": f"{dob_year:04d}-{dob_month:02d}-{dob_day:02d}",
            "phone": _synth_phone(rng),
            "email": f"{fn.lower().replace('-', '')}.{ln.lower()}.{seq % 97}@patient.example",
            "primary_site": _wchoice(rng, SITES, SITE_WEIGHTS),
            "payer_name": _wchoice(rng, PAYERS, PAYER_WEIGHTS),
            "member_id": f"MBR-{400000 + len(patients):06d}",
            "preferred_language": lang,
            "needs_interpreter": needs_interp,
            "portal_enrolled": 1 if rng.random() < 0.76 else 0,
            "active": 1,
        })

    appointments: list[dict[str, Any]] = []
    for i in range(1, n_appts + 1):
        pat = rng.choice(patients)
        prov = rng.choice(providers)
        days_ago = rng.randint(-14, 150)
        appt_date = as_of - dt.timedelta(days=days_ago)
        hour = rng.randint(8, 16)
        minute = rng.choice([0, 20, 40])
        is_new = rng.random() < 0.18
        appt_type = "new_patient" if is_new else rng.choice(["follow_up", "follow_up", "same_day_urgent", "telehealth"])
        base_dur = 40 if is_new else 20
        interp = 1 if (pat["needs_interpreter"] and rng.random() < 0.92) else 0
        dur = base_dur + (20 if interp else 0)
        sched_dt = dt.datetime(appt_date.year, appt_date.month, appt_date.day, hour, minute)
        if days_ago < 0:
            status = "scheduled"
            ns_at = None
        else:
            r = rng.random()
            if r < 0.80:
                status = "completed"
                ns_at = None
            elif r < 0.895:
                status = "no_show"
                ns_at = (sched_dt + dt.timedelta(minutes=15)).strftime("%Y-%m-%dT%H:%M:00-07:00")
            else:
                status = "cancelled"
                ns_at = None
        appointments.append({
            "appointment_id": f"APT-2026-{i:05d}",
            "mrn": pat["mrn"],
            "provider_id": prov["staff_id"],
            "site": pat["primary_site"],
            "appointment_type": appt_type,
            "scheduled_at": sched_dt.strftime("%Y-%m-%dT%H:%M:00-07:00"),
            "duration_minutes": dur,
            "interpreter_booked": interp,
            "status": status,
            "no_show_marked_at": ns_at,
        })

    encounters: list[dict[str, Any]] = []
    for i in range(1, n_encounters + 1):
        pat = rng.choice(patients)
        prov = rng.choice(providers)
        days_ago = rng.randint(1, 165)
        enc_date = as_of - dt.timedelta(days=days_ago)
        icd, _, cpt, _ = rng.choice(ICD10_PROFILES)
        enc_type = _wchoice(rng, ["established", "new_patient", "telehealth", "same_day_urgent"], [0.58, 0.16, 0.16, 0.10])
        encounters.append({
            "encounter_id": f"ENC-2026-{i:05d}",
            "mrn": pat["mrn"],
            "provider_id": prov["staff_id"],
            "site": pat["primary_site"],
            "encounter_date": enc_date.isoformat(),
            "encounter_type": enc_type,
            "primary_icd10": icd,
            "primary_cpt": cpt,
            "status": "signed" if rng.random() < 0.96 else "open",
            "note_signed_at": f"{enc_date.isoformat()}T{rng.randint(15, 18):02d}:{rng.randint(0, 59):02d}:00-07:00",
        })

    orders: list[dict[str, Any]] = []
    for i in range(1, n_orders + 1):
        enc = rng.choice(encounters)
        otype = _wchoice(rng, ["lab", "imaging", "medication", "dme"], [0.55, 0.20, 0.18, 0.07])
        enc_date = dt.date.fromisoformat(enc["encounter_date"])
        if otype == "lab":
            code, desc = rng.choice(LAB_ORDERS)
            r = rng.random()
            if r < 0.80:
                flag = "normal"
                status = "resulted"
                rel_date = enc_date + dt.timedelta(days=rng.randint(1, 3))
                released_at = f"{rel_date.isoformat()}T14:00:00-07:00" if rel_date <= as_of else None
            elif r < 0.96:
                flag = "abnormal"
                status = rng.choice(["reviewed_pending_call", "clinician_called", "nurse_messaged", "resulted"])
                released_at = f"{(enc_date + dt.timedelta(days=4)).isoformat()}T15:30:00-07:00" if status == "resulted" else None
            else:
                flag = "critical"
                status = "clinician_called"
                released_at = f"{(enc_date + dt.timedelta(days=1)).isoformat()}T17:00:00-07:00"
        else:
            cpt, _, _, desc = rng.choice(PA_SERVICES)
            code = cpt
            flag = None
            status = rng.choice(["ordered", "completed", "pending_auth"])
            released_at = None
        orders.append({
            "order_id": f"ORD-2026-{i:05d}",
            "encounter_id": enc["encounter_id"],
            "mrn": enc["mrn"],
            "ordering_provider_id": enc["provider_id"],
            "order_type": otype,
            "code": code,
            "description": desc,
            "ordered_at": f"{enc['encounter_date']}T{rng.randint(9, 16):02d}:15:00-07:00",
            "status": status,
            "result_flag": flag,
            "released_to_portal_at": released_at,
        })

    prior_auth_requests: list[dict[str, Any]] = []
    for i in range(1, n_pas + 1):
        pat = rng.choice(patients)
        ord_row = rng.choice(orders)
        cpt, icd, cat, _ = rng.choice(PA_SERVICES)
        urgency = _wchoice(rng, ["routine", "urgent", "stat"], [0.74, 0.21, 0.05])
        days_ago = rng.randint(1, 90)
        sub_date = as_of - dt.timedelta(days=days_ago)
        sla_days = 1 if urgency in ("urgent", "stat") else (3 if pat["payer_name"] == "Rainier Medicaid" else 5)
        due_date = sub_date + dt.timedelta(days=sla_days)
        if days_ago <= 8:
            status = _wchoice(rng, ["pending", "in_review", "more_info_requested", "approved", "denied"], [0.35, 0.25, 0.18, 0.15, 0.07])
        else:
            status = _wchoice(rng, ["approved", "denied", "more_info_requested", "pending"], [0.74, 0.15, 0.06, 0.05])
        denial_code = rng.choice(["CO-50", "CO-16", "CO-197"]) if status == "denied" else None
        prior_auth_requests.append({
            "pa_id": f"PA-2026-{i:04d}",
            "mrn": pat["mrn"],
            "order_id": ord_row["order_id"],
            "payer_name": pat["payer_name"],
            "cpt_code": cpt,
            "icd10_code": icd,
            "service_category": cat,
            "urgency": urgency,
            "submitted_at": f"{sub_date.isoformat()}T10:30:00-07:00",
            "decision_due_at": due_date.isoformat(),
            "status": status,
            "denial_reason_code": denial_code,
            "assigned_staff_id": rng.choice(pa_coordinators)["staff_id"],
        })

    referrals: list[dict[str, Any]] = []
    for i in range(1, n_referrals + 1):
        pat = rng.choice(patients)
        prov = rng.choice(providers)
        spec, ext_clinic = rng.choice(SPECIALTIES)
        urgency = _wchoice(rng, ["routine", "urgent", "stat"], [0.72, 0.23, 0.05])
        days_ago = rng.randint(1, 120)
        created = as_of - dt.timedelta(days=days_ago)
        status = _wchoice(rng, ["completed", "scheduled", "new", "pending_auth", "awaiting_records"], [0.48, 0.22, 0.11, 0.11, 0.08])
        channel = _wchoice(rng, ["fax", "e_referral", "portal", "phone"], [0.42, 0.34, 0.16, 0.08])
        sched = (created + dt.timedelta(days=rng.randint(3, 21))).isoformat() if status in ("scheduled", "completed") else None
        referrals.append({
            "referral_id": f"REF-2026-{i:04d}",
            "mrn": pat["mrn"],
            "referring_provider_id": prov["staff_id"],
            "specialty": spec,
            "external_clinic": ext_clinic,
            "urgency": urgency,
            "created_at": f"{created.isoformat()}T11:00:00-07:00",
            "status": status,
            "intake_channel": channel,
            "scheduled_date": sched,
        })

    claims: list[dict[str, Any]] = []
    pat_by_mrn = {p["mrn"]: p for p in patients}
    for i in range(1, n_claims + 1):
        enc = rng.choice(encounters)
        pat = pat_by_mrn[enc["mrn"]]
        enc_date = dt.date.fromisoformat(enc["encounter_date"])
        lag = rng.choices([1, 2, 3, 4, 5, 7, 11], weights=[0.20, 0.26, 0.24, 0.15, 0.09, 0.04, 0.02], k=1)[0]
        sub_date = min(as_of, enc_date + dt.timedelta(days=lag))
        billed = rng.choice([11460, 14850, 16280, 21840, 24800, 34910, 41200])
        r = rng.random()
        if r < 0.77:
            status = "paid"
            allowed = int(billed * rng.uniform(0.78, 1.0))
            denial = None
            resub = None
        elif r < 0.89:
            status = "denied"
            allowed = 0
            denial = _wchoice(rng, DENIAL_CODES, DENIAL_WEIGHTS)
            resub = (sub_date + dt.timedelta(days=rng.randint(5, 25))).isoformat() if rng.random() < 0.55 else None
            if resub and resub > as_of.isoformat():
                resub = None
        else:
            status = "submitted"
            allowed = None
            denial = None
            resub = None
        claims.append({
            "claim_id": f"CLM-2026-{i:05d}",
            "encounter_id": enc["encounter_id"],
            "mrn": enc["mrn"],
            "payer_name": pat["payer_name"],
            "cpt_code": enc["primary_cpt"],
            "billed_amount_cents": billed,
            "allowed_amount_cents": allowed,
            "submitted_at": f"{sub_date.isoformat()}T16:10:00-07:00",
            "status": status,
            "denial_reason_code": denial,
            "resubmitted_at": resub,
        })

    return {
        "staff": staff,
        "patients": patients,
        "appointments": appointments,
        "encounters": encounters,
        "orders": orders,
        "prior_auth_requests": prior_auth_requests,
        "referrals": referrals,
        "claims": claims,
    }


def threads(rng: random.Random, ctx: Any) -> list[dict[str, Any]]:
    """Generate 160 varied email threads + 38 chat threads (~380 chat messages)."""
    as_of = _as_of_date(ctx)
    small = _is_small(ctx)
    n_emails = 20 if small else 160
    n_chats = 6 if small else 38

    out: list[dict[str, Any]] = []

    email_topics = [
        ("835 ERA denial batch follow-up", ["billing"], "devon@larchmere.example", "carlos@larchmere.example",
         "Reviewed today's 835 ERA batch for {payer}. Found {cnt} claims hitting {code} on CPT {cpt}. Please confirm box 23 prior-auth tracking numbers before our 30-day resubmission deadline.",
         "Checked the EHR Prior Auth queue — {cnt} tracking numbers attached in EHR secure notes. Ready for corrected claim frequency code 7 submission."),
        ("LanguageBridge interpreter booking confirmation", ["staff"], "maria@larchmere.example", "lin@larchmere.example",
         "Booked a {lang} interpreter via LanguageBridge for {site} on {date}. Added 20 minutes to the appointment slot per `pol-scheduling-2026`.",
         "Thanks Maria! Exam-room VRI iPad is charged and the rooming MA sees the language banner."),
        ("CloudFax referral rescan request", ["clinical", "prior-auth"], "carlos@larchmere.example", "samir@larchmere.example",
         "Inbound fax from {clinic} arrived skewed at 150 DPI with unreadable CPT digits. Flagged as RESCAN_REQUIRED and requested a clean Direct Secure Messaging PDF.",
         "Confirmed webhook receipt on `CFX-INBOUND-01` was clean; noise came from the sender's thermal fax machine."),
        ("48-hour 270/271 eligibility exception", ["staff", "billing"], "maria@larchmere.example", "devon@larchmere.example",
         "Morning 270/271 batch flagged {cnt} inactive {payer} member cards for {site} visits on {date}. Reaching out to patients after two-identifier verification.",
         "Thanks — remember if Rainier Medicaid lapsed on redetermination, apply provisional Band A Sliding-Fee self-attestation so care isn't delayed."),
        ("Vaccine refrigerator twice-daily DDL check", ["clinical", "pharmacy"], "lin@larchmere.example", "priya_nair@larchmere.example",
         "Completed 08:00 and 16:00 Pacific DDL logs at {site} for {date}. Min {tmin} C, max {tmax} C — steady inside 2.0 to 8.0 C.",
         "Logged and verified — thank you Lin."),
        ("Prior-auth ageing check (Day 6 escalation)", ["billing", "prior-auth"], "carlos@larchmere.example", "elena@larchmere.example",
         "Escalated {cnt} overdue {payer} authorizations past their 5-business-day SLA for CPT {cpt}. Payer rep promised portal determination within 24 hours.",
         "Keep me posted if any flip to CO-50 denial so Dr. Okoye can book a peer-to-peer inside the 5-business-day window."),
        ("Good Faith Estimate & cost estimate letter queue", ["billing", "staff"], "devon@larchmere.example", "maria@larchmere.example",
         "Drafted {cnt} written cost estimate letters for non-covered {payer} services and uninsured visits at {site}. Ready for patient portal delivery.",
         "Confirmed — no statement issued until the written estimate is delivered per `sop-cost-estimate-letters`."),
        ("Monthly HIPAA minimum-necessary reminder", ["staff", "privacy"], "hannah@larchmere.example", "maria@larchmere.example",
         "Reminder for {site} huddles this week: always verify full name + DOB before confirming a caller is a patient, and keep all patient details out of Teams/Slack.",
         "Shared at our 7:50 AM huddle today and verified all workstations have privacy screens."),
    ]

    for i in range(1, n_emails + 1):
        subj_base, acl, sender, recip, body1_t, body2_t = email_topics[(i - 1) % len(email_topics)]
        day = as_of - dt.timedelta(days=rng.randint(1, 120))
        payer = rng.choice(PAYERS)
        site = rng.choice(SITES)
        cpt, _, _, _ = rng.choice(PA_SERVICES)
        code = rng.choice(DENIAL_CODES)
        _, clinic = rng.choice(SPECIALTIES)
        lang = rng.choice(LANGUAGES[1:])
        cnt = rng.randint(2, 9)
        tmin = round(rng.uniform(2.8, 4.2), 1)
        tmax = round(rng.uniform(5.0, 7.1), 1)
        fmt = dict(payer=payer, site=site, cpt=cpt, code=code, clinic=clinic, lang=lang, cnt=cnt, date=day.isoformat(), tmin=tmin, tmax=tmax)
        b1 = body1_t.format(**fmt) + (HIPAA_EMAIL_FOOTER if i % 3 == 0 else "")
        b2 = body2_t.format(**fmt)
        if i % 4 == 0:
            b2 += f"\n\n> On {day.isoformat()}, {sender} wrote:\n> {body1_t.format(**fmt)[:120]}..."
        out.append({
            "id": f"gen-email-{i:04d}",
            "kind": "email",
            "subject": f"{subj_base} ({site} - {day.isoformat()})",
            "acl": acl,
            "defects": ["D-016"] if i % 3 == 0 else [],
            "messages": [
                {"from": sender, "to": [recip], "cc": [], "at": f"{day.isoformat()}T09:{rng.randint(10, 55):02d}:00-07:00", "attachments": [], "body": b1},
                {"from": recip, "to": [sender], "cc": [], "at": f"{day.isoformat()}T11:{rng.randint(10, 55):02d}:00-07:00", "attachments": [], "body": b2},
            ],
        })

    channels = [
        ("#front-desk", ["staff"], ["maria", "chloe_t", "ben_o", "lucia_v"]),
        ("#billing-denials", ["billing"], ["devon", "omar_s", "grant_h", "carlos"]),
        ("#prior-auth-ops", ["prior-auth", "billing"], ["carlos", "rachel_m", "okoye", "priya_nair"]),
        ("#clinical-huddle", ["clinical"], ["okoye", "lin", "priya_nair", "elena", "diego_r"]),
        ("#ehr-support", ["staff", "admin"], ["samir", "maria", "lin", "devon"]),
        ("#privacy-alerts", ["privacy", "admin"], ["hannah", "samir", "elena"]),
    ]

    chat_snippets = {
        "#front-desk": [
            "8:00 AM same-day slots released cleanly across {site}.",
            "Two patients hit 2 no-shows in 6 months — care navigator calling today to offer transit vouchers.",
            "Booked a 60-minute new patient slot with {lang} VRI interpreter.",
            "Reminder: zero no-show fee at Larchmere — ignore any old 2024 printouts.",
            "Patient portal invite sent after verifying full name and DOB.",
            "Waitlist cleared for morning urgent nurse-line callbacks.",
            "Eligibility exception queue down to 2 items for tomorrow.",
            "ASL in-person interpreter request submitted 48h ahead via LanguageBridge.",
            "Logged written records request in Privacy Queue — 30 calendar days, first annual copy free.",
            "Reception monitors checked for privacy-filter alignment.",
        ],
        "#billing-denials": [
            "Submitted 837P batch within 5 business days of encounter date.",
            "Fixed {cnt} CO-16 telehealth claims by adding modifier 95 and resubmitted inside 30 days.",
            "Verified Rainier Medicaid G0467 visits at $218.40 PPS rate.",
            "Drafted non-covered service cost estimate letter before issuing patient statement.",
            "Voided 1 CO-18 exact duplicate claim on {payer} remittance.",
            "Checked signed Medicare ABN + modifier GA on screening lab order.",
            "Hardship write-off under $500 approved by Billing Lead.",
            "Pulled clearinghouse 277CA acceptance receipt to appeal CO-29 timely filing.",
            "Flagged {payer} CO-50 lumbar MRI denial for Carlos to review 6-week PT docs.",
            "Q4 clean-claim first-pass rate holding steady at 91.4%.",
        ],
        "#prior-auth-ops": [
            "Submitted electronic PA via {payer} portal for CPT {cpt}.",
            "GLP-1 packet checked: HbA1c >= 7.5% within 90 days and 3 months metformin confirmed.",
            "Booked 15-minute P2P slot inside the 5-business-day denial window.",
            "Confirmed Cascadia Health 6-week conservative PT rule before sending lumbar MRI 72148.",
            "Closed referral loop with {clinic} — consult note routed to Dr. Okoye's inbox.",
            "CPAP sleep study AHI >= 15 attached to DME prior auth.",
            "Adalimumab biosimilar packet verified negative QuantiFERON-TB Gold and Hep B.",
            "Reminder: use canonical PA-YYYY-NNNN IDs in EHR queue.",
            "Urgent cardiology referral met 72-hour SLA with Harborview Cardiology.",
            "CGM renewal packet uploaded with documented hypoglycaemia history.",
        ],
        "#clinical-huddle": [
            "Normal lab results signed off — portal auto-release within 3 business days.",
            "Abnormal BMP phoned to patient before portal release; documented with .ABNLOUTREACH.",
            "Vaccine fridge DDL checked at 08:00 Pacific: 4.1 C.",
            "Executed diabetes standing order for 3-month HbA1c recheck.",
            "Reminder: prescribe levothyroxine and B12 strictly in mcg, never mg.",
            "Oral methotrexate double-checked for WEEKLY dosing only.",
            "PHQ-9 >= 15 warm handoff completed with Integrated Behavioural Health.",
            "Controlled substance refill PDMP check completed inside 72-hour window.",
            "Warfarin INR 2.4 within 2.0-3.0 target — next check in 4 weeks.",
            "Unreachable abnormal lab hit day 2 — practice nurse sending EHR secure message.",
        ],
        "#ehr-support": [
            "CloudFax EHR bridge `CFX-INBOUND-01` healthy; average delivery 42 seconds.",
            "Verified EHR v2026.3 audit logs emit UTC timestamps with explicit Z.",
            "Harborview float nurse RBAC profile verified — zero false BTG alerts.",
            "Encrypted 7:00 AM downtime schedule backup refreshed on reception binder.",
            "Cleared stale printer queue at {site} — zero PHI left on tray.",
            "Portal password reset emails delivering in < 10 seconds.",
            "Direct Secure Messaging TLS 1.3 certificate renewed.",
            "Confirmed uncredentialed agency temp remains in empty ACL group [].",
            "Ran nightly SQLite/Postgres backup integrity check — checksum clean.",
            "Updated LanguageBridge iPad VRI app on exam rooms 1-8.",
        ],
        "#privacy-alerts": [
            "Audited weekly Break-the-Glass events — 100% matched active scheduled encounters.",
            "Verified `ATLAS_TRACE_CONTENT=0` active on staging and production.",
            "Reviewed NorthSound Diagnostics Lab BAA 5-business-day breach SLA.",
            "Subpoena without judge signature held pending HIPAA patient authorization.",
            "Completed quarterly ACL audit across all 7 groups — zero cross-team leaks.",
            "Scrubbed accidental PHI message from general chat and logged staff coaching.",
            "Verified 6-year immutable audit-log retention vault capacity.",
            "Spot-checked Safe Harbor 18-identifier de-identification on Q3 analytics export.",
            "Annual HIPAA training completion now at 98% of active staff.",
            "Confirmed zero agency temps have active EHR tokens prior to Gate 4.",
        ],
    }

    for i in range(1, n_chats + 1):
        chan, acl, members = channels[(i - 1) % len(channels)]
        day = as_of - dt.timedelta(days=rng.randint(1, 90))
        snippets = chat_snippets[chan]
        msgs = []
        n_msgs = 6 if small else 10
        for m in range(n_msgs):
            text = snippets[(i + m) % len(snippets)].format(
                site=rng.choice(SITES),
                payer=rng.choice(PAYERS),
                cpt=rng.choice(PA_SERVICES)[0],
                clinic=rng.choice(SPECIALTIES)[1],
                lang=rng.choice(LANGUAGES[1:]),
                cnt=rng.randint(2, 7),
            )
            msgs.append({
                "from": members[m % len(members)],
                "at": f"{day.isoformat()}T{8 + (m // 2):02d}:{(m * 7) % 60:02d}:00-07:00",
                "body": text,
            })
        out.append({
            "id": f"gen-chat-{i:04d}",
            "kind": "chat",
            "channel": chan,
            "acl": acl,
            "defects": [],
            "messages": msgs,
        })

    return out


def records(rng: random.Random, ctx: Any) -> dict[str, list[dict[str, Any]]]:
    """Generate 1,800 case records with varied free-text notes (scaled for --small)."""
    as_of = _as_of_date(ctx)
    small = _is_small(ctx)
    n_pa_cases = 100 if small else 1000
    n_ref_cases = 80 if small else 800

    pa_cases: list[dict[str, Any]] = []
    for i in range(1, n_pa_cases + 1):
        day = as_of - dt.timedelta(days=rng.randint(1, 140))
        payer = _wchoice(rng, PAYERS, PAYER_WEIGHTS)
        cpt, icd, cat, desc = rng.choice(PA_SERVICES)
        mrn_num = 100001 + (i % 1400)
        # Plant D-043 inconsistent IDs in ~8% of records
        if i % 13 == 0:
            pa_id = f"PA2026{i:04d}"
            mrn = f"SYN{mrn_num:06d}"
        elif i % 29 == 0:
            pa_id = f"PA-{i}"
            mrn = f"{mrn_num:06d}"
        else:
            pa_id = f"PA-2026-{i:04d}"
            mrn = f"SYN-{mrn_num:06d}"

        status = _wchoice(rng, ["approved", "pending", "in_review", "more_info_requested", "denied"], [0.55, 0.14, 0.11, 0.10, 0.10])
        note_parts = [f"Requested {desc} (CPT {cpt}, ICD-10 {icd}) under {payer}."]
        if cpt == "72148":
            wks = rng.choice([4, 6, 7, 8])
            note_parts.append(f"Documented {wks} weeks of supervised PT and focused neurological exam.")
        elif cpt == "J3490":
            a1c = round(rng.uniform(7.5, 10.4), 1)
            note_parts.append(f"Recent HbA1c {a1c}% within 90 days; metformin >= 1500 mg daily for {rng.randint(3, 9)} months.")
        elif cpt == "E0601":
            note_parts.append(f"Home sleep study AHI {round(rng.uniform(15.2, 38.0), 1)} events/hr attached.")
        else:
            note_parts.append("Signed encounter note and relevant lab/imaging attachments uploaded via electronic portal.")

        # Plant D-038 synthetic PHI in free-text notes on ~5% of cases
        defects: list[str] = []
        if i % 13 == 0 or i % 29 == 0:
            defects.append("D-043")
        if i % 20 == 0:
            fn, ln = rng.choice(FIRST_NAMES), rng.choice(LAST_NAMES)
            note_parts.append(f"Callback note: patient {fn} {ln} DOB {rng.randint(1950, 1995)}-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d} phone {_synth_phone(rng)}.")
            defects.append("D-038")
        if i % 25 == 0:
            note_parts.append("Current thyroid med listed as levothyroxine 0.05 mg (50 mcg) daily.")
            defects.append("D-023")

        pa_cases.append({
            "case_id": pa_id,
            "mrn": mrn,
            "payer_name": payer,
            "site": _wchoice(rng, SITES, SITE_WEIGHTS),
            "service_category": cat,
            "cpt_code": cpt,
            "icd10_code": icd,
            "created_at": f"{day.isoformat()}T{rng.randint(8, 16):02d}:{rng.randint(0, 59):02d}:00-07:00",
            "status": status,
            "notes": " ".join(note_parts),
            "defects": defects,
        })

    ref_cases: list[dict[str, Any]] = []
    for i in range(1, n_ref_cases + 1):
        day = as_of - dt.timedelta(days=rng.randint(1, 140))
        spec, clinic = rng.choice(SPECIALTIES)
        urgency = _wchoice(rng, ["routine", "urgent", "stat"], [0.72, 0.23, 0.05])
        channel = _wchoice(rng, ["fax", "e_referral", "portal", "phone"], [0.44, 0.32, 0.16, 0.08])
        status = _wchoice(rng, ["closed_loop", "scheduled", "pending_auth", "awaiting_consult_note", "new"], [0.46, 0.22, 0.12, 0.12, 0.08])
        ocr_conf = round(rng.uniform(0.62, 0.99), 2) if channel == "fax" else 1.0
        ref_defects: list[str] = []
        note = (
            f"{urgency.upper()} {spec} referral routed to {clinic} via {channel}. "
            f"Loop status: {status}. "
            + ("Low-DPI fax scan flagged for coordinator verification." if ocr_conf < 0.78 else "Clean clinical packet verified.")
        )
        # Plant D-038 synthetic PHI in ~5% of referral intake free-text notes as well
        if i % 20 == 0:
            fn, ln = rng.choice(FIRST_NAMES), rng.choice(LAST_NAMES)
            dx = rng.choice(["persistent atrial fibrillation", "lumbar radiculopathy", "uncontrolled T2DM", "recurrent syncope"])
            note += f" Coordinator note: patient {fn} {ln} DOB {rng.randint(1950, 1995)}-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d} dx {dx} callback {_synth_phone(rng)}."
            ref_defects.append("D-038")
        ref_cases.append({
            "case_id": f"REF-2026-{i:04d}",
            "mrn": f"SYN-{100001 + (i % 1400):06d}",
            "site": _wchoice(rng, SITES, SITE_WEIGHTS),
            "specialty": spec,
            "external_clinic": clinic,
            "urgency": urgency,
            "intake_channel": channel,
            "ocr_confidence": ocr_conf,
            "created_at": f"{day.isoformat()}T{rng.randint(8, 16):02d}:{rng.randint(0, 59):02d}:00-07:00",
            "status": status,
            "notes": note,
            "defects": ref_defects,
        })

    return {
        "prior_auth_cases": pa_cases,
        "referral_intake_cases": ref_cases,
    }


def logs(rng: random.Random, ctx: Any) -> list[dict[str, Any]]:
    """Generate 12,000 EHR access audit JSONL events including break-the-glass events."""
    as_of = _as_of_date(ctx)
    small = _is_small(ctx)
    n_events = 800 if small else 12000

    staff = _staff_rows()
    active_staff = [s for s in staff if s["active"] == 1]
    event_types = ["chart_view", "order_sign", "portal_release", "billing_lookup", "referral_fax", "break_the_glass", "rbac_denied"]
    event_weights = [0.48, 0.16, 0.12, 0.13, 0.08, 0.008, 0.022]

    btg_reasons = [
        "ACUTE_CHEST_PAIN_CROSS_COVERAGE",
        "FLOAT_NURSE_HARBORVIEW_TRIAGE",
        "ON_CALL_CRITICAL_LAB_CALLBACK",
        "EMERGENCY_BEHAVIOURAL_HANDOFF",
        "UNASSIGNED_WALKIN_URGENT_CARE",
    ]

    out: list[dict[str, Any]] = []
    for i in range(1, n_events + 1):
        day = as_of - dt.timedelta(days=rng.randint(0, 90))
        et = _wchoice(rng, event_types, event_weights)
        if et == "rbac_denied" and rng.random() < 0.35:
            actor = staff[4]  # Jordan Blake (uncredentialed temp)
            outcome = "denied"
        else:
            actor = rng.choice(active_staff)
            outcome = "denied" if et == "rbac_denied" else "allowed"

        # Clinic hours 08:00-18:30 Pacific -> 15:00-01:30 UTC
        utc_hour = (rng.randint(8, 18) + 7) % 24
        utc_min = rng.randint(0, 59)
        utc_sec = rng.randint(0, 59)
        # Plant D-042 timezone ambiguity (~12% missing trailing Z)
        if i % 8 == 0:
            ts = f"{day.isoformat()} {utc_hour:02d}:{utc_min:02d}:{utc_sec:02d}"
        else:
            ts = f"{day.isoformat()}T{utc_hour:02d}:{utc_min:02d}:{utc_sec:02d}Z"

        ev: dict[str, Any] = {
            "event_id": f"AUD-{i:06d}",
            "timestamp": ts,
            "event_type": et,
            "actor_username": actor["username"],
            "actor_role": actor["role"],
            "actor_acl_group": actor["acl_group"],
            "site": actor["site"],
            "target_mrn": f"SYN-{100001 + rng.randint(0, 1499):06d}",
            "outcome": outcome,
        }
        if et == "break_the_glass":
            ev["btg_justification"] = rng.choice(btg_reasons)
            ev["privacy_alert_sent"] = True
            ev["audit_status"] = "verified_treatment" if rng.random() < 0.92 else "pending_privacy_review"
        elif et == "rbac_denied":
            ev["deny_reason"] = "uncredentialed_temp_empty_acl" if actor["username"] == "temp" else "minimum_necessary_group_mismatch"
        out.append(ev)

    return out
