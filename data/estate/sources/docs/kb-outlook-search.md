---
id: kb-outlook-search
title: Outlook search returns nothing
kind: kb
owner: it-endpoint
version: 1.1
effective: 2026-04-09
status: current
supersedes: ""
acl: all-staff
render: [md, wiki-html]
defects: []
---
## What is broken

The inbox shows the message. Search says no matches. This is the Windows search index, not a missing mailbox. It happens after a laptop wakes from a week in a bag, and after the October 2026 Windows update on some Latitude 5450 units. It is not INC-2041, though a VPN drop can make the index pause and look the same for an hour.

## Fix on the laptop

In Outlook, choose the Search tab, then Search tools, then Indexing status. If it is stuck, restart the laptop once. Do not rebuild the index during a customer call. A rebuild can take two hours and search is empty until it finishes. OneDrive files are a separate index. A missing file in OneDrive is the OneDrive article, not this one.

## What to put on the ticket

Asset tag, whether the message is visible in the inbox, and whether search fails for all mail or only mail older than 30 days. Marcus Lee's finance mailbox is large. His failures are usually the 30-day cache, and the fix is to slide the slider to All mailboxes, not a new laptop.

## Index rebuild, then a ticket

On the laptop, Outlook's search options can rebuild the local index. That rebuild does not delete mail. It can take an hour on a large mailbox. If search is empty only for mail older than a week, the index is the likely fault. If the mailbox itself is missing folders, stop and ticket it. Do not export a PST onto a USB stick to "search it at home". That export is a data incident, not a fix.
