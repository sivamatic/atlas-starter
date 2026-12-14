-- Postgres-compatible DDL. The engine also loads it into SQLite (raw/db/sample.sqlite).
CREATE TABLE gateways (
    gateway      VARCHAR(32) PRIMARY KEY,
    region       VARCHAR(32) NOT NULL,
    firmware     VARCHAR(16) NOT NULL,
    max_sessions INTEGER NOT NULL
);

CREATE TABLE tickets (
    ticket_id   VARCHAR(16) PRIMARY KEY,
    opened_at   TIMESTAMP NOT NULL,
    requester   VARCHAR(32) NOT NULL,
    category    VARCHAR(16) NOT NULL,
    priority    VARCHAR(4) NOT NULL,
    status      VARCHAR(16) NOT NULL,
    incident_id VARCHAR(16)
);

-- Read-only view the agent may query.
CREATE VIEW v_open_tickets AS
SELECT ticket_id, opened_at, requester, category, priority, status
FROM tickets
WHERE status IN ('open', 'in_progress', 'waiting_user');
