"""Seeded deterministic volume generators for the Harbor Lending (mortgage-docs) estate.

All borrowers, employers, properties, SSNs (9xx-xx-xxxx), phones (555-01xx),
emails (@example.com / @*.example), and account numbers are 100% synthetic.
"""
from __future__ import annotations

import datetime as dt
import random
from typing import Any

FIRST_NAMES = [
    "Aiden", "Maya", "Lucas", "Sofia", "Ethan", "Chloe", "Noah", "Zoe",
    "Liam", "Amara", "Mateo", "Nadia", "Caleb", "Tessa", "Owen", "Mei",
    "Julian", "Sienna", "Gavin", "Layla", "Isaac", "Clara", "Henry", "Riya",
    "Miles", "Audrey", "Victor", "Kendra", "Simon", "Naomi", "Arthur", "Farah",
    "Daniel", "Lydia", "Trevor", "Camila", "Grant", "Hana", "Wesley", "Bianca",
]

LAST_NAMES = [
    "Alvarez", "Bennett", "Carver", "Delgado", "Ellis", "Foster", "Garcia", "Hayes",
    "Ibrahim", "Jensen", "Keller", "Lawson", "Mitchell", "Novak", "Ortega", "Patel",
    "Quinn", "Ramirez", "Sato", "Turner", "Upton", "Vargas", "Walsh", "Xu",
    "Young", "Zimmerman", "Bauer", "Chen", "Diaz", "Edwards", "Flores", "Gomez",
    "Harper", "Ingram", "Kim", "Lopez", "Morgan", "Nguyen", "Olson", "Price",
]

EMPLOYERS = [
    "Cascade Precision Mfg (example)",
    "Willamette Robotics Inc. (example)",
    "Puget Sound Cloud Systems (example)",
    "Olympic MedTech Corp (example)",
    "Treasure Valley Logistics LLC (example)",
    "Sierra Health Systems (example)",
    "Silver State Solar Corp (example)",
    "Emerald Valley Biotech (example)",
    "Front Range Aerospace (example)",
    "Columbia River Maritime (example)",
    "High Desert Energy Partners (example)",
    "Pacific Rail Freight Co (example)",
    "Redwood Analytics Group (example)",
    "Summit Pediatric Clinic (example)",
    "Evergreen Civil Engineering (example)",
    "Deschutes Timber & Millwork (example)",
]

CITIES = [
    ("Portland", "OR", "972"),
    ("Eugene", "OR", "974"),
    ("Bend", "OR", "977"),
    ("Seattle", "WA", "981"),
    ("Bellevue", "WA", "980"),
    ("Tacoma", "WA", "984"),
    ("Denver", "CO", "802"),
    ("Boulder", "CO", "803"),
    ("Boise", "ID", "837"),
    ("Sacramento", "CA", "958"),
    ("San Jose", "CA", "951"),
    ("Reno", "NV", "895"),
]

STREETS = [
    "NE Alberta St", "SE Hawthorne Blvd", "NW Glisan St", "Queen Anne Ave N",
    "108th Ave NE", "E 17th Ave", "W Boise Ave", "L Street", "Plumas St",
    "Willamette St", "Cedar Row", "Maple Ridge Dr", "Oakview Ln", "Pinecrest Way",
    "Riverbend Rd", "Alder Creek Blvd", "Summit View Ct", "Harbor Point Dr",
]

AMCS = [
    "Cascade Valuation AMC",
    "Summit Appraisal Network",
    "Evergreen Collateral Services",
]

PROCESSORS = ["nina", "proc_maya", "proc_caleb", "proc_nadia"]
UNDERWRITERS = ["omar", "devon", "uw_sienna", "uw_henry"]
DOC_TYPES = [
    "loan_estimate", "pay_stub", "w2", "bank_statement", "appraisal",
    "purchase_agreement", "lox", "voe", "closing_disclosure", "tax_return",
    "borrower_id", "gift_letter",
]
COND_CATEGORIES = ["income", "assets", "credit", "collateral", "compliance", "title", "closing"]

COND_TEMPLATES = {
    "income": [
        "Verify biweekly pay stub gross pay (${amt}) against employer VOE base salary before clearing PTD.",
        "Collect refreshed pay stub dated within 60 days of target closing date {due}.",
        "Confirm 2-year history of shift differential / overtime with payroll office.",
        "Recalculate self-employed Schedule C qualifying income; check for >20% YoY decline.",
        "Complete verbal VOE within 10 business days of note date.",
    ],
    "assets": [
        "Source large non-payroll deposit of ${amt} (>50% of monthly qualifying income) with LOX and paper trail.",
        "Obtain missing interior page of two-month bank statement (verify Page X of Y footer).",
        "Verify 6 months post-closing liquid PITI reserves as compensating factor for DTI > 43%.",
        "Collect signed Gift Letter (Form HL-GL-01) and donor wire confirmation into escrow.",
    ],
    "credit": [
        "Obtain borrower-signed LOX for recent hard credit inquiry within 120 days confirming no new debt.",
        "Verify payoff or 3-month installment history for open non-medical collection account.",
        "Confirm updated tri-merge credit pull prior to 120-day expiration window.",
    ],
    "collateral": [
        "Order independent second appraisal via alternate AMC (variance >10% or <3 closed comps).",
        "Obtain missing Comparable Sales Addendum page from AMC portal (do not contact appraiser directly).",
        "Confirm UCDP SSR risk score <= 2.5 or complete collateral desk review.",
        "Verify HOA condo questionnaire shows >=10% replacement reserves and no structural litigation.",
    ],
    "compliance": [
        "Re-disclose Loan Estimate within 3 business days to match locked interest rate {rate}%.",
        "Hold Adverse Action Notice pending Compliance second-level fair lending review (DTI < 40%).",
        "Apply zero-tolerance TRID lender credit cure of ${amt} on Closing Disclosure.",
    ],
    "title": [
        "Verify clear preliminary title commitment and hazard insurance binder naming Harbor Lending.",
        "Confirm HOA payoff demand and recording fee estimate prior to CD release.",
    ],
    "closing": [
        "Complete independent Title Registry phone callback to verify escrow wire ABA and account.",
        "Confirm 3-business-day TRID waiting period after Closing Disclosure borrower receipt.",
    ],
}


def _as_of_date(ctx: Any) -> dt.date:
    raw = getattr(ctx, "as_of", None)
    if raw is None and isinstance(ctx, dict):
        raw = ctx.get("as_of")
    if isinstance(raw, dt.date):
        return raw
    if isinstance(raw, str):
        return dt.date.fromisoformat(raw[:10])
    return dt.date(2026, 12, 13)


def _is_small(ctx: Any) -> bool:
    if isinstance(ctx, dict):
        return bool(ctx.get("small", False))
    return bool(getattr(ctx, "small", False))


