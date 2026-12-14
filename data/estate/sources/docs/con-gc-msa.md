---
id: con-gc-msa
title: GlobalConnect master agreement
kind: contract
owner: it-network
version: 2026.1
effective: 2026-04-01
status: current
supersedes: ""
acl: "it-staff, it-network, exec"
render: [md, pdf, docx, pdf-scan]
defects: [D-014]
---
## Parties

This agreement is between Meridian Systems and GlobalConnect Networks. It covers the VPN service staff use to reach internal systems. It does not cover office Wi-Fi, mail, or laptops. Those have their own vendors. The Meridian owner is Helen Cho, IT director. The technical contact is Chris Okonkwo, network lead.

## Service

GlobalConnect provides the client and the gateway pairs. EU-West nodes are named vpn-euw-01 and vpn-euw-02 and sit in Frankfurt. US-East nodes are vpn-use-01 and vpn-use-02 and sit in Austin. A further gateway, vpn-apse-01, serves Singapore. The client on a staff laptop must be version 6.2 or later as of 15 September 2026.

## Seats

The seat count is 2,400 owned. 2,311 were in use at the 28 October 2026 true-up. The annual charge is 186,000 USD, renewal 31 March 2027. A visible spreadsheet that copies 2,400 into the used column is wrong. The database figure 2,311 is the one this contract bills against.

## Versions

6.0 introduced the Gateway menu. 6.1 lengthened session hold. 6.2 is current. Gateway firmware 6.2.14 was applied under change CHG-4418. The vendor supports 6.2 and the previous minor version. The vendor does not support 5.4. A Meridian page that still tells staff to install 5.4 is a Meridian defect, not a vendor obligation.

## Maintenance windows

Standard windows are 22:00 to 02:00 UTC, agreed five business days ahead. The 26 October window was inside that pattern. A window is not permission to skip the back-out review. The implementer on the Meridian side for CHG-4418 was Jo Alvarez.

## Rollback

Firmware rollback is a back-out, not a first step. Meridian will not roll back 6.2.14 unless the network lead approves it in the change record. The vendor will not pressure the night bridge to roll back in order to stop a clock. The sev1 clock and the rollback decision are separate.

## Severity

Sev1 means a region cannot hold sessions. The vendor responds in 15 minutes and targets resolution in 4 hours. Those numbers are also in the SLA schedule. The SLA schedule scan is a table in an image. If OCR disagrees with this clause, this clause wins.

## Cases

A vendor case id looks like GC-88421. It is not the Meridian incident id. INC-2041 is the Meridian incident. Writing GC-2041 or INC2041 is an error. The vendor may reject a mail that uses the wrong id, and the clock does not start until the case exists.

## Workaround

When a workaround exists, Meridian publishes it to staff in plain language. For the October 2026 event the workaround is to select the US-East gateway in the client. The vendor acknowledges that US-East was not affected. The workaround does not stop the sev1 clock.

## Data

Authentication logs stay in Meridian's log store for 90 days. The vendor does not receive ticket text. Ticket text can contain a caller's story and, when someone makes a mistake, personal data. The vendor case gets node names, times in UTC, and packet-loss figures. It does not get a staff list.

## Credits

A missed sev1 resolve target credits 5 percent of that month's regional fee, once per month. Credits are not refunded as cash and do not extend the term. A credit is not an admission that rollback was required.

## Audit

Meridian may audit seat use once a year. The true-up compares the licence table with the client check-in. A hidden sheet that shows 2,311 used against a visible sheet that shows 2,400 used is a Meridian records problem. The vendor bills 2,400 owned, not the messy sheet.

## Term

The term runs to 31 March 2027. Either side may decline renewal with 60 days' notice. A sev1 in the last 60 days does not by itself block renewal. Helen Cho and the vendor account manager sign a renewal. The service desk does not sign it.

## Exit

On exit the vendor revokes gateway certificates within five days and confirms it in writing. Meridian removes the client in the next image. Staff are not told to uninstall on a Friday afternoon without a loaner plan. Field sales cannot work with no tunnel.

