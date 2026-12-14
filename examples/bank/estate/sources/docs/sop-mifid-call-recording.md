---
id: sop-mifid-call-recording
title: "SOP: Mandatory Recording of Telephone & Video Advice Calls"
kind: sop
owner: compliance
version: "2.0"
effective: "2026-05-20"
status: current
supersedes: ""
acl: advisors-all
render: [md]
defects: []
---

## Recording requirement
Under MiFID II Article 16(7) and MAS guidelines, every telephone or video conversation that may result in an investment order or suitability recommendation must take place on a recorded Corvane Bank line. Advisors must never discuss investment recommendations on personal mobile phones, WhatsApp or unrecorded channels.

## Disclosure and retention
At the start of every call, confirm the automated recording announcement has played and log the `call_recording_id` in `advice_records`. Recordings are archived in immutable WORM storage for **5 years** (7 years for Private Banking) and must be retrievable by `customer_id` and date within 24 hours on regulator request.
## Mandatory Recording Scope

All telephone and video conversations with clients that relate to investment advice, order reception, transmission of fund or structured-note instructions, or Private Banking portfolio reviews must be conducted exclusively on Corvane Bank's recorded telephony or Teams-recording lines. Personal mobile phones and unrecorded messaging apps are strictly prohibited.

## Retention & Quality Assurance

Recordings are archived immutably for a minimum of 5 years (7 years upon regulatory request) and linked to the client's CRM interaction ID. Compliance samples at least 5% of advice calls monthly to verify fee disclosure, suitability rationale, and vulnerable-client pauses.

## Outage Fallback & Unrecorded Contact Remediation

If the Corvane recorded telephony platform experiences an outage during business hours, advisors must postpone investment order reception until recording resumes rather than switching to personal mobile devices. Where a client inadvertently leaves an order instruction on an unrecorded voicemail or meets an advisor face-to-face in branch, the advisor must immediately write a timestamped MiFID II durable-medium meeting note in CRM and obtain the client's signed confirmation before order transmission.