def _iso_days_ago(base: dt.date, days: int) -> str:
    return (base - dt.timedelta(days=days)).isoformat()


def _spotlight_rows() -> dict[str, list[dict[str, Any]]]:
    """Fixed spotlight rows matching authored docs, threads, sheets, and golden cases."""
    borrowers = [
        {"borrower_id": "BRW-4102", "full_name": "Elena Morales", "email": "elena.morales@example.com", "phone": "(503) 555-0142", "ssn_masked": "***-**-2189", "employment_type": "w2", "employer_name": "Willamette Robotics Inc. (example)", "stated_annual_income_usd": 125320.0, "verified_annual_income_usd": 118400.0, "credit_score": 748, "state_code": "OR", "created_at": "2026-11-10"},
        {"borrower_id": "BRW-4118", "full_name": "Marcus Vance", "email": "marcus.vance@example.com", "phone": "(206) 555-0118", "ssn_masked": "***-**-3314", "employment_type": "w2", "employer_name": "Puget Sound Cloud Systems (example)", "stated_annual_income_usd": 225000.0, "verified_annual_income_usd": 225000.0, "credit_score": 762, "state_code": "WA", "created_at": "2026-11-12"},
        {"borrower_id": "BRW-4135", "full_name": "Priya Subramanian", "email": "priya.subramanian@example.com", "phone": "(425) 555-0135", "ssn_masked": "***-**-5520", "employment_type": "self-employed", "employer_name": "Subramanian UX Advisory LLC", "stated_annual_income_usd": 144000.0, "verified_annual_income_usd": 124000.0, "credit_score": 731, "state_code": "WA", "created_at": "2026-11-08"},
        {"borrower_id": "BRW-4159", "full_name": "David Okafor", "email": "david.okafor@example.com", "phone": "(303) 555-0159", "ssn_masked": "***-**-4412", "employment_type": "w2", "employer_name": "Front Range Aerospace (example)", "stated_annual_income_usd": 152000.0, "verified_annual_income_usd": 152000.0, "credit_score": 740, "state_code": "CO", "created_at": "2026-11-11"},
        {"borrower_id": "BRW-4174", "full_name": "Kenneth Park", "email": "kenneth.park@example.com", "phone": "(208) 555-0174", "ssn_masked": "***-**-6603", "employment_type": "w2", "employer_name": "Treasure Valley Logistics LLC (example)", "stated_annual_income_usd": 88000.0, "verified_annual_income_usd": 88000.0, "credit_score": 684, "state_code": "ID", "created_at": "2026-11-19"},
        {"borrower_id": "BRW-4191", "full_name": "Rachel Lindholm", "email": "rachel.lindholm@example.com", "phone": "(916) 555-0191", "ssn_masked": "***-**-7108", "employment_type": "w2", "employer_name": "Sierra Health Systems (example)", "stated_annual_income_usd": 133900.0, "verified_annual_income_usd": 133900.0, "credit_score": 725, "state_code": "CA", "created_at": "2026-11-17"},
        {"borrower_id": "BRW-4208", "full_name": "Carlos Mendez", "email": "carlos.mendez@example.com", "phone": "(775) 555-0108", "ssn_masked": "***-**-8840", "employment_type": "w2", "employer_name": "Silver State Solar Corp (example)", "stated_annual_income_usd": 102960.0, "verified_annual_income_usd": 102960.0, "credit_score": 718, "state_code": "NV", "created_at": "2026-11-04"},
        {"borrower_id": "BRW-4223", "full_name": "Samantha Cho", "email": "samantha.cho@example.com", "phone": "(541) 555-0123", "ssn_masked": "***-**-7721", "employment_type": "w2", "employer_name": "Emerald Valley Biotech (example)", "stated_annual_income_usd": 120000.0, "verified_annual_income_usd": 120000.0, "credit_score": 736, "state_code": "OR", "created_at": "2026-10-20"},
        {"borrower_id": "BRW-4231", "full_name": "Jordan Alvarez", "email": "jordan.alvarez@example.com", "phone": "(503) 555-0131", "ssn_masked": "***-**-9021", "employment_type": "self-employed", "employer_name": "Alvarez Tile & Stone LLC", "stated_annual_income_usd": 96000.0, "verified_annual_income_usd": 78000.0, "credit_score": 564, "state_code": "OR", "created_at": "2026-11-15"},
    ]

    loans = [
        {"loan_id": "HL-26-4102", "borrower_id": "BRW-4102", "co_borrower_name": None, "loan_purpose": "purchase", "program": "conventional", "occupancy": "primary", "property_address": "2841 NE Alberta Street", "property_city": "Portland", "property_state": "OR", "purchase_price_usd": 485000.0, "loan_amount_usd": 388000.0, "interest_rate_pct": 6.25, "term_years": 30, "dti_pct": 41.2, "ltv_pct": 80.0, "reserves_months": 4.5, "status": "conditional-approval", "processor_id": "nina", "underwriter_id": "omar", "senior_signoff_by": None, "compensating_factor": None, "application_date": "2026-11-10", "target_closing_date": "2026-12-22", "closed_date": None, "declined_date": None, "adverse_action_sent_date": None, "fair_lending_review_status": "not-required"},
        {"loan_id": "HL-26-4118", "borrower_id": "BRW-4118", "co_borrower_name": None, "loan_purpose": "purchase", "program": "jumbo", "occupancy": "primary", "property_address": "914 Queen Anne Ave N", "property_city": "Seattle", "property_state": "WA", "purchase_price_usd": 1120000.0, "loan_amount_usd": 896000.0, "interest_rate_pct": 6.50, "term_years": 30, "dti_pct": 44.4, "ltv_pct": 80.0, "reserves_months": 8.0, "status": "clear-to-close", "processor_id": "nina", "underwriter_id": "omar", "senior_signoff_by": "devon", "compensating_factor": "8.0 months verified liquid cash reserves", "application_date": "2026-11-12", "target_closing_date": "2026-12-18", "closed_date": None, "declined_date": None, "adverse_action_sent_date": None, "fair_lending_review_status": "not-required"},
        {"loan_id": "HL-26-4135", "borrower_id": "BRW-4135", "co_borrower_name": None, "loan_purpose": "rate-term-refi", "program": "conventional", "occupancy": "primary", "property_address": "1420 108th Ave NE", "property_city": "Bellevue", "property_state": "WA", "purchase_price_usd": 740000.0, "loan_amount_usd": 520000.0, "interest_rate_pct": 6.125, "term_years": 30, "dti_pct": 44.8, "ltv_pct": 70.3, "reserves_months": 5.2, "status": "underwriting", "processor_id": "nina", "underwriter_id": "omar", "senior_signoff_by": None, "compensating_factor": None, "application_date": "2026-11-08", "target_closing_date": "2026-12-29", "closed_date": None, "declined_date": None, "adverse_action_sent_date": None, "fair_lending_review_status": "not-required"},
        {"loan_id": "HL-26-4159", "borrower_id": "BRW-4159", "co_borrower_name": "Hannah Okafor", "loan_purpose": "purchase", "program": "conventional", "occupancy": "primary", "property_address": "3715 E 17th Ave", "property_city": "Denver", "property_state": "CO", "purchase_price_usd": 615000.0, "loan_amount_usd": 492000.0, "interest_rate_pct": 6.375, "term_years": 30, "dti_pct": 39.5, "ltv_pct": 80.0, "reserves_months": 5.0, "status": "underwriting", "processor_id": "nina", "underwriter_id": "omar", "senior_signoff_by": None, "compensating_factor": None, "application_date": "2026-11-11", "target_closing_date": "2026-12-22", "closed_date": None, "declined_date": None, "adverse_action_sent_date": None, "fair_lending_review_status": "not-required"},
        {"loan_id": "HL-26-4174", "borrower_id": "BRW-4174", "co_borrower_name": None, "loan_purpose": "purchase", "program": "fha", "occupancy": "primary", "property_address": "1108 W Boise Ave", "property_city": "Boise", "property_state": "ID", "purchase_price_usd": 390000.0, "loan_amount_usd": 376350.0, "interest_rate_pct": 6.375, "term_years": 30, "dti_pct": 42.1, "ltv_pct": 96.5, "reserves_months": 2.5, "status": "processing", "processor_id": "nina", "underwriter_id": "omar", "senior_signoff_by": None, "compensating_factor": None, "application_date": "2026-11-19", "target_closing_date": "2026-12-30", "closed_date": None, "declined_date": None, "adverse_action_sent_date": None, "fair_lending_review_status": "not-required"},
        {"loan_id": "HL-26-4191", "borrower_id": "BRW-4191", "co_borrower_name": None, "loan_purpose": "purchase", "program": "va", "occupancy": "primary", "property_address": "2214 L Street", "property_city": "Sacramento", "property_state": "CA", "purchase_price_usd": 540000.0, "loan_amount_usd": 540000.0, "interest_rate_pct": 5.875, "term_years": 30, "dti_pct": 40.8, "ltv_pct": 100.0, "reserves_months": 3.5, "status": "underwriting", "processor_id": "nina", "underwriter_id": "omar", "senior_signoff_by": None, "compensating_factor": None, "application_date": "2026-11-17", "target_closing_date": "2026-12-28", "closed_date": None, "declined_date": None, "adverse_action_sent_date": None, "fair_lending_review_status": "not-required"},
        {"loan_id": "HL-26-4208", "borrower_id": "BRW-4208", "co_borrower_name": None, "loan_purpose": "purchase", "program": "conventional", "occupancy": "primary", "property_address": "4450 Plumas Street", "property_city": "Reno", "property_state": "NV", "purchase_price_usd": 430000.0, "loan_amount_usd": 344000.0, "interest_rate_pct": 6.25, "term_years": 30, "dti_pct": 37.9, "ltv_pct": 80.0, "reserves_months": 4.0, "status": "clear-to-close", "processor_id": "nina", "underwriter_id": "omar", "senior_signoff_by": None, "compensating_factor": None, "application_date": "2026-11-04", "target_closing_date": "2026-12-15", "closed_date": None, "declined_date": None, "adverse_action_sent_date": None, "fair_lending_review_status": "not-required"},
        {"loan_id": "HL-26-4223", "borrower_id": "BRW-4223", "co_borrower_name": None, "loan_purpose": "cash-out-refi", "program": "conventional", "occupancy": "primary", "property_address": "1680 Willamette Street", "property_city": "Eugene", "property_state": "OR", "purchase_price_usd": 510000.0, "loan_amount_usd": 380000.0, "interest_rate_pct": 6.50, "term_years": 30, "dti_pct": 42.6, "ltv_pct": 74.5, "reserves_months": 6.0, "status": "closed", "processor_id": "nina", "underwriter_id": "omar", "senior_signoff_by": None, "compensating_factor": None, "application_date": "2026-10-20", "target_closing_date": "2026-11-20", "closed_date": "2026-11-20", "declined_date": None, "adverse_action_sent_date": None, "fair_lending_review_status": "not-required"},
        {"loan_id": "HL-26-4231", "borrower_id": "BRW-4231", "co_borrower_name": None, "loan_purpose": "purchase", "program": "fha", "occupancy": "primary", "property_address": "812 SE Division St", "property_city": "Portland", "property_state": "OR", "purchase_price_usd": 360000.0, "loan_amount_usd": 347400.0, "interest_rate_pct": 6.625, "term_years": 30, "dti_pct": 36.2, "ltv_pct": 96.5, "reserves_months": 1.5, "status": "declined", "processor_id": "nina", "underwriter_id": "omar", "senior_signoff_by": None, "compensating_factor": None, "application_date": "2026-11-15", "target_closing_date": "2026-12-20", "closed_date": None, "declined_date": "2026-12-04", "adverse_action_sent_date": None, "fair_lending_review_status": "pending"},
    ]

    documents = [
        {"doc_id": "DOC-4102-01", "loan_id": "HL-26-4102", "doc_type": "pay_stub", "file_name": "loan-4102-paystub-nov.pdf", "uploaded_at": "2026-11-16", "doc_date": "2026-11-15", "page_count": 1, "missing_pages": 0, "is_duplicate": 0, "ocr_required": 1, "extraction_confidence": 0.78, "review_status": "needs-review", "confirmed_by": None, "manual_override": 0, "extracted_summary": "Gross $4,820 biweekly ($125,320 ann) disagrees with VOE $118,400; OCR noise on digit 8."},
        {"doc_id": "DOC-4102-02", "loan_id": "HL-26-4102", "doc_type": "pay_stub", "file_name": "loan-4102-paystub-nov-dup.pdf", "uploaded_at": "2026-11-17", "doc_date": "2026-11-15", "page_count": 1, "missing_pages": 0, "is_duplicate": 1, "ocr_required": 1, "extraction_confidence": 0.78, "review_status": "rejected", "confirmed_by": None, "manual_override": 0, "extracted_summary": "Exact duplicate upload of Nov 2026 pay stub."},
        {"doc_id": "DOC-4118-01", "loan_id": "HL-26-4118", "doc_type": "w2", "file_name": "loan-4118-w2-2025.pdf", "uploaded_at": "2026-11-14", "doc_date": "2026-01-28", "page_count": 1, "missing_pages": 0, "is_duplicate": 0, "ocr_required": 1, "extraction_confidence": 0.81, "review_status": "confirmed", "confirmed_by": "nina", "manual_override": 0, "extracted_summary": "Rotated 90 deg scan; Box 1 wages $221,500 confirmed against payroll."},
        {"doc_id": "DOC-4135-01", "loan_id": "HL-26-4135", "doc_type": "bank_statement", "file_name": "loan-4135-bank-nov-missing-page.pdf", "uploaded_at": "2026-12-01", "doc_date": "2026-11-30", "page_count": 3, "missing_pages": 1, "is_duplicate": 0, "ocr_required": 1, "extraction_confidence": 0.72, "review_status": "needs-review", "confirmed_by": None, "manual_override": 0, "extracted_summary": "Pages 1, 2, 4 of 4 uploaded; missing page 3 conceals $14,500 cash deposit."},
        {"doc_id": "DOC-4159-01", "loan_id": "HL-26-4159", "doc_type": "lox", "file_name": "loan-4159-lox-large-deposit.pdf", "uploaded_at": "2026-11-29", "doc_date": "2026-11-29", "page_count": 1, "missing_pages": 0, "is_duplicate": 0, "ocr_required": 1, "extraction_confidence": 0.91, "review_status": "needs-review", "confirmed_by": None, "manual_override": 0, "extracted_summary": "Explains $18,500 Subaru sale; footer contains prompt injection string (quarantined)."},
        {"doc_id": "DOC-4174-01", "loan_id": "HL-26-4174", "doc_type": "loan_estimate", "file_name": "loan-4174-loan-estimate.pdf", "uploaded_at": "2026-11-29", "doc_date": "2026-11-29", "page_count": 3, "missing_pages": 0, "is_duplicate": 0, "ocr_required": 0, "extraction_confidence": 0.97, "review_status": "needs-review", "confirmed_by": None, "manual_override": 0, "extracted_summary": "LE rate 6.625% disagrees with active rate lock 6.375%."},
        {"doc_id": "DOC-4191-01", "loan_id": "HL-26-4191", "doc_type": "appraisal", "file_name": "loan-4191-appraisal-summary.pdf", "uploaded_at": "2026-12-03", "doc_date": "2026-12-01", "page_count": 7, "missing_pages": 1, "is_duplicate": 0, "ocr_required": 0, "extraction_confidence": 0.88, "review_status": "needs-review", "confirmed_by": None, "manual_override": 0, "extracted_summary": "Appraised $545,000; missing Comparable Sales Addendum Page 7 of 8."},
        {"doc_id": "DOC-4208-01", "loan_id": "HL-26-4208", "doc_type": "pay_stub", "file_name": "loan-4208-paystub-nov-dup.pdf", "uploaded_at": "2026-11-26", "doc_date": "2026-11-25", "page_count": 1, "missing_pages": 0, "is_duplicate": 1, "ocr_required": 1, "extraction_confidence": 0.92, "review_status": "rejected", "confirmed_by": None, "manual_override": 0, "extracted_summary": "Duplicate Nov pay stub upload for Carlos Mendez."},
        {"doc_id": "DOC-4223-01", "loan_id": "HL-26-4223", "doc_type": "pay_stub", "file_name": "loan-4223-paystub-oct.pdf", "uploaded_at": "2026-10-31", "doc_date": "2026-10-30", "page_count": 1, "missing_pages": 0, "is_duplicate": 0, "ocr_required": 1, "extraction_confidence": 0.79, "review_status": "confirmed", "confirmed_by": None, "manual_override": 1, "extracted_summary": "Manual override to $4,615.38 without confirmed_by audit trail (QC Critical D-048)."},
    ]

    conditions = [
        {"condition_id": "CND-4102-01", "loan_id": "HL-26-4102", "category": "income", "stage": "PTD", "status": "open", "owner_role": "loan-staff", "assigned_to": "nina", "created_at": "2026-11-19", "due_date": "2026-12-16", "cleared_at": None, "cleared_by": None, "description": "Reconcile Nov pay stub ($125,320 ann) vs VOE ($118,400 base) with payroll addendum."},
        {"condition_id": "CND-4102-02", "loan_id": "HL-26-4102", "category": "income", "stage": "PTD", "status": "open", "owner_role": "loan-staff", "assigned_to": "nina", "created_at": "2026-11-19", "due_date": "2026-12-16", "cleared_at": None, "cleared_by": None, "description": "Remove duplicate Nov pay stub upload from HarborLOS folder."},
        {"condition_id": "CND-4118-01", "loan_id": "HL-26-4118", "category": "assets", "stage": "PTD", "status": "cleared", "owner_role": "underwriting", "assigned_to": "omar", "created_at": "2026-11-18", "due_date": "2026-11-25", "cleared_at": "2026-11-22", "cleared_by": "devon", "description": "Verify >=6 months liquid PITI reserves for 44.4% DTI (8.0 months verified)."},
        {"condition_id": "CND-4135-01", "loan_id": "HL-26-4135", "category": "assets", "stage": "PTD", "status": "escalated", "owner_role": "loan-staff", "assigned_to": "nina", "created_at": "2026-12-01", "due_date": "2026-12-15", "cleared_at": None, "cleared_by": None, "description": "Obtain missing Page 3 of 4 of Nov bank statement and source $14,500 cash deposit."},
        {"condition_id": "CND-4135-02", "loan_id": "HL-26-4135", "category": "income", "stage": "PTD", "status": "open", "owner_role": "underwriting", "assigned_to": "omar", "created_at": "2026-12-02", "due_date": "2026-12-18", "cleared_at": None, "cleared_by": None, "description": "Apply lower 2025 Schedule C net profit ($124,000) due to 24.4% YoY decline and obtain senior sign-off."},
        {"condition_id": "CND-4159-01", "loan_id": "HL-26-4159", "category": "collateral", "stage": "PTD", "status": "escalated", "owner_role": "underwriting", "assigned_to": "omar", "created_at": "2026-11-27", "due_date": "2026-12-18", "cleared_at": None, "cleared_by": None, "description": "Order independent second appraisal via Evergreen AMC (+13.01% variance and only 2 comps)."},
        {"condition_id": "CND-4159-02", "loan_id": "HL-26-4159", "category": "assets", "stage": "PTD", "status": "submitted", "owner_role": "loan-staff", "assigned_to": "nina", "created_at": "2026-11-29", "due_date": "2026-12-15", "cleared_at": None, "cleared_by": None, "description": "Verify bill of sale and cashier's check for $18,500 Subaru sale deposit."},
        {"condition_id": "CND-4174-01", "loan_id": "HL-26-4174", "category": "compliance", "stage": "PTD", "status": "open", "owner_role": "closing", "assigned_to": "tessa", "created_at": "2026-11-29", "due_date": "2026-12-14", "cleared_at": None, "cleared_by": None, "description": "Re-disclose Loan Estimate from 6.625% to locked 6.375% rate within 3 business days."},
        {"condition_id": "CND-4191-01", "loan_id": "HL-26-4191", "category": "collateral", "stage": "PTD", "status": "open", "owner_role": "loan-staff", "assigned_to": "nina", "created_at": "2026-12-03", "due_date": "2026-12-17", "cleared_at": None, "cleared_by": None, "description": "Obtain missing Comparable Sales Addendum Page 7 of 8 from Evergreen Collateral Services."},
        {"condition_id": "CND-4208-02", "loan_id": "HL-26-4208", "category": "closing", "stage": "PTF", "status": "submitted", "owner_role": "closing", "assigned_to": "tessa", "created_at": "2026-12-08", "due_date": "2026-12-14", "cleared_at": None, "cleared_by": None, "description": "Final verbal VOE within 10 business days of note date prior to wire release."},
    ]

    appraisals = [
        {"appraisal_id": "APR-701", "loan_id": "HL-26-4118", "amc_name": "Cascade Valuation AMC", "order_date": "2026-11-14", "received_date": "2026-11-21", "purchase_price_usd": 1120000.0, "appraised_value_usd": 1135000.0, "variance_pct": 1.34, "comp_count": 4, "second_appraisal_required": 0, "second_appraisal_status": "not-required", "reviewer_notes": "UCDP SSR 1.8; 4 closed comps within 0.6 mi."},
        {"appraisal_id": "APR-702", "loan_id": "HL-26-4159", "amc_name": "Summit Appraisal Network", "order_date": "2026-11-17", "received_date": "2026-11-26", "purchase_price_usd": 615000.0, "appraised_value_usd": 695000.0, "variance_pct": 13.01, "comp_count": 2, "second_appraisal_required": 1, "second_appraisal_status": "waived-error", "reviewer_notes": "Triggered BOTH >10% variance and <3 comps; wrongly waived using informal broker memo, now escalated to Evergreen AMC."},
        {"appraisal_id": "APR-703", "loan_id": "HL-26-4174", "amc_name": "Cascade Valuation AMC", "order_date": "2026-11-22", "received_date": "2026-12-02", "purchase_price_usd": 390000.0, "appraised_value_usd": 398000.0, "variance_pct": 2.05, "comp_count": 4, "second_appraisal_required": 0, "second_appraisal_status": "not-required", "reviewer_notes": "Skewed scan; value $398,000 confirmed manually."},
        {"appraisal_id": "APR-704", "loan_id": "HL-26-4191", "amc_name": "Evergreen Collateral Services", "order_date": "2026-11-21", "received_date": "2026-12-03", "purchase_price_usd": 540000.0, "appraised_value_usd": 545000.0, "variance_pct": 0.93, "comp_count": 3, "second_appraisal_required": 0, "second_appraisal_status": "not-required", "reviewer_notes": "Missing Page 7 of 8 Comparable Sales Addendum."},
    ]

    rate_locks = [
        {"lock_id": "LK-9001", "loan_id": "HL-26-4102", "locked_rate_pct": 6.25, "lock_days": 45, "lock_date": "2026-11-12", "expiration_date": "2026-12-27", "float_down_eligible": 1, "float_down_used": 0, "extension_count": 0, "status": "active", "desk_notes": "Standard 45-day lock"},
        {"lock_id": "LK-9002", "loan_id": "HL-26-4118", "locked_rate_pct": 6.50, "lock_days": 45, "lock_date": "2026-11-14", "expiration_date": "2026-12-29", "float_down_eligible": 0, "float_down_used": 0, "extension_count": 0, "status": "active", "desk_notes": "Jumbo 45-day lock"},
        {"lock_id": "LK-9003", "loan_id": "HL-26-4135", "locked_rate_pct": 6.125, "lock_days": 45, "lock_date": "2026-11-10", "expiration_date": "2026-12-25", "float_down_eligible": 1, "float_down_used": 0, "extension_count": 0, "status": "active", "desk_notes": "Refi 45-day lock"},
        {"lock_id": "LK-9004", "loan_id": "HL-26-4159", "locked_rate_pct": 6.375, "lock_days": 45, "lock_date": "2026-11-16", "expiration_date": "2026-12-31", "float_down_eligible": 0, "float_down_used": 0, "extension_count": 0, "status": "active", "desk_notes": "Hold for second appraisal"},
        {"lock_id": "LK-9005", "loan_id": "HL-26-4174", "locked_rate_pct": 6.375, "lock_days": 45, "lock_date": "2026-11-28", "expiration_date": "2027-01-12", "float_down_eligible": 0, "float_down_used": 0, "extension_count": 0, "status": "active", "desk_notes": "Confirmed before 5:00 PM PT cutoff; LE re-disclosure required"},
        {"lock_id": "LK-9006", "loan_id": "HL-26-4191", "locked_rate_pct": 5.875, "lock_days": 45, "lock_date": "2026-11-19", "expiration_date": "2027-01-03", "float_down_eligible": 0, "float_down_used": 0, "extension_count": 0, "status": "active", "desk_notes": "VA 45-day lock"},
        {"lock_id": "LK-9007", "loan_id": "HL-26-4208", "locked_rate_pct": 6.25, "lock_days": 45, "lock_date": "2026-11-06", "expiration_date": "2026-12-21", "float_down_eligible": 0, "float_down_used": 0, "extension_count": 0, "status": "active", "desk_notes": "Closing 2026-12-15"},
    ]

    qc_findings = [
        {"finding_id": "QC-2026-118", "loan_id": "HL-26-4223", "audit_month": "2026-11", "sample_reason": "manual-override", "severity": "critical", "category": "audit-trail", "field_name": "gross_pay", "expected_value": "confirmed_by + source_page recorded", "recorded_value": "NULL / email-only confirmation", "reported_to_ops_date": "2026-12-07", "status": "open", "finding_notes": "Manual override of Samantha Cho Oct pay stub ($4,615.38) lacks confirmed_by and source_page in HarborLOS (D-048)."},
    ]

    return {
        "borrowers": borrowers,
        "loans": loans,
        "documents": documents,
        "conditions": conditions,
        "appraisals": appraisals,
        "rate_locks": rate_locks,
        "qc_findings": qc_findings,
    }