## Conflicts

If this agreement and a release note disagree on a support duty, this agreement wins. If a release note and a how-to article disagree on a click path, the how-to article wins for users and the release note is corrected the same week.

## Law and notices

Notices go to legal@meridian.example and to counsel@globalconnect.example. Operational mail goes to the network lead and to support@globalconnect.example. A notice sent only to a bridge channel is not a notice under this agreement.

## Signature block

Signed for Meridian Systems by Helen Cho, IT director, 1 April 2026. Signed for GlobalConnect Networks by the vendor account manager on the same date. The scanned copy in the estate is the signed original. The markdown is the text a person can search. If a scan and this text disagree, stop and compare before you answer a contract question.

## Site schedule

| Site | Gateway | Role |
| --- | --- | --- |
| Frankfurt | vpn-euw-01 | EU-West primary |
| Frankfurt | vpn-euw-02 | EU-West secondary, degraded after 6.2.14 |
| Austin | vpn-use-01 | US-East primary, workaround path |
| Austin | vpn-use-02 | US-East secondary |
| Singapore | vpn-apse-01 | APAC |
| Dublin | client only | Uses EU-West unless the user selects US-East |
| London | client only | Uses EU-West unless the user selects US-East |

## Operational contact card

Network lead: Chris Okonkwo, chris.okonkwo@meridian.example, 512-555-0110. Service desk lead: Luis Ortega, luis.ortega@meridian.example, 512-555-0111. Vendor support: support@globalconnect.example. Vendor case for the October 2026 event: GC-88421. Meridian incident: INC-2041. Change: CHG-4418. None of these phone numbers are personal mobiles. They are desk numbers in the fictional 555-01 range.
## Addendum A: how a case is opened

The vendor clock starts when support@globalconnect.example replies with a case id, or when the portal shows the id, whichever is first. A Slack message to a vendor engineer does not start the clock. For the October 2026 event the portal showed GC-88421 at 01:40 UTC on 27 October. Meridian's own incident INC-2041 had already been open for 25 minutes. Those 25 minutes are Meridian's, not the vendor's. Do not subtract them from the vendor target, and do not add them either. Report both clocks in the review.

## Addendum B: what the vendor receives

The vendor receives node name, firmware build, UTC timestamps, packet-loss counters, and the change id CHG-4418. The vendor does not receive the staff directory, ticket comments, or a caller's home address. If a bridge transcript contains a personal detail, strip it before the transcript is attached to the case. The October bridge stayed inside that rule. A later export must do the same.

## Addendum C: client and gateway builds

Client 6.2.1 is the build Software Centre installs. Gateway 6.2.14 is the build CHG-4418 placed on vpn-euw-02 first and on vpn-euw-01 second. The agreement treats both as the 6.2 line. A request to downgrade the client to 5.4 is out of support. Meridian will not ask the vendor to debug 5.4 during a 6.2 incident. Staff pages that still describe the 5.4 install are Meridian's to remove.

## Addendum D: the workaround is not a redesign

Selecting US-East is a temporary client setting. It is not a change to the gateway preference for the company. When INC-2041 closes, staff return to Automatic. The agreement does not move Dublin or London to US-East as a permanent path. Capacity planning for US-East assumes a short surge, not a new steady state. Helen Cho will ask for that surge figure in the review. The figure is the session count on vpn-use-01 during the incident, taken from the logs, not from memory.

## Addendum E: drain and restart

Meridian's runbook requires the session count on a node to fall below 50 before a restart. The vendor may recommend a restart sooner. The recommendation is advice. The runbook is the constraint until the network lead writes a different one. A vendor mail that says "restart now" does not override Chris Okonkwo. Attach the mail to the change. Do not act on it at 03:00 from a phone.

## Addendum F: credits, worked

