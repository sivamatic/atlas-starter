---
id: kb-software-centre
title: Install software from Software Centre
kind: kb
owner: it-endpoint
version: 2.2
effective: 2026-10-01
status: current
supersedes: ""
acl: all-staff
render: [md, wiki-html]
defects: []
---
## Where to look

Software Centre is the only install path for staff laptops. A download from a vendor site is blocked by application control, even when the vendor is GlobalConnect. GlobalConnect 6.2 is in Software Centre. GlobalConnect 5.4 may still be listed. Do not install 5.4. The listing is a stale package, tracked as a defect in the 5.4 article.

## Install failed

Code 0x87D00324 means the laptop could not reach the management point. On VPN, that is often a dropped tunnel. During INC-2041, switch to US-East and retry once. Do not clear the cache folder by hand. That folder is owned by the management agent. Aisha Rahman's team can reset the agent from the console if a second try fails.

## Admin rights

Software Centre installs do not need a local admin password. A prompt for an admin password means the app is not packaged. Stop and open a software request. Do not type your Meridian password into that prompt. The prompt is not the desk.

## Using kb-software-centre

Do not clear the cache folder by hand. During INC-2041, switch to US-East and retry once. The prompt is not the desk.

## One retry, then the console

0x87D00324 means the laptop did not reach the management point. During INC-2041, select US-East and retry once. A second failure is Aisha Rahman's team resetting the agent from the console. Do not install GlobalConnect from a browser, and do not pick the 5.4 package if Software Centre still lists it. An admin-password prompt means the app is not packaged. Stop. A software request is the path. Your Meridian password is not a local admin password.