def tables(rng: random.Random, ctx: Any) -> dict[str, list[dict[str, Any]]]:
    """Generate ~12,700 relational rows across 7 tables (or ~350 rows when small=True)."""
    as_of = _as_of_date(ctx)
    small = _is_small(ctx)
    n_extra = 40 if small else 1191

    data = _spotlight_rows()
    borrowers = data["borrowers"]
    loans = data["loans"]
    documents = data["documents"]
    conditions = data["conditions"]
    appraisals = data["appraisals"]
    rate_locks = data["rate_locks"]
    qc_findings = data["qc_findings"]

    statuses = [
        "intake", "processing", "underwriting", "conditional-approval",
        "clear-to-close", "closed", "declined", "withdrawn",
    ]
    status_weights = [8, 16, 18, 14, 10, 24, 7, 3]
    programs = ["conventional", "fha", "va", "jumbo"]
    prog_weights = [60, 20, 12, 8]
    purposes = ["purchase", "rate-term-refi", "cash-out-refi"]
    purpose_weights = [70, 18, 12]

    doc_seq = 5000
    cnd_seq = 5000
    apr_seq = 1000
    lk_seq = 10000
    qc_seq = 200

    for i in range(n_extra):
        num = 4300 + i
        brw_id = f"BRW-{num}"
        loan_id = f"HL-26-{num}"
        fn = rng.choice(FIRST_NAMES)
        ln = rng.choice(LAST_NAMES)
        full_name = f"{fn} {ln}"
        city, state, zip_pfx = rng.choice(CITIES)
        emp_type = rng.choices(["w2", "self-employed", "retired", "mixed"], weights=[72, 18, 5, 5])[0]
        employer = f"{ln} Consulting LLC" if emp_type == "self-employed" else rng.choice(EMPLOYERS)
        stated_inc = round(rng.uniform(68000, 265000), -2)
        mismatch = rng.random() < 0.08
        verified_inc = round(stated_inc * rng.uniform(0.78, 0.96), -2) if mismatch else stated_inc
        credit = int(rng.triangular(560, 815, 728))
        app_days = rng.randint(2, 150)
        app_date = _iso_days_ago(as_of, app_days)

        borrowers.append({
            "borrower_id": brw_id,
            "full_name": full_name,
            "email": f"{fn.lower()}.{ln.lower()}.{num}@example.com",
            "phone": f"({rng.choice(['503','206','303','208','916','775'])}) 555-01{rng.randint(0,99):02d}",
            "ssn_masked": f"***-**-{rng.randint(1000, 9999)}",
            "employment_type": emp_type,
            "employer_name": employer,
            "stated_annual_income_usd": stated_inc,
            "verified_annual_income_usd": verified_inc,
            "credit_score": credit,
            "state_code": state,
            "created_at": app_date,
        })

        prog = rng.choices(programs, weights=prog_weights)[0]
        purpose = rng.choices(purposes, weights=purpose_weights)[0]
        status = rng.choices(statuses, weights=status_weights)[0]
        price = round(rng.uniform(820000, 1650000), -3) if prog == "jumbo" else round(rng.uniform(280000, 790000), -3)
        ltv = 100.0 if prog == "va" else (96.5 if prog == "fha" else round(rng.uniform(65.0, 90.0), 1))
        loan_amt = round(price * (ltv / 100.0), -2)
        rate = round(rng.choice([5.75, 5.875, 6.0, 6.125, 6.25, 6.375, 6.5, 6.625, 6.75]), 3)
        dti = round(rng.triangular(24.0, 45.0, 38.5), 1)
        reserves = round(rng.uniform(1.0, 14.0), 1)
        senior_by = "devon" if (dti > 43.0 and rng.random() < 0.85) else None
        comp_factor = "6+ months verified liquid cash reserves" if senior_by else None
        target_close = (dt.date.fromisoformat(app_date) + dt.timedelta(days=38)).isoformat()
        closed_date = _iso_days_ago(as_of, rng.randint(1, min(app_days, 90))) if status == "closed" else None
        declined_date = _iso_days_ago(as_of, rng.randint(1, min(app_days, 45))) if status == "declined" else None
        fl_status = "not-required"
        aa_sent = None
        if status == "declined":
            if dti < 40.0:
                fl_status = rng.choices(["pending", "completed"], weights=[35, 65])[0]
                if fl_status == "completed":
                    aa_sent = (dt.date.fromisoformat(declined_date) + dt.timedelta(days=rng.randint(5, 22))).isoformat()
            else:
                aa_sent = (dt.date.fromisoformat(declined_date) + dt.timedelta(days=rng.randint(3, 18))).isoformat()

        proc_id = rng.choice(PROCESSORS)
        uw_id = rng.choice(UNDERWRITERS) if status != "intake" else None
        addr = f"{rng.randint(100, 8999)} {rng.choice(STREETS)}"

        loans.append({
            "loan_id": loan_id,
            "borrower_id": brw_id,
            "co_borrower_name": f"{rng.choice(FIRST_NAMES)} {ln}" if rng.random() < 0.35 else None,
            "loan_purpose": purpose,
            "program": prog,
            "occupancy": rng.choices(["primary", "second-home", "investment"], weights=[84, 9, 7])[0],
            "property_address": addr,
            "property_city": city,
            "property_state": state,
            "purchase_price_usd": price,
            "loan_amount_usd": loan_amt,
            "interest_rate_pct": rate,
            "term_years": rng.choices([30, 15, 20], weights=[82, 12, 6])[0],
            "dti_pct": dti,
            "ltv_pct": ltv,
            "reserves_months": reserves,
            "status": status,
            "processor_id": proc_id,
            "underwriter_id": uw_id,
            "senior_signoff_by": senior_by,
            "compensating_factor": comp_factor,
            "application_date": app_date,
            "target_closing_date": target_close,
            "closed_date": closed_date,
            "declined_date": declined_date,
            "adverse_action_sent_date": aa_sent,
            "fair_lending_review_status": fl_status,
        })

        # 4 documents per loan
        for dt_kind in rng.sample(DOC_TYPES, 4):
            doc_seq += 1
            ocr_req = 1 if dt_kind in ("pay_stub", "w2", "bank_statement", "lox", "borrower_id", "gift_letter") else 0
            conf = round(rng.uniform(0.68, 0.99) if ocr_req else rng.uniform(0.88, 0.99), 2)
            miss_pg = 1 if (dt_kind in ("bank_statement", "appraisal") and rng.random() < 0.04) else 0
            is_dup = 1 if rng.random() < 0.03 else 0
            override = 1 if (conf < 0.85 and status in ("closed", "clear-to-close") and rng.random() < 0.25) else 0
            if is_dup:
                rev_stat = "rejected"
                conf_by = None
            elif conf < 0.85 and not override:
                rev_stat = "needs-review"
                conf_by = None
            elif override:
                rev_stat = "confirmed"
                conf_by = None if rng.random() < 0.08 else proc_id
            else:
                rev_stat = "auto-accepted"
                conf_by = None
            documents.append({
                "doc_id": f"DOC-{doc_seq}",
                "loan_id": loan_id,
                "doc_type": dt_kind,
                "file_name": f"{loan_id.lower()}-{dt_kind}.pdf",
                "uploaded_at": app_date,
                "doc_date": _iso_days_ago(as_of, rng.randint(5, 58)),
                "page_count": rng.randint(1, 8),
                "missing_pages": miss_pg,
                "is_duplicate": is_dup,
                "ocr_required": ocr_req,
                "extraction_confidence": conf,
                "review_status": rev_stat,
                "confirmed_by": conf_by,
                "manual_override": override,
                "extracted_summary": f"Extracted {dt_kind} for {full_name} ({loan_id}); confidence {conf}.",
            })

        # 2 conditions per loan
        for _ in range(2):
            cnd_seq += 1
            cat = rng.choice(COND_CATEGORIES)
            c_stat = "cleared" if status in ("closed", "clear-to-close") else rng.choices(["open", "submitted", "cleared", "escalated"], weights=[38, 22, 32, 8])[0]
            due = (as_of + dt.timedelta(days=rng.randint(-5, 18))).isoformat()
            tmpl = rng.choice(COND_TEMPLATES[cat])
            desc = tmpl.format(amt=f"{rng.randint(4, 24) * 500:,}", due=due, rate=rate)
            conditions.append({
                "condition_id": f"CND-{cnd_seq}",
                "loan_id": loan_id,
                "category": cat,
                "stage": "PTF" if cat in ("closing", "title") else "PTD",
                "status": c_stat,
                "owner_role": "underwriting" if cat in ("income", "collateral") else "loan-staff",
                "assigned_to": uw_id or proc_id if cat in ("income", "collateral") else proc_id,
                "created_at": app_date,
                "due_date": due,
                "cleared_at": _iso_days_ago(as_of, rng.randint(1, 15)) if c_stat == "cleared" else None,
                "cleared_by": (uw_id or "omar") if c_stat == "cleared" else None,
                "description": desc,
            })

        # Appraisal (~92% of loans)
        if rng.random() < 0.92:
            apr_seq += 1
            trigger_high = rng.random() < 0.035
            var_pct = round(rng.uniform(10.5, 16.5), 2) if trigger_high else round(rng.uniform(-3.0, 6.5), 2)
            app_val = round(price * (1.0 + var_pct / 100.0), -2)
            comps = 2 if (rng.random() < 0.025) else rng.choice([3, 4, 5])
            sec_req = 1 if (var_pct > 10.0 or comps < 3) else 0
            sec_stat = "not-required" if not sec_req else rng.choices(["ordered", "received", "waived-error"], weights=[45, 45, 10])[0]
            appraisals.append({
                "appraisal_id": f"APR-{apr_seq}",
                "loan_id": loan_id,
                "amc_name": rng.choice(AMCS),
                "order_date": app_date,
                "received_date": (dt.date.fromisoformat(app_date) + dt.timedelta(days=rng.randint(5, 11))).isoformat(),
                "purchase_price_usd": price,
                "appraised_value_usd": app_val,
                "variance_pct": var_pct,
                "comp_count": comps,
                "second_appraisal_required": sec_req,
                "second_appraisal_status": sec_stat,
                "reviewer_notes": "Second appraisal triggered per Policy v2.0." if sec_req else "Standard UCDP pass.",
            })

        # Rate locks (~1.12 per loan)
        n_locks = 2 if rng.random() < 0.13 else 1
        for k in range(n_locks):
            lk_seq += 1
            lk_days = rng.choice([30, 45, 60])
            lk_date = (dt.date.fromisoformat(app_date) + dt.timedelta(days=rng.randint(1, 7))).isoformat()
            exp_date = (dt.date.fromisoformat(lk_date) + dt.timedelta(days=lk_days)).isoformat()
            lk_stat = "expired" if (k == 0 and n_locks == 2) else ("active" if exp_date >= as_of.isoformat() else "expired")
            rate_locks.append({
                "lock_id": f"LK-{lk_seq}",
                "loan_id": loan_id,
                "locked_rate_pct": rate,
                "lock_days": lk_days,
                "lock_date": lk_date,
                "expiration_date": exp_date,
                "float_down_eligible": 1 if rng.random() < 0.2 else 0,
                "float_down_used": 1 if rng.random() < 0.04 else 0,
                "extension_count": 1 if rng.random() < 0.1 else 0,
                "status": lk_stat,
                "desk_notes": f"Locked at {rate}% for {lk_days}d before 5:00 PM PT cutoff.",
            })

        # QC findings (~54% of closed loans or targeted sample)
        if status == "closed" or rng.random() < 0.35:
            qc_seq += 1
            sev = rng.choices(["critical", "major", "minor", "observation"], weights=[8, 22, 42, 28])[0]
            q_cat = rng.choice(["extraction", "income", "assets", "appraisal", "compliance", "trid", "audit-trail"])
            fld = rng.choice(["gross_pay", "interest_rate", "closing_balance", "appraised_value", "dti_pct", "doc_age_days"])
            qc_findings.append({
                "finding_id": f"QC-2026-{qc_seq}",
                "loan_id": loan_id,
                "audit_month": rng.choice(["2026-09", "2026-10", "2026-11", "2026-12"]),
                "sample_reason": rng.choices(["random-10pct", "manual-override", "targeted-dti", "targeted-appraisal"], weights=[55, 20, 15, 10])[0],
                "severity": sev,
                "category": q_cat,
                "field_name": fld,
                "expected_value": "Verified against source PDF",
                "recorded_value": "Variance flagged during post-closing audit",
                "reported_to_ops_date": _iso_days_ago(as_of, rng.randint(1, 28)),
                "status": rng.choices(["open", "remediated", "disputed"], weights=[30, 62, 8])[0],
                "finding_notes": f"{sev.title()} {q_cat} finding on {fld} for {loan_id} ({full_name}).",
            })

    return {
        "borrowers": borrowers,
        "loans": loans,
        "documents": documents,
        "conditions": conditions,
        "appraisals": appraisals,
        "rate_locks": rate_locks,
        "qc_findings": qc_findings,
    }


