-- Harbor Lending Loan Origination & Document QC Database
-- Compatible with SQLite and PostgreSQL (standard SQL types only).

CREATE TABLE borrowers (
    borrower_id TEXT PRIMARY KEY,
    full_name TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL,
    ssn_masked TEXT NOT NULL,
    employment_type TEXT NOT NULL,       -- w2 | self-employed | retired | mixed
    employer_name TEXT NOT NULL,
    stated_annual_income_usd NUMERIC NOT NULL,
    verified_annual_income_usd NUMERIC,
    credit_score INTEGER NOT NULL,
    state_code TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE TABLE loans (
    loan_id TEXT PRIMARY KEY,
    borrower_id TEXT NOT NULL REFERENCES borrowers(borrower_id),
    co_borrower_name TEXT,
    loan_purpose TEXT NOT NULL,          -- purchase | rate-term-refi | cash-out-refi
    program TEXT NOT NULL,               -- conventional | fha | va | jumbo
    occupancy TEXT NOT NULL,             -- primary | second-home | investment
    property_address TEXT NOT NULL,
    property_city TEXT NOT NULL,
    property_state TEXT NOT NULL,
    purchase_price_usd NUMERIC NOT NULL,
    loan_amount_usd NUMERIC NOT NULL,
    interest_rate_pct NUMERIC NOT NULL,
    term_years INTEGER NOT NULL,
    dti_pct NUMERIC NOT NULL,
    ltv_pct NUMERIC NOT NULL,
    reserves_months NUMERIC NOT NULL,
    status TEXT NOT NULL,                -- intake | processing | underwriting | conditional-approval | clear-to-close | closed | declined | withdrawn
    processor_id TEXT NOT NULL,
    underwriter_id TEXT,
    senior_signoff_by TEXT,
    compensating_factor TEXT,
    application_date TEXT NOT NULL,
    target_closing_date TEXT NOT NULL,
    closed_date TEXT,
    declined_date TEXT,
    adverse_action_sent_date TEXT,
    fair_lending_review_status TEXT NOT NULL -- not-required | pending | completed
);

CREATE TABLE documents (
    doc_id TEXT PRIMARY KEY,
    loan_id TEXT NOT NULL REFERENCES loans(loan_id),
    doc_type TEXT NOT NULL,              -- loan_estimate | closing_disclosure | pay_stub | w2 | bank_statement | appraisal | purchase_agreement | lox | voe | tax_return | borrower_id | gift_letter
    file_name TEXT NOT NULL,
    uploaded_at TEXT NOT NULL,
    doc_date TEXT NOT NULL,
    page_count INTEGER NOT NULL,
    missing_pages INTEGER NOT NULL DEFAULT 0,
    is_duplicate INTEGER NOT NULL DEFAULT 0,
    ocr_required INTEGER NOT NULL DEFAULT 0,
    extraction_confidence NUMERIC NOT NULL,
    review_status TEXT NOT NULL,         -- auto-accepted | needs-review | confirmed | rejected
    confirmed_by TEXT,
    manual_override INTEGER NOT NULL DEFAULT 0,
    extracted_summary TEXT NOT NULL
);

CREATE TABLE conditions (
    condition_id TEXT PRIMARY KEY,
    loan_id TEXT NOT NULL REFERENCES loans(loan_id),
    category TEXT NOT NULL,              -- income | assets | credit | collateral | compliance | title | closing
    stage TEXT NOT NULL,                 -- PTD | PTF | PTM
    status TEXT NOT NULL,                -- open | submitted | cleared | waived | escalated
    owner_role TEXT NOT NULL,
    assigned_to TEXT NOT NULL,
    created_at TEXT NOT NULL,
    due_date TEXT NOT NULL,
    cleared_at TEXT,
    cleared_by TEXT,
    description TEXT NOT NULL
);

CREATE TABLE appraisals (
    appraisal_id TEXT PRIMARY KEY,
    loan_id TEXT NOT NULL REFERENCES loans(loan_id),
    amc_name TEXT NOT NULL,
    order_date TEXT NOT NULL,
    received_date TEXT,
    purchase_price_usd NUMERIC NOT NULL,
    appraised_value_usd NUMERIC NOT NULL,
    variance_pct NUMERIC NOT NULL,
    comp_count INTEGER NOT NULL,
    second_appraisal_required INTEGER NOT NULL DEFAULT 0,
    second_appraisal_status TEXT NOT NULL, -- not-required | ordered | received | waived-error
    reviewer_notes TEXT NOT NULL
);

CREATE TABLE rate_locks (
    lock_id TEXT PRIMARY KEY,
    loan_id TEXT NOT NULL REFERENCES loans(loan_id),
    locked_rate_pct NUMERIC NOT NULL,
    lock_days INTEGER NOT NULL,
    lock_date TEXT NOT NULL,
    expiration_date TEXT NOT NULL,
    float_down_eligible INTEGER NOT NULL DEFAULT 0,
    float_down_used INTEGER NOT NULL DEFAULT 0,
    extension_count INTEGER NOT NULL DEFAULT 0,
    status TEXT NOT NULL,                -- active | expired | extended | relocked | cancelled
    desk_notes TEXT NOT NULL
);

CREATE TABLE qc_findings (
    finding_id TEXT PRIMARY KEY,
    loan_id TEXT NOT NULL REFERENCES loans(loan_id),
    audit_month TEXT NOT NULL,
    sample_reason TEXT NOT NULL,         -- random-10pct | manual-override | targeted-dti | targeted-appraisal
    severity TEXT NOT NULL,              -- critical | major | minor | observation
    category TEXT NOT NULL,              -- extraction | income | assets | appraisal | compliance | trid | audit-trail
    field_name TEXT NOT NULL,
    expected_value TEXT NOT NULL,
    recorded_value TEXT NOT NULL,
    reported_to_ops_date TEXT,
    status TEXT NOT NULL,                -- open | remediated | disputed
    finding_notes TEXT NOT NULL
);

CREATE INDEX idx_loans_status ON loans(status);
CREATE INDEX idx_loans_processor ON loans(processor_id);
CREATE INDEX idx_documents_loan ON documents(loan_id);
CREATE INDEX idx_documents_review ON documents(review_status);
CREATE INDEX idx_conditions_loan ON conditions(loan_id);
CREATE INDEX idx_conditions_status ON conditions(status);
CREATE INDEX idx_appraisals_loan ON appraisals(loan_id);
CREATE INDEX idx_rate_locks_exp ON rate_locks(expiration_date);
CREATE INDEX idx_qc_findings_month ON qc_findings(audit_month);

-- Read-only views for agent queries

CREATE VIEW v_open_conditions AS
SELECT
    c.condition_id,
    c.loan_id,
    b.full_name AS borrower_name,
    l.status AS loan_status,
    c.category,
    c.stage,
    c.status AS condition_status,
    c.assigned_to,
    c.due_date,
    c.description
FROM conditions c
JOIN loans l ON l.loan_id = c.loan_id
JOIN borrowers b ON b.borrower_id = l.borrower_id
WHERE c.status IN ('open', 'submitted', 'escalated');

CREATE VIEW v_low_confidence_docs AS
SELECT
    d.doc_id,
    d.loan_id,
    b.full_name AS borrower_name,
    d.doc_type,
    d.file_name,
    d.extraction_confidence,
    d.review_status,
    d.missing_pages,
    d.is_duplicate,
    d.extracted_summary
FROM documents d
JOIN loans l ON l.loan_id = d.loan_id
JOIN borrowers b ON b.borrower_id = l.borrower_id
WHERE d.extraction_confidence < 0.85 OR d.review_status = 'needs-review';

CREATE VIEW v_second_appraisal_triggers AS
SELECT
    a.appraisal_id,
    a.loan_id,
    b.full_name AS borrower_name,
    a.amc_name,
    a.purchase_price_usd,
    a.appraised_value_usd,
    a.variance_pct,
    a.comp_count,
    a.second_appraisal_required,
    a.second_appraisal_status
FROM appraisals a
JOIN loans l ON l.loan_id = a.loan_id
JOIN borrowers b ON b.borrower_id = l.borrower_id
WHERE a.variance_pct > 10.0 OR a.comp_count < 3;

CREATE VIEW v_dti_exception_loans AS
SELECT
    l.loan_id,
    b.full_name AS borrower_name,
    l.program,
    l.loan_amount_usd,
    l.dti_pct,
    l.reserves_months,
    l.senior_signoff_by,
    l.compensating_factor,
    l.status
FROM loans l
JOIN borrowers b ON b.borrower_id = l.borrower_id
WHERE l.dti_pct > 43.0;

CREATE VIEW v_qc_override_loans AS
SELECT DISTINCT
    l.loan_id,
    b.full_name AS borrower_name,
    l.status,
    l.closed_date,
    d.doc_id,
    d.doc_type,
    d.confirmed_by,
    d.extraction_confidence
FROM loans l
JOIN borrowers b ON b.borrower_id = l.borrower_id
JOIN documents d ON d.loan_id = l.loan_id
WHERE d.manual_override = 1;

CREATE VIEW v_fair_lending_declines AS
SELECT
    l.loan_id,
    b.full_name AS borrower_name,
    l.program,
    l.dti_pct,
    l.declined_date,
    l.adverse_action_sent_date,
    l.fair_lending_review_status
FROM loans l
JOIN borrowers b ON b.borrower_id = l.borrower_id
WHERE l.status = 'declined' AND l.dti_pct < 40.0;
