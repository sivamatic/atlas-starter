---
id: kb-bitlocker
title: BitLocker recovery key
kind: kb
owner: it-endpoint
version: 1.4
effective: 2026-05-02
status: current
supersedes: ""
acl: all-staff
render: [md, wiki-html]
defects: []
---
## When the blue screen asks for a key

BitLocker is the disk lock on Meridian Windows laptops. It asks for a 48-digit recovery key after a firmware change, a motherboard swap, or too many wrong PIN attempts. The key is not your password. The key is not printed on the asset tag. LT-2041 and every other staff laptop escrow the key in the endpoint store that only it-endpoint can read.

## How to get the key

Open a ticket with the asset tag and the first eight characters of the key id shown on the blue screen. Aisha Rahman's team reads the escrow and reads the key back on a call to the directory number. They do not paste the key into Slack. They do not paste the key into the ticket. A photo of the blue screen is useful. A photo of a handwritten key is not, because that photo becomes another copy.

## If you are travelling

A loaner from Austin floor 3 or Dublin floor 2 is faster than a key read if you are more than a day from a desk and the customer meeting is today. Say so in the ticket. The damaged or locked laptop still comes back. Do not ship it to a hotel front desk.