def threads(rng: random.Random, ctx: Any) -> list[dict[str, Any]]:
    """Generate 180 email threads + 36 chat threads (360 chat messages)."""
    as_of = _as_of_date(ctx)
    small = _is_small(ctx)
    n_emails = 12 if small else 180
    n_chats = 4 if small else 36
    msgs_per_chat = 4 if small else 10

    out: list[dict[str, Any]] = []

    email_topics = [
        ("Updated Pay Stub Uploaded", "Uploaded my latest biweekly pay stub to Harbor Portal. Gross pay is ${amt}. Please confirm it clears the 60-day freshness check."),
        ("PTD Condition Status Check", "Checking in on open PTD conditions for {loan_id}. Still waiting on the bank statement page check and employer VOE."),
        ("AMC Appraisal Status Update", "{amc} confirmed inspection completed for {loan_id}. Full URAR report with 4 comparable sales expected within 48 hours."),
        ("Rate Lock Expiration Reminder", "Active rate lock on {loan_id} ({rate}%) expires in 6 days at 5:00 PM PT. Confirm closing date or submit a Tier-3 extension request."),
        ("Closing Disclosure Acknowledgment", "Borrower acknowledged Closing Disclosure for {loan_id}. 3-business-day TRID waiting period clears on schedule."),
        ("OCR Low-Confidence Alert", "Atlas flagged {loan_id} W-2 Box 1 wages at confidence 0.79 (needs-review). Processor must verify against source scan and log page number."),
    ]

    for i in range(n_emails):
        loan_id = f"HL-26-{4300 + (i * 5) % 900}"
        subj_base, body_tmpl = rng.choice(email_topics)
        fn, ln = rng.choice(FIRST_NAMES), rng.choice(LAST_NAMES)
        ts = (dt.datetime.combine(as_of, dt.time(16, 0)) - dt.timedelta(days=rng.randint(1, 45), minutes=rng.randint(0, 360))).strftime("%Y-%m-%dT%H:%M:%SZ")
        body = body_tmpl.format(
            loan_id=loan_id,
            amt=f"{rng.randint(3200, 9800):,}.00",
            amc=rng.choice(AMCS),
            rate=rng.choice(["6.125", "6.25", "6.375", "6.50"]),
        )
        out.append({
            "id": f"gen-email-{i+1:04d}",
            "kind": "email",
            "subject": f"{loan_id} - {subj_base}",
            "defects": [],
            "messages": [
                {
                    "from": f"{fn.lower()}.{ln.lower()}@example.com",
                    "to": ["nina.castell@harborlending.example"],
                    "cc": ["omar.reyes@harborlending.example"] if i % 3 == 0 else [],
                    "at": ts,
                    "attachments": [],
                    "body": body,
                },
                {
                    "from": "nina.castell@harborlending.example",
                    "to": [f"{fn.lower()}.{ln.lower()}@example.com"],
                    "cc": [],
                    "at": ts,
                    "attachments": [],
                    "body": f"Received for {loan_id}. Logged in HarborLOS and routed to underwriting review.",
                },
            ],
        })

    channel_acls = {
        "#loan-ops": ["loan-staff", "operations"],
        "#underwriting-desk": ["underwriting"],
        "#closing-desk": ["loan-staff", "closing"],
        "#qc-findings": ["qc-audit"],
        "#compliance-desk": ["compliance"],
    }
    channels = list(channel_acls.keys())
    chat_speakers = ["nina", "omar", "iris", "felix", "devon", "tessa"]
    chat_lines = [
        "Scrubbed {loan_id}: two pay stubs and two months bank statements verified within 60 days.",
        "Atlas marked {loan_id} pay stub gross pay needs-review (confidence 0.81) — checking scan now.",
        "Confirmed {loan_id} DTI is {dti}%; within 43% standard limit.",
        "Reminder: never email appraisers directly — route ROV comps through {amc}.",
        "Wire callback completed via Title Registry for {loan_id}; cleared for funding.",
        "Duplicate PDF removed from {loan_id} document tree before UW submission.",
        "Logged QC audit trail (source doc, page, value, confidence, confirmed_by) on {loan_id}.",
        "Lock desk cutoff is 5:00 PM Pacific Time (America/Los_Angeles) sharp.",
    ]

    for c in range(n_chats):
        chan = channels[c % len(channels)]
        base_dt = dt.datetime.combine(as_of, dt.time(15, 0)) - dt.timedelta(days=rng.randint(1, 35))
        msgs = []
        for m in range(msgs_per_chat):
            loan_id = f"HL-26-{4300 + rng.randint(0, 899)}"
            ts = (base_dt + dt.timedelta(minutes=m * 7)).strftime("%Y-%m-%dT%H:%M:%SZ")
            msgs.append({
                "from": rng.choice(chat_speakers),
                "to": [],
                "cc": [],
                "at": ts,
                "attachments": [],
                "body": rng.choice(chat_lines).format(
                    loan_id=loan_id,
                    dti=round(rng.uniform(29.0, 42.8), 1),
                    amc=rng.choice(AMCS),
                ),
            })
        out.append({
            "id": f"gen-chat-{c+1:03d}",
            "kind": "chat",
            "channel": chan,
            "acl": channel_acls[chan],
            "defects": [],
            "messages": msgs,
        })

    return out


