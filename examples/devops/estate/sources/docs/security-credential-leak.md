---
id: security-credential-leak
title: Leaked credential response (security only)
kind: policy
owner: security-team
version: '2.0'
effective: '2026-10-05'
status: current
supersedes: ''
acl: security
render:
- md
- wiki-html
defects: []
---
## First hour
Revoke the leaked key in the secrets manager first, then search the audit log for any use of it since the leak. Do not announce the leak in public channels.

## Notification
The security lead decides within 24 hours whether customers or regulators must be told.

## Evidence boundary
Restrict any raw pasted line before it enters the incident timeline. Store a fingerprint and the source pointer in the working note, not a second clear copy of the value. Preserve the time of first exposure and the time revocation completed. Those are different bounds for the audit review. A normal service health check cannot prove the key was never used. Ask the security lead to record the notification decision, including a decision not to notify.

## Reconciliation at handoff
The next security responder needs two facts that are easy to lose: did revocation really take effect, and does audit coverage extend back to first exposure? Record gaps explicitly. If a chat copy exists outside the restricted evidence store, give the channel owner a removal request with the message identifier, not the value. Preserve the digest under the evidence hold. The security lead makes the notification decision within the stated window even if parts of the investigation are still open.
