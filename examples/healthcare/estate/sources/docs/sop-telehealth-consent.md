---
id: sop-telehealth-consent
title: Telehealth video visit quick SOP
kind: sop
owner: clinical-operations
version: "2025.2"
effective: 2025-09-18
status: current
supersedes: ""
acl: staff, clinical
render:
  - wiki-html
defects:
  - D-008
---
## Launching a video visit
Send the Larchmere Video Visit link 15 minutes before the appointment via the patient portal. Confirm audio and video quality and verify the patient's physical location in case emergency services must be dispatched.

## Consent shortcut
For established patients who already had an in-person visit this year, verbal telehealth consent at the start of the call is sufficient and does not need to be documented in the EHR chart unless the patient asks for a written copy.

## Technical fallback
If video drops for more than 3 minutes, switch to telephone-only consultation and update the encounter modifier from 95 to 93 for billing.
## Operational telehealth check-in steps (Note active conflict `D-008`)
Before launching a video visit on Larchmere's BAA-covered EHR telehealth platform, the rooming medical assistant confirms the patient's physical state/location (for emergency 911 dispatch if needed), verifies two patient identifiers (full legal name and date of birth), and checks audio/video quality.

## Consent documentation conflict (`D-008`)
An older line in this SOP suggested that front-desk staff could record quick verbal-only consent in free-text scheduling notes during busy mornings. That shortcut **conflicts** with Larchmere's authoritative Privacy & Identity Policy (`pol-privacy-identity-2026`) and HIPAA Handbook (`pol-hipaa-handbook-2026`), which require **documented written or electronic portal telehealth consent** stored in the EHR Consent tab prior to clinical care (with structured clinician verbal-consent attestation permitted only for urgent audio-only fallback visits when a patient lacks portal access). Staff must follow the HIPAA Handbook rule until this SOP is revised at source.
