-- Postgres-compatible DDL. The engine also loads it into SQLite (raw/db/mini.sqlite).
CREATE TABLE staff (
    person_id VARCHAR(16) PRIMARY KEY,
    name      VARCHAR(64) NOT NULL,
    email     VARCHAR(64) NOT NULL,
    site      VARCHAR(32) NOT NULL
);

CREATE TABLE tickets (
    ticket_id   VARCHAR(16) PRIMARY KEY,
    opened_at   TIMESTAMP NOT NULL,
    requester   VARCHAR(32) NOT NULL,
    category    VARCHAR(16) NOT NULL,
    status      VARCHAR(16) NOT NULL,
    incident_id VARCHAR(16)
);
