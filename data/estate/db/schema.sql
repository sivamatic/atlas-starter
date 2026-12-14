-- Meridian Systems IT estate. Postgres-compatible DDL that also loads in SQLite.
-- No SERIAL, BOOLEAN, ARRAY or JSON types. Booleans are INTEGER 0/1.
-- Foreign keys are declared. Insert parents before children (see gen.tables key order).

CREATE TABLE staff (
    staff_id TEXT PRIMARY KEY,
    display_name TEXT NOT NULL,
    email TEXT NOT NULL,
    role TEXT NOT NULL,
    site TEXT NOT NULL,
    department TEXT NOT NULL,
    manager_id TEXT,
    active INTEGER NOT NULL,
    start_date TEXT NOT NULL,
    phone TEXT NOT NULL
);

CREATE TABLE staff_group (
    staff_id TEXT NOT NULL,
    group_name TEXT NOT NULL,
    PRIMARY KEY (staff_id, group_name),
    FOREIGN KEY (staff_id) REFERENCES staff (staff_id)
);

CREATE TABLE asset (
    asset_tag TEXT PRIMARY KEY,
    kind TEXT NOT NULL,
    model TEXT NOT NULL,
    serial TEXT NOT NULL,
    site TEXT NOT NULL,
    floor TEXT,
    assigned_to TEXT,
    status TEXT NOT NULL,
    purchase_date TEXT,
    warranty_end TEXT,
    cost_usd REAL,
    notes TEXT,
    FOREIGN KEY (assigned_to) REFERENCES staff (staff_id)
);

CREATE TABLE software_licence (
    licence_id TEXT PRIMARY KEY,
    product TEXT NOT NULL,
    vendor TEXT NOT NULL,
    seats_owned INTEGER NOT NULL,
    seats_used INTEGER NOT NULL,
    cost_usd REAL NOT NULL,
    renewal_date TEXT NOT NULL,
    owner_group TEXT NOT NULL
);

CREATE TABLE ticket (
    ticket_id TEXT PRIMARY KEY,
    kind TEXT NOT NULL,
    opened_at TEXT NOT NULL,
    closed_at TEXT,
    requester_id TEXT NOT NULL,
    assignee_id TEXT,
    priority TEXT NOT NULL,
    status TEXT NOT NULL,
    category TEXT NOT NULL,
    ci TEXT,
    summary TEXT NOT NULL,
    description TEXT NOT NULL,
    channel TEXT NOT NULL,
    FOREIGN KEY (requester_id) REFERENCES staff (staff_id),
    FOREIGN KEY (assignee_id) REFERENCES staff (staff_id)
);

CREATE TABLE ticket_comment (
    comment_id INTEGER PRIMARY KEY,
    ticket_id TEXT NOT NULL,
    at TEXT NOT NULL,
    author_id TEXT NOT NULL,
    body TEXT NOT NULL,
    public_flag INTEGER NOT NULL,
    FOREIGN KEY (ticket_id) REFERENCES ticket (ticket_id)
);

CREATE TABLE change_request (
    change_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    opened_at TEXT NOT NULL,
    window_start TEXT,
    window_end TEXT,
    status TEXT NOT NULL,
    risk TEXT NOT NULL,
    implementer_id TEXT,
    related_ticket TEXT,
    summary TEXT NOT NULL,
    FOREIGN KEY (implementer_id) REFERENCES staff (staff_id)
);

CREATE TABLE sla_event (
    event_id INTEGER PRIMARY KEY,
    ticket_id TEXT NOT NULL,
    metric TEXT NOT NULL,
    target_at TEXT NOT NULL,
    met_at TEXT,
    breached INTEGER NOT NULL,
    FOREIGN KEY (ticket_id) REFERENCES ticket (ticket_id)
);

CREATE TABLE kb_feedback (
    feedback_id INTEGER PRIMARY KEY,
    article_id TEXT NOT NULL,
    at TEXT NOT NULL,
    staff_id TEXT,
    helpful INTEGER NOT NULL,
    comment TEXT,
    FOREIGN KEY (staff_id) REFERENCES staff (staff_id)
);

CREATE VIEW v_open_tickets AS
SELECT ticket_id, kind, opened_at, requester_id, assignee_id, priority, status,
       category, ci, summary, channel
FROM ticket
WHERE status IN ('new', 'open', 'pending');

CREATE VIEW v_sla_breach AS
SELECT event_id, ticket_id, metric, target_at, met_at
FROM sla_event
WHERE breached = 1
  AND (met_at IS NULL OR met_at > target_at);

CREATE VIEW v_asset_owner AS
SELECT a.asset_tag, a.kind, a.model, a.site, a.floor, a.status, a.serial, a.notes,
       s.staff_id, s.display_name, s.email
FROM asset a
LEFT JOIN staff s ON s.staff_id = a.assigned_to;