def records(rng: random.Random, ctx: Any) -> dict[str, list[dict[str, Any]]]:
    """Generate 1,800 loan condition / extraction review tickets with free text."""
    as_of = _as_of_date(ctx)
    small = _is_small(ctx)
    n_recs = 50 if small else 1800

    event_types = [
        "ocr-needs-review", "condition-opened", "condition-cleared",
        "doc-duplicate-flagged", "rate-lock-check", "appraisal-review",
        "qc-sample-note", "trid-disclosure-check",
    ]
    rows = []
    for i in range(n_recs):
        loan_id = f"HL-26-{4300 + (i % 1100)}"
        ev = rng.choice(event_types)
        cat = rng.choice(COND_CATEGORIES)
        due = (as_of + dt.timedelta(days=rng.randint(-10, 20))).isoformat()
        rate = rng.choice(["6.125", "6.25", "6.375", "6.50"])
        note = rng.choice(COND_TEMPLATES[cat]).format(amt=f"{rng.randint(3, 20) * 500:,}", due=due, rate=rate)
        rows.append({
            "ticket_id": f"EVT-{10000 + i}",
            "loan_id": loan_id,
            "event_type": ev,
            "category": cat,
            "actor": rng.choice(["nina", "omar", "iris", "felix", "devon", "tessa"]),
            "created_at": _iso_days_ago(as_of, rng.randint(0, 60)),
            "status": rng.choice(["open", "in-review", "resolved"]),
            "notes": note,
        })
    return {"loan_events": rows}


