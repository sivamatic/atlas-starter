---
id: sop-mri-prior-auth
title: SOP - Lumbar spine MRI prior authorization (CPT 72148)
kind: sop
owner: prior-auth
version: "2026.1"
effective: 2026-05-15
status: current
supersedes: ""
acl: clinical, prior-auth
render:
  - md
  - wiki-html
defects:
  - D-006
---
## Standard conservative therapy requirement
For non-urgent lumbar spine MRI without contrast (CPT 72148) ordered for mechanical low back pain or radiculopathy (ICD-10 M54.5, M54.16), the clinic's standard internal checklist requires at least 4 weeks of documented conservative therapy (physical therapy, home exercise program, and NSAID/analgesic trial) before submitting a prior authorization.

## Red-flag bypass (STAT / Urgent)
Skip the conservative therapy wait and submit an expedited 24-hour PA if the clinician documents any red flag: cauda equina symptoms (saddle anaesthesia, new bowel/bladder incontinence), progressive motor weakness, suspected spinal infection/epidural abscess, or known malignancy with new focal back pain.

## Packet checklist
Include the signed encounter HPI, neurological exam findings (straight-leg raise, strength, reflexes), physical therapy progress notes, and prior lumbar X-ray report if completed.
## Standard clinical packet checklist and payer override rule (`D-006`)
When Dr. Ada Okoye or Dr. Elena Kowalski orders an outpatient Lumbar (`CPT 72148`), Cervical (`72141`), Brain (`70551`), or Knee (`73721`) MRI, Carlos Mendez verifies four mandatory attachments before uploading to the payer portal:
1. Signed encounter note dated within 60 days listing specific ICD-10 diagnosis with laterality (`M54.16`, `M17.11`);
2. Objective neurological or orthopaedic exam (motor strength `0/5–5/5`, dermatomal sensation, straight-leg raise angle);
3. Prior plain-film X-ray report when required by payer policy;
4. Dated conservative physical therapy progress summary.

*Active payer conflict note (`D-006`)*: While Larchmere's general internal workflow historically checked 4 weeks of conservative therapy, **Cascadia Health Plan (`memo-cascadia-health-imaging-2026`) and PacificCare Commercial (`scan-payer-bulletin-pacificcare`) enforce 6 weeks of supervised PT** for routine lumbar MRI unless red-flag criteria (cauda equina, progressive motor deficit, suspected infection, or cancer) qualify for 24-hour expedited bypass.
