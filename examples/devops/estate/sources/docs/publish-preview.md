---
id: publish-preview
title: Unapproved status template experiment
kind: memo
owner: support-operations
version: '2.0'
effective: '2026-12-10'
status: draft
supersedes: ''
acl: support, incident-managers
render:
- md
- wiki-html
defects:
- D-025
---
## Draft
Proposal only: show the provider name and a projected restoration time in the first notice.

## Review
Support has not approved this change. Customer-comms remains the authority. Never name a vendor, a root cause or an ETA without incident manager approval.

## Reviewer feedback
An external reader cannot distinguish an early hypothesis from a verified cause. In the payment exercise the team saw delayed authorizations, but that did not prove the provider failed. Naming the provider before checking our own connector would have created a false public record. The useful first notice described the operation and affected region, then gave the next update time. That is different from promising a fix time.

## Release state
The preview space was included in the export because the wiki migration copied parent permissions. A page visible in the space is not necessarily a signed template. This experiment has no publication receipt or approval revision. Do not copy it into a customer update. Keep this memo in the review archive so the next editor can understand why the proposed language was rejected. The page owner may keep the rejected revision in a restricted review archive. Its presence in an export is not evidence that an incident manager approved it for customers.