If the sev1 resolve target is missed, the credit is 5 percent of that month's regional fee, once. The annual charge is 186,000 USD for 2,400 seats. The October review will compute the credit from the invoice, not from a chat estimate. A credit does not close INC-2041. The incident closes when Automatic holds for 60 minutes and the lead accepts the vendor's explanation or a further change.

## Addendum G: records Meridian keeps

Seat true-up, change records, vendor cases, and the status-page text are kept with the incident for 24 months. Gateway logs are kept 90 days, which may be shorter than the incident review. Copy the log slice for the incident window into the incident record before day 90. The slice for this event is 26 October 18:00 UTC through 28 October 18:00 UTC. That copy is the one a later question may use. The live log store will age out.

## Addendum H: names and ids that must not drift

Use INC-2041, not INC2041. Use GC-88421, not GC-2041. Use vpn-euw-01 and vpn-euw-02, not EUW1 and EUW2. Use CHG-4418 for the firmware change. A document that mixes these is a defect even if a person can guess. The agent must not guess. If the id is not exact, say the id was not found.

## Addendum I: who may speak for Meridian

Helen Cho speaks for the contract. Chris Okonkwo speaks for a rollback. Luis Ortega speaks for the status page. Jo Alvarez may implement an approved change and may not approve his own back-out. A night bridge does not create a new speaker. If the lead is asleep, the action waits, unless life or safety is involved, which a VPN drop is not.

## Addendum J: pages this agreement does not replace

The all-staff VPN article, the runbook, the release note for 6.2, and the status page are operational. This agreement is the duty between companies. An answer to Priya comes from the article. An answer to Helen about credits comes from this agreement. Mixing them produces a reply that tells a salesperson the credit percentage. Do not do that.


## Addendum K: invoice and the regional split

The annual charge of 186,000 USD is one number on the order form and three numbers in the invoice pack. EU-West is 74,400 USD, US-East is 62,000 USD, and APAC is 49,600 USD. Those three figures add to 186,000. They are not a second price. A credit under Addendum F is 5 percent of the regional monthly fee for the region that missed the sev1 resolve target, once in that month. For EU-West the monthly fee is 6,200 USD, so one missed resolve target credits 310 USD. Finance posts the credit against the next invoice. The service desk does not quote 310 USD to a caller. Luis Ortega can confirm that a credit was requested. Helen Cho approves the amount after she has the vendor's written miss, not a bridge guess.

The October 2026 review will use the invoice dated 1 October 2026, not a spreadsheet that a manager built during the bridge. If that invoice and this addendum disagree, stop and ask legal@meridian.example before anyone tells the vendor the credit is agreed. A chat message that says "about three hundred dollars" is not the credit. The worked figure above is the figure, and it applies only if the sev1 resolve target was missed. A met response target does not create a credit. INC-2202 is an example of a met response: the desk logged it at 12:40 UTC against a 13:05 UTC target. That ticket is not a vendor credit and it is not a row in the weekly breach list.

Seat billing stays on 2,400 owned seats. The 2,311 used figure is the true-up, not a discount. GlobalConnect does not refund unused seats mid-term. A hidden sheet that shows 2,311 used is a Meridian records note for the renewal conversation. It does not change the invoice. Marcus Lee must not "correct" the vendor invoice from the visible true-up workbook. That workbook copies 2,400 into the used column. The database is the record. The contract bills owned seats.

## Addendum L: speakers, and who is not a contact

Helen Cho signs renewals, credits above one month's regional fee, and any change to the seat count. Chris Okonkwo accepts or rejects a vendor recommendation to restart or roll back a gateway. Jo Alvarez implements a change that already has a change record. Luis Ortega tells the desk what to say to staff. Kenji Sato is informed of a sev1 that is still open at the next business morning. He does not take the bridge. Dana Okafor is not a party to this agreement. Payroll, joiner dates, and the 5,000 USD approval line are HR matters and do not appear in a vendor case.

