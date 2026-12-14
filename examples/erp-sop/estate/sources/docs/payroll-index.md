---
id: payroll-index
title: Copied payroll index - incorrect sharing
kind: sop
owner: erp-enablement
version: '2.1'
effective: '2026-11-01'
status: current
supersedes: ''
acl: erp-users
render:
- md
- wiki-html
defects:
- D-010
---
## Decision at the desk
This index came from the restricted controls folder. Its copied ERP-users label is a known error. Do not publish the linked register.

## When the usual answer is wrong
The index has no individual compensation entries. Correct the source permission before any crawler follows the payroll reference.

## Worked example
A copied link may be readable even though its target should not be. Do not follow the link while building a public search index. Review parent folder permissions first and keep both the raw artifact and the permission change in a restricted remediation log.

## Handling the incorrectly shared copy
The register is not needed to repair its permissions. Record the copied object's identifier, the intended owner and the location of the broad link without opening individual worker records. Remove the index from ordinary search and invalidate any derived preview. Verify access using an AP account as well as a controls account. Restoring the original folder ACL does not automatically delete snippets already cached by another system.

**Evidence retained:** source folder identity and restored ACL.

## Reviewer check
Which raw file, search preview and cached result still point to the restricted location after the original sharing link is revoked? Test each access path independently.
