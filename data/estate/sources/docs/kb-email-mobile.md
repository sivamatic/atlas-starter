---
id: kb-email-mobile
title: Work email on your phone
kind: kb
owner: it-endpoint
version: 1.8
effective: 2026-07-11
status: current
supersedes: ""
acl: all-staff
render: [md, wiki-html]
defects: []
---
## Set up

Install Outlook from your phone's app store and sign in with your Meridian account. Your phone must have a screen lock. Other mail apps are blocked by policy. The Gmail app, the Apple Mail app and vendor mail apps are not approved for Meridian mail, even if they can show the inbox for a minute before the block lands.

The phone must also have the Authenticator app if you are prompted for MFA. SMS is not a bypass.

## Email stopped syncing

Open Outlook, go to Settings, choose your account and select Reset account. This keeps your mail on the server. Reset does not delete the mailbox. It drops the phone's copy and pulls the mailbox again. Give it ten minutes on Wi-Fi before you open a ticket.

## If reset does not help

Note the time, the phone model, and whether a VPN drop happened in the same hour. During INC-2041 a phone on EU-West can look like a mail failure. Switch the phone's VPN to US-East first if GlobalConnect is installed there. Then reset the Outlook account once. Ask Atlas to open a ticket only if mail still fails on US-East.

## What the block looks like

The Gmail app and Apple Mail can show the inbox for a minute and then stop. That pause is the block landing, not a reason to try a third app. Outlook with a screen lock is the setup. Reset account keeps your mail on the server. It does not delete the mailbox. If the phone was on EU-West during INC-2041, switch the phone VPN to US-East before you treat the stall as a mailbox fault.