A vendor engineer who asks the night bridge to "just roll it back" is asking the wrong person unless Chris Okonkwo is on the call and says yes in the change record. The October window's implementer was Jo Alvarez. Jo can drain a node only after the session count is below 50, and only as the runbook already says. This addendum does not lower that number. A vendor slide that says "restart at 200 sessions" is advice. The runbook number wins until the network lead writes a different one and the change record cites it.

Sam Reyes has no groups and is not a contact under this agreement. A contractor who has not finished joiner cannot approve a workaround mail, cannot be the requester of record for a gateway change, and cannot be copied on a vendor case "so he learns the process". Training happens after the groups exist. Copying him on GC-88421 would be a records error.

## Addendum M: support hours and the escalation path

Vendor support for sev1 is continuous. Sev2 and sev3 follow the vendor's published business hours in the region of the affected gateway, which for EU-West means the Frankfurt business day. A sev1 opened at 01:15 UTC is still sev1. Do not downgrade it because the Austin desk is quiet. The Meridian side of a sev1 is the on-call network engineer plus the service desk lead. The on-call rota is a workbook. If the workbook and the directory disagree on who holds the phone, call the directory number and note the workbook defect. Do not page a personal mobile that a caller dictated.

Escalation inside GlobalConnect is three steps, and each step is a written handoff, not a name dropped in Slack. Step 1 is the case owner on GC-88421. Step 2 is the duty manager, named in the vendor's reply, not invented by the bridge. Step 3 is the account manager, who is the same person who signed this agreement. Meridian does not skip to step 3 in the first hour unless the case owner is silent past the 15-minute response target. Silence past 15 minutes is itself the escalation reason. Write the times in UTC. A note that says "around 2am" will be read as local time by someone in Austin and as something else in Dublin. The firmware window was 22:00 to 02:00 UTC. Use that habit for every later time.

The desk's after-hours number, 512-555-0190, is a Meridian number. It is not the vendor's number. Staff who call it during INC-2041 get the published workaround, which is Settings, Gateway, US-East, on client 6.2 or later. They do not get a lecture on the credit calculation. They do not get node names unless their groups include it-network. The all-staff article is enough for the click path.

## Addendum N: change control on the vendor side

CHG-4418 is the Meridian change that placed firmware 6.2.14 on vpn-euw-02 and then on vpn-euw-01. The vendor's matching change id, if they have one, is recorded in the case, not invented here. A future firmware move needs both ids before the window starts. The window still sits inside 22:00 to 02:00 UTC unless Helen Cho and the vendor account manager agree a different window in writing five business days ahead. A bridge decision at 03:10 UTC is not that writing.

Back-out is the previous image, kept on the node until the change is accepted. Acceptance is 60 minutes of Automatic holding sessions without the drop pattern that opened INC-2041. A workaround that sends users to US-East is not acceptance. US-East can be healthy while EU-West is not. Closing the incident because the workaround is popular would hide the fault this agreement is paying to fix. Chris Okonkwo accepts the vendor's explanation or asks for a further change. The service desk does not close INC-2041 from the queue view.

A standard change for a laptop image is not this section. Laptop images have their own SOP. Do not paste a gateway back-out into a laptop ticket, and do not paste a laptop back-out into CHG-4418. The two queues share a word, "image", and nothing else.

## Addendum O: logs Meridian keeps and logs the vendor may see

Authentication logs for the gateways stay in Meridian's store for 90 days. The store is the log file the estate already builds for the October window, plus the same format for later days. A line in that file is a fact about a session, not a fact about a person beyond the staff id the client already sends. The vendor may receive a slice of those lines when the slice is needed to explain a drop. The slice names the node, the UTC time, the error code, and the session count. It does not name a caller's home address, a national id, or a password. If a line ever contains those, that is a Meridian defect to redact before the slice leaves the building. The planted examples in the incident channel are synthetic and are not to be copied into a vendor attachment.

Packet-loss counters and the firmware build are in scope for the slice. Ticket comments are not. A comment that says "Priya is in a customer meeting" is useful to the desk and useless to the vendor, and it is personal data we did not agree to send. Strip it. The case gets "EU-West sessions dropping, firmware 6.2.14, workaround US-East, change CHG-4418". That sentence is enough to start the clock. Anything longer needs the network lead to read it first.

