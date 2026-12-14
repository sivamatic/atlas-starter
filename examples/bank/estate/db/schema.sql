-- Corvane Bank core banking, advice, KYC and complaints schema
-- Compatible with both PostgreSQL and SQLite (uses standard SQL types).

CREATE TABLE IF NOT EXISTS products (
    product_id      TEXT PRIMARY KEY,
    product_code    TEXT NOT NULL UNIQUE,
    name            TEXT NOT NULL,
    category        TEXT NOT NULL,          -- deposit | current | investment | lending | card
    region          TEXT NOT NULL,          -- EU | APAC | ALL
    currency        TEXT NOT NULL,          -- EUR | SGD | USD | GBP
    min_amount      REAL NOT NULL,
    max_amount      REAL,
    headline_rate   REAL,                   -- annual percentage rate (e.g. 3.65)
    early_penalty_days INTEGER DEFAULT 0,
    requires_suitability INTEGER NOT NULL DEFAULT 0,  -- 0=no, 1=yes
    status          TEXT NOT NULL DEFAULT 'active',   -- active | legacy | closed
    effective_date  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS customers (
    customer_id     TEXT PRIMARY KEY,
    full_name       TEXT NOT NULL,
    segment         TEXT NOT NULL,          -- retail | affluent | private_banking | sme
    region          TEXT NOT NULL,          -- EU | APAC
    country_code    TEXT NOT NULL,          -- LU | DE | FR | NL | SG | JP | HK | AU
    assigned_advisor TEXT NOT NULL,         -- elena | kenji | ruth | ...
    risk_profile    TEXT NOT NULL,          -- conservative | balanced | growth | aggressive | unassessed
    rpq_completed_at TEXT,                  -- YYYY-MM-DD (valid 24 months)
    kyc_risk_rating TEXT NOT NULL,          -- low | medium | high
    kyc_status      TEXT NOT NULL,          -- verified | due_soon | overdue | blocked
    vulnerable_flag INTEGER NOT NULL DEFAULT 0,       -- 0=no, 1=yes
    vulnerability_reason TEXT,
    email           TEXT NOT NULL,
    phone           TEXT NOT NULL,
    created_at      TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS accounts (
    account_id      TEXT PRIMARY KEY,
    customer_id     TEXT NOT NULL REFERENCES customers(customer_id),
    product_id      TEXT NOT NULL REFERENCES products(product_id),
    account_number  TEXT NOT NULL UNIQUE,
    currency        TEXT NOT NULL,
    balance         REAL NOT NULL,
    interest_rate   REAL,
    opened_at       TEXT NOT NULL,
    maturity_date   TEXT,                   -- non-null for Fixed Saver / Business Deposit
    status          TEXT NOT NULL           -- active | dormant | frozen | closed
);

CREATE TABLE IF NOT EXISTS transactions (
    tx_id           TEXT PRIMARY KEY,
    account_id      TEXT NOT NULL REFERENCES accounts(account_id),
    tx_date         TEXT NOT NULL,
    tx_type         TEXT NOT NULL,          -- deposit | withdrawal | wire_in | wire_out | fee | interest | card_purchase
    amount          REAL NOT NULL,
    currency        TEXT NOT NULL,
    counterparty    TEXT NOT NULL,
    channel         TEXT NOT NULL,          -- online | branch | sepa | swift | atm | advisor
    status          TEXT NOT NULL           -- posted | pending | reversed | flagged
);

CREATE TABLE IF NOT EXISTS complaints (
    complaint_id    TEXT PRIMARY KEY,
    customer_id     TEXT NOT NULL REFERENCES customers(customer_id),
    account_id      TEXT REFERENCES accounts(account_id),
    logged_by       TEXT NOT NULL,
    owner_team      TEXT NOT NULL,          -- client-care | retail-eu | retail-apac | private-banking | compliance
    channel         TEXT NOT NULL,          -- email | phone | letter | branch | chat
    category        TEXT NOT NULL,          -- early_withdrawal_penalty | fee_dispute | suitability | wire_delay | kyc_block | service_quality | vulnerable_handling
    severity        TEXT NOT NULL,          -- low | medium | high | regulatory
    received_at     TEXT NOT NULL,          -- YYYY-MM-DD
    ack_due_at      TEXT NOT NULL,          -- +2 business days
    ack_sent_at     TEXT,
    final_due_at    TEXT NOT NULL,          -- +8 weeks
    final_sent_at   TEXT,
    status          TEXT NOT NULL,          -- open | acknowledged | investigating | escalated | resolved | closed
    upheld          INTEGER,                -- NULL if open, 0=not upheld, 1=upheld
    redress_eur     REAL DEFAULT 0.0,
    summary         TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS kyc_reviews (
    review_id       TEXT PRIMARY KEY,
    customer_id     TEXT NOT NULL REFERENCES customers(customer_id),
    review_type     TEXT NOT NULL,          -- onboarding | periodic_1y | periodic_3y | periodic_5y | edd_trigger | pep_alert
    risk_rating     TEXT NOT NULL,          -- low | medium | high
    assigned_to     TEXT NOT NULL,
    due_date        TEXT NOT NULL,
    completed_at    TEXT,
    status          TEXT NOT NULL,          -- pending | in_progress | awaiting_docs | escalated | approved | blocked
    missing_docs    TEXT,
    notes           TEXT
);

CREATE TABLE IF NOT EXISTS advice_records (
    advice_id       TEXT PRIMARY KEY,
    customer_id     TEXT NOT NULL REFERENCES customers(customer_id),
    advisor_id      TEXT NOT NULL,
    meeting_date    TEXT NOT NULL,
    product_id      TEXT NOT NULL REFERENCES products(product_id),
    recommendation  TEXT NOT NULL,          -- buy | switch | hold | paused_vulnerable | declined_unsuitable
    amount_eur      REAL NOT NULL,
    suitability_done INTEGER NOT NULL,      -- 0=no, 1=yes
    rpq_valid       INTEGER NOT NULL,       -- 0=expired/missing, 1=valid
    vulnerable_paused INTEGER NOT NULL DEFAULT 0,
    call_recording_id TEXT,
    notes           TEXT
);

CREATE TABLE IF NOT EXISTS fee_waivers (
    waiver_id       TEXT PRIMARY KEY,
    customer_id     TEXT NOT NULL REFERENCES customers(customer_id),
    account_id      TEXT REFERENCES accounts(account_id),
    requested_by    TEXT NOT NULL,
    approved_by     TEXT,
    waiver_type     TEXT NOT NULL,          -- pb_amf_discount | early_penalty_waiver | wire_fee_refund | overdraft_refund
    discount_bps    INTEGER,                -- basis points for PB AMF discounts (e.g. 15 = 0.15%)
    amount_eur      REAL NOT NULL,
    status          TEXT NOT NULL,          -- pending | approved | rejected
    requested_at    TEXT NOT NULL,
    reason          TEXT NOT NULL
);

-- Indexes for common read-only lookups
CREATE INDEX IF NOT EXISTS idx_accounts_customer ON accounts(customer_id);
CREATE INDEX IF NOT EXISTS idx_transactions_account ON transactions(account_id);
CREATE INDEX IF NOT EXISTS idx_complaints_status ON complaints(status);
CREATE INDEX IF NOT EXISTS idx_complaints_customer ON complaints(customer_id);
CREATE INDEX IF NOT EXISTS idx_kyc_status ON kyc_reviews(status, due_date);
CREATE INDEX IF NOT EXISTS idx_advice_customer ON advice_records(customer_id);

-- Read-only views for the agent's semantic query layer
CREATE VIEW IF NOT EXISTS v_open_complaints AS
SELECT
    c.complaint_id,
    c.customer_id,
    cu.full_name AS customer_name,
    cu.region,
    cu.segment,
    cu.vulnerable_flag,
    c.category,
    c.severity,
    c.received_at,
    c.ack_due_at,
    c.ack_sent_at,
    c.final_due_at,
    c.status,
    c.owner_team,
    c.summary
FROM complaints c
JOIN customers cu ON cu.customer_id = c.customer_id
WHERE c.status NOT IN ('resolved', 'closed');

CREATE VIEW IF NOT EXISTS v_overdue_kyc AS
SELECT
    k.review_id,
    k.customer_id,
    cu.full_name AS customer_name,
    cu.segment,
    cu.region,
    k.review_type,
    k.risk_rating,
    k.assigned_to,
    k.due_date,
    k.status,
    k.missing_docs
FROM kyc_reviews k
JOIN customers cu ON cu.customer_id = k.customer_id
WHERE k.status IN ('pending', 'in_progress', 'awaiting_docs', 'escalated')
  AND k.due_date < '2026-11-03';

CREATE VIEW IF NOT EXISTS v_vulnerable_customers AS
SELECT
    customer_id,
    full_name,
    segment,
    region,
    assigned_advisor,
    risk_profile,
    rpq_completed_at,
    vulnerability_reason
FROM customers
WHERE vulnerable_flag = 1;

CREATE VIEW IF NOT EXISTS v_fixed_saver_maturities AS
SELECT
    a.account_id,
    a.account_number,
    a.customer_id,
    cu.full_name AS customer_name,
    cu.region,
    cu.assigned_advisor,
    a.balance,
    a.currency,
    a.interest_rate,
    a.opened_at,
    a.maturity_date
FROM accounts a
JOIN customers cu ON cu.customer_id = a.customer_id
JOIN products p ON p.product_id = a.product_id
WHERE p.product_code = 'FIX-12M'
  AND a.status = 'active';

CREATE VIEW IF NOT EXISTS v_advisor_workload AS
SELECT
    cu.assigned_advisor AS advisor_id,
    COUNT(DISTINCT cu.customer_id) AS customer_count,
    SUM(CASE WHEN cu.vulnerable_flag = 1 THEN 1 ELSE 0 END) AS vulnerable_count,
    SUM(CASE WHEN cu.kyc_status = 'overdue' THEN 1 ELSE 0 END) AS overdue_kyc_count
FROM customers cu
GROUP BY cu.assigned_advisor;
