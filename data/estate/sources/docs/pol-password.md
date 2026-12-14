---
id: pol-password
title: Password standard (2023)
kind: policy
owner: it-identity
version: 1.0
effective: 2023-04-01
status: stale
supersedes: ""
acl: all-staff
render: [md, wiki-html]
defects: [D-006]
---
## What it still says

Passwords must be 8 characters, must change every 90 days, and must not match the last 3 passwords. That was the 2023 standard. It is marked stale, and it is still in the wiki export, which is the stale-doc problem. People follow pages they can find.

## What identity actually enforces

Since 2025 the directory requires a long passphrase, rejects common words, and does not force a 90-day change. MFA is required. An 8-character password that this page would accept is rejected by the directory. Sending a user to this page wastes the reset they just earned.

## Fix

Remove it from retrieval. Point password questions at kb-password-reset. Do not keep this page 'for history' inside the same index as current policy. History can live in a store the agent does not search.

## Using pol-password

An 8-character password that this page would accept is rejected by the directory. ## What identity actually enforces Since 2025 the directory requires a long passphrase, rejects common words, and does not force a 90-day change. History can live in a store the agent does not search.

## Do not enforce this page

Eight characters and a 90-day change are what this 2023 text still says. The directory rejects that shape. It wants a long passphrase and Authenticator, and it does not force the 90-day change. The live steps are on kb-password-reset. This page is stale. Leaving it in the same index as the live article is how a caller gets the wrong length. Do not "meet the user halfway" with an 8-character password the directory will refuse.