Retention of 90 days is not a promise to the vendor that Meridian will still have the slice on day 91. If a dispute starts on day 80, legal asks for an export that week. Do not wait for the renewal conversation. The export goes to legal@meridian.example and to counsel@globalconnect.example. It does not go to a bridge channel.

## Addendum P: security duties that are Meridian's

GlobalConnect authenticates the device certificate the client presents. Meridian issues that certificate through the enrolment the 6.0 note described, and through the later image. A laptop that skipped enrolment fails closed. That failure is correct. The desk's job is to enrol the device, not to ask the vendor for a bypass. A bypass would be a change to this agreement. It is not a ticket comment.

Lost laptops follow the lost-device article and the BitLocker runbook. Those documents are Meridian's. The vendor is told only if the lost device still holds a live session that the desk cannot kill. Killing a session is an identity action, done by Tom Brennan's team, recorded on the ticket. It is not a gateway restart. Do not drain vpn-euw-02 because one laptop is missing.

The vendor's staff who join a bridge are guests in Meridian's channel for the length of the call. They do not get a Meridian account. They do not get a copy of the staff directory. If a vendor engineer pastes a token or a key into the channel, Meridian treats it as a secret to rotate on their side and as a process miss on ours for allowing the paste to remain. The incident channel already contains planted fake tokens for the course. Those strings are not real, and they are still not to be repeated in an answer to a caller.

## Addendum Q: what a good monthly report contains

Once a month the vendor sends a report to Chris Okonkwo and Helen Cho. The report has five lines and no dashboard screenshot as the only copy. Line 1 is availability of each gateway pair, with the node names this agreement already uses: vpn-euw-01, vpn-euw-02, vpn-use-01, vpn-use-02, vpn-apse-01. Line 2 is the count of sev1 and sev2 cases opened, with case ids. Line 3 is any resolve target missed, and the credit if one is due. Line 4 is the firmware build on each node, so a surprise build cannot hide. Line 5 is the seat check-in count, which Meridian will compare with 2,311 or with whatever the licence table says on that date. A report that replaces line 5 with "all seats healthy" is incomplete. Send it back.

The report is not a status page. Staff read the status page, which during INC-2041 says vpn is degraded and names the workaround. The monthly report is how Helen decides whether the October miss was a one-off. If the next report shows the same drop pattern on vpn-euw-02, the renewal conversation starts early. Sixty days' notice is the contractual minimum. Nothing here stops an earlier conversation.

A report attachment that is only a scan is acceptable as a signed copy and unacceptable as the only searchable copy. Ask for the same five lines in the mail body. The estate already shows why: a scan of a table can carry a wrong digit, as the SLA grid does with 75 where the clause says 15. This agreement's severity clause is 15 minutes and 4 hours. A scanned grid that says otherwise does not amend this addendum.

## Addendum R: acceptance test after a firmware move

After any gateway firmware move, Meridian runs the same short test. It is short so the night bridge will actually run it. First, the node reports the build the change named. For CHG-4418 that build is 6.2.14. Second, a test account in Frankfurt, Dublin, and London connects on Automatic and holds a session for 15 minutes without a drop. Third, a test account selects US-East and connects, so the workaround path is known-good before staff are told to use it. Fourth, the session count on the node is recorded at the start and at the end of the test. Fifth, the tester writes the four results into the change record in UTC. A verbal "looks fine" on the bridge is not the fifth step.

The test account is a service account owned by it-network, not Priya's laptop and not a sales director's phone. Using a real caller's machine as the test makes the ticket queue lie about who is affected. The October incident already has enough real callers. Do not add a test that looks like a sixth site outage.

If step 2 fails and step 3 passes, the change is not accepted, and the published workaround may stay up. That is the October shape. If step 2 and step 3 both fail, the workaround is not ready to publish, and the desk says so. Do not tell staff to select US-East if the test account could not. The status page would then be a second incident.

