--
-- PostgreSQL database dump
--

-- Dumped from database version 16.4
-- Dumped by pg_dump version 16.4

SET statement_timeout = 0;
SET lock_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET client_min_messages = warning;

--
-- Schema (from db/schema.sql)
--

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

--
-- Data for Name: staff; Type: TABLE DATA; Schema: public; Owner: app
--

COPY public.staff (person_id, name, email, site) FROM stdin;
priya	Priya Nair	priya.nair@meridian.example	London
jo	Jo Alvarez	jo.alvarez@meridian.example	Austin
chris	Chris Okonkwo	chris.okonkwo@meridian.example	Lisbon
marcus	Marcus Lee	marcus.lee@meridian.example	London
dana	Dana Okafor	dana.okafor@meridian.example	London
\.


--
-- Data for Name: tickets; Type: TABLE DATA; Schema: public; Owner: app
--

COPY public.tickets (ticket_id, opened_at, requester, category, status, incident_id) FROM stdin;
TCK-07100	2026-10-01T13:19:46+00:00	dana	wifi	open	INC-2041
TCK-07101	2026-10-06T13:37:29+00:00	marcus	vpn	in_progress	\N
TCK-07102	2026-10-09T14:05:43+00:00	priya	vpn	open	\N
TCK-07103	2026-10-09T12:40:38+00:00	dana	wifi	in_progress	\N
TCK-07104	2026-10-28T10:56:59+00:00	chris	mfa	open	INC-2041
TCK-07105	2026-10-07T13:31:31+00:00	dana	laptop	open	\N
TCK-07106	2026-10-02T08:15:19+00:00	chris	laptop	in_progress	\N
TCK-07107	2026-10-02T14:00:17+00:00	chris	vpn	open	\N
TCK-07108	2026-10-23T10:17:31+00:00	jo	laptop	open	INC-2041
TCK-07109	2026-10-09T10:05:33+00:00	marcus	access	open	\N
TCK-07110	2026-10-08T13:19:53+00:00	jo	wifi	open	\N
TCK-07111	2026-10-01T16:07:35+00:00	dana	wifi	open	\N
TCK-07112	2026-10-16T15:08:05+00:00	chris	laptop	open	INC-2041
TCK-07113	2026-10-02T15:51:49+00:00	chris	wifi	open	\N
TCK-07114	2026-10-09T14:41:44+00:00	marcus	wifi	resolved	\N
TCK-07115	2026-10-23T12:29:27+00:00	priya	wifi	resolved	\N
TCK-07116	2026-10-27T09:56:02+00:00	priya	wifi	open	INC-2041
TCK-07117	2026-10-23T16:06:55+00:00	marcus	access	resolved	\N
TCK-07118	2026-10-06T12:01:44+00:00	jo	access	open	\N
TCK-07119	2026-10-20T15:37:47+00:00	jo	vpn	in_progress	\N
TCK-07120	2026-10-27T13:17:31+00:00	marcus	laptop	open	INC-2041
TCK-07121	2026-10-16T12:54:31+00:00	marcus	wifi	resolved	\N
TCK-07122	2026-10-13T09:02:13+00:00	jo	wifi	open	\N
TCK-07123	2026-10-28T15:03:22+00:00	priya	vpn	resolved	\N
TCK-07124	2026-10-09T08:42:36+00:00	jo	vpn	open	INC-2041
TCK-07125	2026-10-05T11:10:02+00:00	jo	wifi	in_progress	\N
TCK-07126	2026-10-14T12:24:51+00:00	jo	wifi	in_progress	\N
TCK-07127	2026-10-09T11:40:04+00:00	marcus	access	open	\N
TCK-07128	2026-10-12T13:24:18+00:00	marcus	vpn	in_progress	INC-2041
TCK-07129	2026-10-15T11:57:28+00:00	jo	laptop	open	\N
\.


--
-- PostgreSQL database dump complete
--
