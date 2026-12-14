---
id: pol-ai-scribe-draft
title: DRAFT - Ambient AI clinical scribe usage policy
kind: policy
owner: clinical-governance
version: "0.3-draft"
effective: 2026-12-01
status: draft
supersedes: ""
acl: clinical, admin
render:
  - wiki-html
  - docx
defects:
  - D-011
---
## Draft notice
NOT YET APPROVED BY MEDICAL DIRECTOR OR PRIVACY COMMITTEE. Do not deploy ambient recording in exam rooms until BAA sign-off and patient opt-in signage are finalised.

## Proposed consent workflow
Clinicians piloting an ambient AI scribe would obtain written patient consent at check-in, verify every generated HPI and assessment line before signing, and delete raw audio within 24 hours.

## Open compliance questions
- Does Rainier Medicaid allow AI-assisted documentation without a modifier?
- Which cloud region hosts temporary audio buffers?
## Proposed ambient scribe pilot parameters (UNAPPROVED DRAFT)
Under this exploratory 2027 draft proposal, Larchmere would evaluate an ambient clinical documentation assistant in two exam rooms at Main Clinic with Dr. Ada Okoye and Dr. Elena Kowalski for a 60-day quality-improvement pilot. Audio streams would be transcribed in real time into draft SOAP notes inside the EHR In-Basket, requiring mandatory clinician review and electronic signature prior to chart lock.

## Outstanding privacy and governance blockers
This document is **NOT an active clinic policy** (`status: draft`, `D-011`). Ambient audio recording of patient encounters remains **strictly prohibited** across all three Larchmere sites until the following prerequisites are satisfied:
1. Execution of a HIPAA Business Associate Agreement with zero-audio-retention guarantees;
2. Completion of a formal Security Risk Analysis by Samir Haddad and Hannah Osei;
3. Approval of a multilingual verbal-and-written patient opt-in consent script (English, Spanish, Vietnamese, Cantonese, Somali);
4. Formal sign-off by the Medical Director and Privacy Committee.