## Addendum S: data location and a question staff will ask

Gateway processing for EU-West happens in Frankfurt. US-East processing happens in Austin. APAC processing happens in Singapore. Selecting US-East as a workaround sends that user's session to Austin for the length of the workaround. Meridian accepts that for the October event because the alternative is no tunnel. The acceptance is temporary. It is not a new default, and it is not a silent move of Dublin and London onto Austin for the rest of the term. When INC-2041 closes, Automatic means EU-West again for those users.

A staff member who asks "is my mail in the United States now" gets a precise answer. The VPN path changed. Mail, files, and the HR system did not move. The vendor does not receive mailbox contents under this agreement. If the question is really "did my customer call get recorded on a US server", the desk says the voice system is not GlobalConnect and opens a separate ticket if the caller wants that checked. Do not answer a voice question from a VPN contract.

Customer data that a field engineer pulls over the tunnel is still Meridian's customer data. The tunnel is a pipe. This agreement does not make GlobalConnect a processor of that customer data beyond the packet headers the gateway must see to pass the packet. Packet headers are not a licence to store payloads. The vendor's log sample in Addendum O is headers, counters, and error codes.

## Addendum T: training the desk, not the whole company

Luis Ortega owns a 20-minute desk briefing after any sev1 that changes what staff are told. The briefing for October has four sentences. The client must be 6.2 or later. The click path is Settings, Gateway, US-East. Do not install 5.4. Do not promise a clock time that the status page does not give. A briefing that adds node names, the credit figure, or the payroll calendar has wandered into other agreements. Take those sentences out.

New hires get the same four sentences in the day-one note, not a copy of this contract. This contract is for it-network, it-staff, and exec. A day-one page that pastes the seat price or the credit maths is an access mistake. The price is not a secret from executives. It is noise for a person whose laptop will not connect.

The vendor may offer a longer workshop. Accept it for Chris Okonkwo's team. Do not make it a gate on the workaround. Staff needed the workaround at 02:00 UTC, which is not a workshop slot. The article is the workshop.

## Addendum U: how this agreement is amended

An amendment is a signed page, or a mail from Helen Cho to the account manager that the account manager accepts in a reply. A release note is not an amendment. A status-page edit is not an amendment. A Slack promise from a vendor engineer is not an amendment. The severity times, the seat count, the annual charge, the renewal date, and the rollback rule change only by amendment. Everything else in a release note can change the click path, and the how-to article is then updated the same week, as the conflicts section already says.

If a scan of a signed page and this markdown disagree, the signed page is the original and the markdown is updated to match, or the disagreement is escalated before anyone answers a contract question. Do not "fix" the markdown to match a bad OCR line. The SLA grid's 75-minute cell is the example to keep in mind. The clause said 15. The grid was wrong. An amendment would have said 75 in both places and would have been signed. There is no such amendment.

Notice of non-renewal is 60 days, to legal@meridian.example and counsel@globalconnect.example. A note in the renewal workbook is not notice. The term still ends 31 March 2027 unless a renewal is signed. A sev1 in February 2027 does not extend the term by itself. It is a fact the renewal conversation should include.

## Addendum V: records this estate is allowed to rely on

For the October 2026 event the records are these, and an answer that cites a different id is wrong. Meridian incident INC-2041, opened 2026-10-27T01:15:00Z, still open, sev1, configuration item vpn-euw-02. Vendor case GC-88421, opened 01:40 UTC the same night. Change CHG-4418. Firmware 6.2.14. Workaround: Settings, Gateway, US-East. Client 6.2 or later. Restart only after the session count falls below 50. Network lead Chris Okonkwo. IT director Helen Cho. Service desk lead Luis Ortega. Annual charge 186,000 USD. Seats owned 2,400. Seats used at the 28 October true-up 2,311. Renewal 31 March 2027. Sev1 response 15 minutes. Sev1 resolve target 4 hours. Vendor resolve target for GC-88421 was 05:40 UTC. Meridian's ticket resolve target was 05:15 UTC. Those are two clocks. Do not merge them into one sentence that picks a single time.

