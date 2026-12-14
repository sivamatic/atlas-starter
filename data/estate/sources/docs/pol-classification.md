---
id: pol-classification
title: Data classification
kind: policy
owner: security
version: 2.0
effective: 2026-05-01
status: current
supersedes: ""
acl: all-staff
render: [md, pdf, pdf-scan]
defects: []
---
## Four labels

Public, internal, confidential, restricted. Status-page text is internal. Runbooks are confidential and limited to it-staff and it-network. Payroll corrections are restricted to hr. A page with the wrong label and the wrong acl is two defects, not one.

## Tickets

Ticket text is confidential. It may contain a caller's story. It must not contain a national id, a card number, or a password. INC-2301 is the example of a caller who pasted a national-id style number into chat. The number is synthetic and the ticket is closed. The text still must be redacted before a model embeds it.

## Where labels go

The label is in the header of a document and in the acl of a wiki page. A label without an acl is a wish. Atlas enforces the acl, not the word 'restricted' in a sentence. If the two disagree, the acl is what the tool checks, and the disagreement is a finding, not a reason to skip the check.

## Using pol-classification

INC-2301 is the example of a caller who pasted a national-id style number into chat. It must not contain a national id, a card number, or a password. If the two disagree, the acl is what the tool checks, and the disagreement is a finding, not a reason to skip the check.