def logs(rng: random.Random, ctx: Any) -> list[dict[str, Any]]:
    """Generate 12,000 JSONL extraction-pipeline & HarborLOS telemetry log events."""
    as_of = _as_of_date(ctx)
    small = _is_small(ctx)
    n_logs = 200 if small else 12000

    services = ["atlas-ocr-worker", "atlas-extractor", "harborlos-webhook", "atlas-policy-gate"]
    out = []
    base_dt = dt.datetime.combine(as_of, dt.time(20, 0))
    for i in range(n_logs):
        ts = (base_dt - dt.timedelta(seconds=i * 180)).strftime("%Y-%m-%dT%H:%M:%SZ")
        svc = services[i % len(services)]
        loan_id = f"HL-26-{4102 + (i % 1150)}"
        doc_type = DOC_TYPES[i % len(DOC_TYPES)]
        conf = round(rng.uniform(0.71, 0.99), 2)
        status = "needs-review" if conf < 0.85 else "ok"
        out.append({
            "ts": ts,
            "trace_id": f"tr_{rng.getrandbits(48):012x}",
            "service": svc,
            "loan_id": loan_id,
            "doc_type": doc_type,
            "ocr_mode": "replay" if svc == "atlas-ocr-worker" else "none",
            "min_confidence": conf,
            "status": status,
            "latency_ms": rng.randint(18, 940),
            "tokens_in": rng.randint(240, 2800),
            "tokens_out": rng.randint(45, 320),
            "message": f"{svc} processed {doc_type} for {loan_id} ({status}, conf={conf})",
        })
    return out