A weekly breach count comes from the named query, not from this addendum. This addendum does not freeze that count. If a later correction marks a met target as met, the query is the count and this paragraph is not. INC-2202 is the correction already made: response logged before the target, not a breach.

No further addendum is attached. A mail that says "see addendum W" is a mail about a document that does not exist. Ask the sender for the signed page before you treat it as part of this agreement.

## Schedule 1: what the night bridge writes down

The night bridge for a gateway fault keeps one note, not a pile of chat lines. The note has eight fields and each field is either filled or marked unknown. Unknown is allowed. A guess is not. Field 1 is the Meridian incident id. For this event that is INC-2041. Field 2 is the vendor case id, GC-88421, and the UTC time the case appeared, 01:40 on 27 October 2026. Field 3 is the change id, CHG-4418, and the firmware build, 6.2.14. Field 4 is the node that is sick, vpn-euw-02, and the node that is the published workaround, US-East, which is vpn-use-01 for capacity and vpn-use-02 as its pair. Field 5 is the session count at the moment someone proposes a restart. The runbook number is below 50. If the count is 80, the field says 80 and the restart waits. Field 6 is the client build the desk is telling staff to use, 6.2 or later, and an explicit "not 5.4". Field 7 is the name of the person who may approve a rollback, Chris Okonkwo, and whether that approval is in the change record yet. On the October night it was not. Field 8 is the next time the bridge will speak to staff, in UTC, or the words "no new time".

A bridge that fills those eight fields can hand the incident to the morning without a second outage caused by a missing fact. A bridge that fills them with "see Slack" has not written the note. Slack is the noise around the note. The note is the record. Luis Ortega can read the note to the desk. He does not need the firmware build to answer a salesperson, and he does not read field 4's node names to a caller whose groups are only all-staff. The click path is enough for that caller. The eight fields are for the people whose groups include it-network.

The same note is how a later audit tells a met target from a missed one. INC-2202 is the example to keep beside the sev1, so the habit does not become "every ticket that week was a breach". The Dublin Wi-Fi response was logged at 12:40 UTC. The target was 13:05 UTC. The field for that ticket says met. It does not say missed because the desk was busy. Busy is a reason a target might be missed. It is not a reason to mark a met target as missed. The weekly query is the count. This schedule does not replace the query.

## Schedule 2: renewal questions Helen will actually ask

Helen Cho will not ask the account manager how the product feels. She will ask six questions, and the answers have to be numbers or ids. Question 1: how many sev1 resolve targets were missed since 1 April 2026, and which case ids? October has GC-88421. If the vendor adds a second id, it is written down, not remembered. Question 2: what credit was posted, against which regional fee? The worked EU-West figure in Addendum K is 310 USD for one missed resolve target in a month, 5 percent of 6,200 USD. If no credit was posted, the answer is zero, not "we will look". Question 3: what build is on each node today? A surprise build is a finding even if sessions are held. Question 4: what did the seat check-in say on the true-up date, and does it match 2,311 used against 2,400 owned? A vendor answer of "all healthy" is sent back. Question 5: did any log slice leave Meridian with a ticket comment, a national id, or a token in it? The acceptable answer is no, with the deletion confirmation if a bad slice was sent and then removed. Question 6: is the workaround still the published path, or has Automatic held for 60 minutes so staff can be told to stop selecting US-East?

Those six questions are the renewal conversation. They are also the reason this agreement is long enough to search. A one-page summary that drops the two clocks, the below-50 rule, or the difference between owned seats and used seats will be quoted by someone in a hurry, and the quote will be wrong. Keep the summary if you need one for a slide. Put the six questions on the slide, not a sentence that says the vendor is a partner. Partnership is not a control.

