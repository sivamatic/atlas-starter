-- Larchmere Community Clinic synthetic operational database
-- Compatible with both PostgreSQL and SQLite.
-- All patient identifiers are synthetic (MRN prefix SYN-, phones 206-555-01xx, emails @*.example).

CREATE TABLE staff (
    staff_id TEXT PRIMARY KEY,
    username TEXT NOT NULL UNIQUE,
    full_name TEXT NOT NULL,
    role TEXT NOT NULL,
    department TEXT NOT NULL,
    site TEXT NOT NULL,
    acl_group TEXT NOT NULL,
    active INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE patients (
    mrn TEXT PRIMARY KEY,
    full_name TEXT NOT NULL,
    dob TEXT NOT NULL,
    phone TEXT NOT NULL,
    email TEXT NOT NULL,
    primary_site TEXT NOT NULL,
    payer_name TEXT NOT NULL,
    member_id TEXT NOT NULL,
    preferred_language TEXT NOT NULL DEFAULT 'English',
    needs_interpreter INTEGER NOT NULL DEFAULT 0,
    portal_enrolled INTEGER NOT NULL DEFAULT 1,
    active INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE appointments (
    appointment_id TEXT PRIMARY KEY,
    mrn TEXT NOT NULL REFERENCES patients(mrn),
    provider_id TEXT NOT NULL REFERENCES staff(staff_id),
    site TEXT NOT NULL,
    appointment_type TEXT NOT NULL,
    scheduled_at TEXT NOT NULL,
    duration_minutes INTEGER NOT NULL,
    interpreter_booked INTEGER NOT NULL DEFAULT 0,
    status TEXT NOT NULL,
    no_show_marked_at TEXT
);

CREATE TABLE encounters (
    encounter_id TEXT PRIMARY KEY,
    mrn TEXT NOT NULL REFERENCES patients(mrn),
    provider_id TEXT NOT NULL REFERENCES staff(staff_id),
    site TEXT NOT NULL,
    encounter_date TEXT NOT NULL,
    encounter_type TEXT NOT NULL,
    primary_icd10 TEXT NOT NULL,
    primary_cpt TEXT NOT NULL,
    status TEXT NOT NULL,
    note_signed_at TEXT
);

CREATE TABLE orders (
    order_id TEXT PRIMARY KEY,
    encounter_id TEXT NOT NULL REFERENCES encounters(encounter_id),
    mrn TEXT NOT NULL REFERENCES patients(mrn),
    ordering_provider_id TEXT NOT NULL REFERENCES staff(staff_id),
    order_type TEXT NOT NULL,
    code TEXT NOT NULL,
    description TEXT NOT NULL,
    ordered_at TEXT NOT NULL,
    status TEXT NOT NULL,
    result_flag TEXT,
    released_to_portal_at TEXT
);

CREATE TABLE prior_auth_requests (
    pa_id TEXT PRIMARY KEY,
    mrn TEXT NOT NULL REFERENCES patients(mrn),
    order_id TEXT REFERENCES orders(order_id),
    payer_name TEXT NOT NULL,
    cpt_code TEXT NOT NULL,
    icd10_code TEXT NOT NULL,
    service_category TEXT NOT NULL,
    urgency TEXT NOT NULL,
    submitted_at TEXT NOT NULL,
    decision_due_at TEXT NOT NULL,
    status TEXT NOT NULL,
    denial_reason_code TEXT,
    assigned_staff_id TEXT REFERENCES staff(staff_id)
);

CREATE TABLE referrals (
    referral_id TEXT PRIMARY KEY,
    mrn TEXT NOT NULL REFERENCES patients(mrn),
    referring_provider_id TEXT NOT NULL REFERENCES staff(staff_id),
    specialty TEXT NOT NULL,
    external_clinic TEXT NOT NULL,
    urgency TEXT NOT NULL,
    created_at TEXT NOT NULL,
    status TEXT NOT NULL,
    intake_channel TEXT NOT NULL,
    scheduled_date TEXT
);

CREATE TABLE claims (
    claim_id TEXT PRIMARY KEY,
    encounter_id TEXT NOT NULL REFERENCES encounters(encounter_id),
    mrn TEXT NOT NULL REFERENCES patients(mrn),
    payer_name TEXT NOT NULL,
    cpt_code TEXT NOT NULL,
    billed_amount_cents INTEGER NOT NULL,
    allowed_amount_cents INTEGER,
    submitted_at TEXT NOT NULL,
    status TEXT NOT NULL,
    denial_reason_code TEXT,
    resubmitted_at TEXT
);

CREATE INDEX idx_appointments_site_status ON appointments(site, status);
CREATE INDEX idx_encounters_date ON encounters(encounter_date);
CREATE INDEX idx_orders_type_status ON orders(order_type, status);
CREATE INDEX idx_pa_status_payer ON prior_auth_requests(status, payer_name);
CREATE INDEX idx_referrals_specialty_status ON referrals(specialty, status);
CREATE INDEX idx_claims_status_payer ON claims(status, payer_name);

-- Read-only operational views for named parameterised queries (no patient names or DOBs exposed)

CREATE VIEW v_open_prior_auths AS
SELECT
    pa.pa_id,
    pa.payer_name,
    pa.cpt_code,
    pa.service_category,
    pa.urgency,
    pa.submitted_at,
    pa.decision_due_at,
    pa.status,
    s.full_name AS assigned_coordinator
FROM prior_auth_requests pa
LEFT JOIN staff s ON s.staff_id = pa.assigned_staff_id
WHERE pa.status IN ('pending', 'in_review', 'more_info_requested');

CREATE VIEW v_pending_referrals AS
SELECT
    r.referral_id,
    r.specialty,
    r.external_clinic,
    r.urgency,
    r.intake_channel,
    r.created_at,
    r.status,
    s.full_name AS referring_provider
FROM referrals r
JOIN staff s ON s.staff_id = r.referring_provider_id
WHERE r.status IN ('new', 'pending_auth', 'awaiting_records');

CREATE VIEW v_denied_claims AS
SELECT
    c.claim_id,
    c.payer_name,
    c.cpt_code,
    c.billed_amount_cents,
    c.submitted_at,
    c.denial_reason_code,
    c.resubmitted_at,
    e.encounter_date,
    e.site
FROM claims c
JOIN encounters e ON e.encounter_id = c.encounter_id
WHERE c.status = 'denied';

CREATE VIEW v_clinic_daily_volume AS
SELECT
    e.encounter_date,
    e.site,
    COUNT(*) AS encounter_count,
    SUM(CASE WHEN e.encounter_type = 'new_patient' THEN 1 ELSE 0 END) AS new_patient_count,
    SUM(CASE WHEN e.encounter_type = 'telehealth' THEN 1 ELSE 0 END) AS telehealth_count
FROM encounters e
GROUP BY e.encounter_date, e.site;

CREATE VIEW v_provider_schedule_summary AS
SELECT
    s.staff_id,
    s.full_name AS provider_name,
    s.site,
    COUNT(*) AS total_appointments,
    SUM(CASE WHEN a.status = 'completed' THEN 1 ELSE 0 END) AS completed_count,
    SUM(CASE WHEN a.status = 'no_show' THEN 1 ELSE 0 END) AS no_show_count,
    SUM(CASE WHEN a.interpreter_booked = 1 THEN 1 ELSE 0 END) AS interpreter_appointments
FROM appointments a
JOIN staff s ON s.staff_id = a.provider_id
GROUP BY s.staff_id, s.full_name, s.site;
