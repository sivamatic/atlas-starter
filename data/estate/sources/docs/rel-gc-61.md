---
id: rel-gc-61
title: GlobalConnect 6.1 release note
kind: release-note
owner: it-network
version: 6.1
effective: 2026-04-02
status: superseded
supersedes: ""
acl: all-staff
render: [md, pdf, pdf-scan]
defects: []
---
## Session hold

6.1 lengthened the rekey margin and cut the hourly drops that 6.0 still had. It did not change the Gateway menu. Users who learned Settings, Gateway, US-East on 6.0 kept the same clicks.

## Known issue

6.1 on macOS asked for the system extension twice. The Mac article still mentions the extension because 6.2 asks once, and a denied 6.1 prompt can linger. Approve the prompt. Do not reinstall 5.4 to escape it.

## Status

Superseded by 6.2. Useful for a laptop that cannot move to 6.2 today. Not the target. Software Centre should offer 6.2 first.

## If a laptop is stuck on 6.1 during INC-2041

The Gateway menu is already there. Select US-East, disconnect, and connect. Do not wait for a 6.2 upgrade in the middle of a customer call. Book the upgrade after the call. A 6.1 client that cannot see the Gateway menu was not finished installing. Software Centre, not a vendor download, is the retry. Code 0x87D00324 on that retry is a management-point miss, often a dropped tunnel. Switch to US-East on a colleague's working client first if you can tether nothing else, then retry the install once.

## What not to add