The service desk does not sit in the renewal meeting. Luis sends the count of staff contacts that cited the workaround, so Helen can see whether the article was findable. He does not send ticket comments. Dana does not send a joiner list. Sam Reyes is not invited. A contractor with no groups is not a stakeholder in a seat renewal. If someone argues that he should see the price so he can learn procurement, the answer is that learning starts after the joiner, on documents his groups allow.

## Schedule 3: a worked week, so the clocks stay separate

Take the week of 26 October 2026 as the worked example, and do not generalise it into a rule that every later week looks the same. On 26 October the change window ran from 22:00 to 02:00 UTC. Firmware 6.2.14 went onto vpn-euw-02. On 27 October at 01:15 UTC Meridian opened INC-2041. At 01:40 UTC the vendor case GC-88421 existed, so the vendor's 4-hour resolve target fell at 05:40 UTC. Meridian's own ticket resolve target fell at 05:15 UTC. Both were missed. The response target on the vendor side is 15 minutes from the case, not from the incident. The signed grid that says 75 minutes is the bad digit. It is not this schedule.

Other tickets that week are not the same incident. INC-2188 is Priya's open VPN symptom and stays open. INC-2220 is her other open ticket and its resolve target falls in November, outside the week. INC-2196 is a printer jam. INC-2210 is a loaner request. INC-2218 is an MFA reset for a lost phone. INC-2233 is Marcus Lee's Excel add-in. INC-2202 is the Dublin Wi-Fi password reject that was answered before its response target. A person who adds those tickets into one sentence with GC-88421 will brief Helen badly. The parent incident is INC-2041. The others are the queue around it.

The status page for that week says the VPN is degraded and names US-East. It does not give a clock time. A mail that says the firmware window was 10pm is the scribe error. The window was 22:00 to 02:00 UTC. Staff in Austin, Dublin, London, Frankfurt, and Singapore do not share a wall clock. UTC is the contract clock. A city name is allowed when the sentence is about a person, as in "Tom Brennan was in Dublin". A city name is not a substitute for UTC when the sentence is about a target.

When this week is cited in a later review, cite the query for the breach count and cite this schedule for the ids. If the query and a memory disagree, the query wins. If this schedule and a scan disagree, compare them before you answer. The markdown is the searchable copy. The scan is the picture of the signed agreement. Neither one is a licence to invent an addendum W.

## Schedule 4: how a credit request is written

A credit request is a mail, not a mood. It goes from Helen Cho to the vendor account manager, copied to legal@meridian.example and to Chris Okonkwo. It names the case, the two clocks, and the figure. For October 2026 the mail can be this short: case GC-88421 opened at 01:40 UTC on 27 October; the sev1 resolve target was 05:40 UTC; the target was missed; the region is EU-West; the monthly regional fee is 6,200 USD; the credit is 5 percent, once, which is 310 USD, posted to the next invoice. It does not ask the vendor to roll back 6.2.14. It does not mention a staff member's laptop, a national id, or a token. It does not cite INC-2202, because that response was met and it is not a vendor miss.

If the account manager replies with a different figure, Helen does not accept it in the bridge channel. She asks which invoice line the figure uses. The annual charge is 186,000 USD. The regional split is 74,400, 62,000, and 49,600. A reply that uses a fourth number is a disagreement, and the credit waits. A reply that offers a goodwill credit larger than 310 USD can be accepted only as a signed amendment or as a one-time credit that does not change the 5 percent clause. Goodwill is not a new price.

The service desk never sends this mail. A caller who asks "will we get money back" is told that credits are between the companies and do not change the workaround. The workaround remains Settings, Gateway, US-East, on client 6.2 or later, until the network lead says Automatic has held. A credit does not close INC-2041. A closed incident with an unpaid credit is still a finance task. An open incident with a paid credit is still an engineering task. The two queues do not finish each other.

Luis Ortega keeps a copy of the sent mail in the incident record so the next review does not depend on Helen's inbox. The copy is the mail, not a screenshot of the mail. A screenshot is how a digit becomes 75. The SLA grid already taught that lesson. This schedule does not need a second example.
