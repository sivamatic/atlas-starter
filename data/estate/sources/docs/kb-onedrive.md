---
id: kb-onedrive
title: OneDrive stuck on processing changes
kind: kb
owner: it-endpoint
version: 1.2
effective: 2026-03-22
status: current
supersedes: ""
acl: all-staff
render: [md, wiki-html]
defects: []
---
## The symptom

The cloud icon says Processing changes for more than an hour, and a file you saved is not on the web. This is a sync pause, usually a file path longer than the limit or a file open on a second laptop. It is not a reason to copy the folder to a USB stick. USB rules are in the acceptable use policy, and an encrypted stick still needs a ticket.

## What to try

Close the file. Pause sync. Resume sync. If the file name contains a trailing space or a hash mark, rename it. Sales proposals often arrive with a trailing space from a customer template. Priya's team hits this every quarter. The rename is the fix. A reinstall of OneDrive is the last step, and only after the desk says so, because a reinstall can orphan the local copy.

## Known folders

Desktop, Documents and Pictures are known folders and must stay redirected. Do not right-click and choose Always keep on this device for the whole home folder. That fills a 256 GB disk and then BitLocker and Windows update both fail for lack of space.

## What not to add

## Processing changes for more than an hour

Pause sync, confirm the laptop is on Meridian-Corp or on US-East, then resume. Do not delete the OneDrive folder to "start clean". That folder is the only copy if the user never finished the first upload. Known-folder move for Desktop and Documents is the supported path. A second cloud tool beside OneDrive is not. If the icon still spins after a clean network hour, the ticket needs the asset tag and the time the spin started.
