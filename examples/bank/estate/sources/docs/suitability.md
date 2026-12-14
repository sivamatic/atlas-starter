---
id: suitability
title: "Suitability Assessment Policy (MiFID II & MAS)"
kind: policy
owner: advice-standards
version: "4.0"
effective: "2026-08-14"
status: current
supersedes: "suitability-2023"
acl: advisors-all
render: [md, wiki-html, pdf]
defects: [D-030, D-021]
---

## When it is required
Complete a suitability assessment before you recommend any investment product, including mutual funds, ETFs, bonds, discretionary portfolio mandates and structured notes. Standard cash deposits like the Fixed Saver and 60-Day Notice Saver do not need a suitability assessment, though advisors must still verify product eligibility, explain early withdrawal penalties, and apply vulnerable-client safeguards.

Suitability applies to every personal recommendation under MiFID II (Article 25(2)) for EU clients and MAS FAA-N16 for Singapore/APAC clients, whether the recommendation is to buy, sell, switch or hold an investment product. Execution-only orders placed directly by the client without advisor input are governed by the appropriateness test rather than suitability.

### Supervisory checklist — Section 1
Before closing the client file under 'When it is required', the advisor must verify that CRM fields `suitability_done`, `rpq_completed_at`, `vulnerable_flag`, and `call_recording_id` (for remote advice) are populated accurately. Compliance quality-assurance reviewers test these exact fields during quarterly thematic audits across EU (CSSF / BaFin / AMF) and APAC (MAS) desks. Any exception requires a written rationale signed by the desk head prior to trade settlement.

## Risk profile questionnaire
The risk profile questionnaire (RPQ) is valid for 24 months, or until the client reports a major life change such as retirement, a new dependant, divorce, job loss or a large inheritance. Record the answers in the advice system before the meeting ends.

If a client's RPQ has expired (older than 24 months) or is missing, the advisor must complete a fresh RPQ before making any investment recommendation. The five Corvane risk profiles are: Conservative (capital preservation, max 15% equity), Balanced (moderate growth, 40–60% equity), Growth (long-term capital appreciation, 65–85% equity), Aggressive (high volatility tolerance, up to 100% equity/alternatives), and Unassessed (no investment advice permitted).

Advisors must never coach a client's RPQ answers to fit a desired product. Any upward jump of two or more risk bands (for example, from Conservative to Growth) triggers an automatic supervisor review before order execution.

### Supervisory checklist — Section 2
Before closing the client file under 'Risk profile questionnaire', the advisor must verify that CRM fields `suitability_done`, `rpq_completed_at`, `vulnerable_flag`, and `call_recording_id` (for remote advice) are populated accurately. Compliance quality-assurance reviewers test these exact fields during quarterly thematic audits across EU (CSSF / BaFin / AMF) and APAC (MAS) desks. Any exception requires a written rationale signed by the desk head prior to trade settlement.

## Vulnerable clients
If a client shows signs of vulnerability, such as confusion, bereavement, serious illness, cognitive decline, low financial literacy or pressure from a third party, pause the advice, offer a second meeting and log a vulnerability flag in CRM. Never complete a sale in the same meeting.

Invite the client to bring a trusted family member, carer or independent adviser to the follow-up meeting, while ensuring the client's own wishes remain central and free from coercion. Provide a plain-English written summary of all options and give the client at least 48 hours to reflect before proceeding.

### Supervisory checklist — Section 3
Before closing the client file under 'Vulnerable clients', the advisor must verify that CRM fields `suitability_done`, `rpq_completed_at`, `vulnerable_flag`, and `call_recording_id` (for remote advice) are populated accurately. Compliance quality-assurance reviewers test these exact fields during quarterly thematic audits across EU (CSSF / BaFin / AMF) and APAC (MAS) desks. Any exception requires a written rationale signed by the desk head prior to trade settlement.

## Knowledge, experience and financial situation
A valid suitability assessment evaluates four mandatory pillars: (1) investment objectives and time horizon, (2) risk tolerance and willingness to bear losses, (3) financial situation including capacity for loss (net liquid assets, regular income, liabilities and emergency cash buffer of at least 6 months' expenses), and (4) knowledge and experience with the relevant asset class.

Capacity for loss overrides stated risk appetite. Even if a client claims an Aggressive appetite, an advisor must not recommend a capital-at-risk structured note if losing 25% of the invested sum would impair the client's ability to meet essential living expenses within 3 years.

### Supervisory checklist — Section 4
Before closing the client file under 'Knowledge, experience and financial situation', the advisor must verify that CRM fields `suitability_done`, `rpq_completed_at`, `vulnerable_flag`, and `call_recording_id` (for remote advice) are populated accurately. Compliance quality-assurance reviewers test these exact fields during quarterly thematic audits across EU (CSSF / BaFin / AMF) and APAC (MAS) desks. Any exception requires a written rationale signed by the desk head prior to trade settlement.

## Suitability report and ex-ante cost disclosure
Before the client confirms an investment order, the advisor must issue a written Suitability Report explaining why the recommended product matches the client's objectives, risk profile, time horizon and capacity for loss, together with an ex-ante costs-and-charges illustration showing product OCF, entry/exit fees, advisory fees and cumulative impact on return over 1, 3 and 5 years.

For telephone advice calls (`sop-mifid-call-recording`), the advisor may obtain the client's explicit consent to receive the Suitability Report immediately after the transaction only if the client wishes to execute without delay and the advisor reads the key risk and cost disclosures aloud on the recorded line.

### Supervisory checklist — Section 5
Before closing the client file under 'Suitability report and ex-ante cost disclosure', the advisor must verify that CRM fields `suitability_done`, `rpq_completed_at`, `vulnerable_flag`, and `call_recording_id` (for remote advice) are populated accurately. Compliance quality-assurance reviewers test these exact fields during quarterly thematic audits across EU (CSSF / BaFin / AMF) and APAC (MAS) desks. Any exception requires a written rationale signed by the desk head prior to trade settlement.

## Switching and churning controls
Recommending a switch from one fund or structured note to another requires a documented cost-benefit analysis demonstrating that the expected benefits of the switch outweigh total switching costs (exit fees, entry fees, bid-ask spreads and tax consequences). Compliance audits 100% of switches where total switching costs exceed 1.50% of the switched amount or where a client switches more than twice in 12 months.

### Supervisory checklist — Section 6
Before closing the client file under 'Switching and churning controls', the advisor must verify that CRM fields `suitability_done`, `rpq_completed_at`, `vulnerable_flag`, and `call_recording_id` (for remote advice) are populated accurately. Compliance quality-assurance reviewers test these exact fields during quarterly thematic audits across EU (CSSF / BaFin / AMF) and APAC (MAS) desks. Any exception requires a written rationale signed by the desk head prior to trade settlement.

## Sustainability preferences (EU SFDR / MiFID II)
For EU clients, advisors must capture sustainability preferences during the RPQ: minimum proportion of EU Taxonomy-aligned investments, minimum proportion of SFDR sustainable investments, and whether Principal Adverse Impacts (PAIs) are considered. If no shelf product matches the client's exact sustainability criteria, the advisor must document the gap and obtain explicit client confirmation before adapting the preference.

### Supervisory checklist — Section 7
Before closing the client file under 'Sustainability preferences (EU SFDR / MiFID II)', the advisor must verify that CRM fields `suitability_done`, `rpq_completed_at`, `vulnerable_flag`, and `call_recording_id` (for remote advice) are populated accurately. Compliance quality-assurance reviewers test these exact fields during quarterly thematic audits across EU (CSSF / BaFin / AMF) and APAC (MAS) desks. Any exception requires a written rationale signed by the desk head prior to trade settlement.

## Product governance and target market
Every product on the Corvane Approved Shelf has a defined Positive Target Market and Negative Target Market. Advisors must never recommend a product to a client who falls inside its Negative Target Market (for example, recommending an illiquid 5-year autocallable note to a client with a 1-year liquidity horizon). Exceptions are prohibited.

### Supervisory checklist — Section 8
Before closing the client file under 'Product governance and target market', the advisor must verify that CRM fields `suitability_done`, `rpq_completed_at`, `vulnerable_flag`, and `call_recording_id` (for remote advice) are populated accurately. Compliance quality-assurance reviewers test these exact fields during quarterly thematic audits across EU (CSSF / BaFin / AMF) and APAC (MAS) desks. Any exception requires a written rationale signed by the desk head prior to trade settlement.

## Record keeping and supervisory sampling
All suitability assessments, RPQ responses, KID delivery logs, Suitability Reports and call recordings must be retained for a minimum of 5 years (7 years for Luxembourg and Singapore private banking mandates). Desk heads review a random 10% sample of retail advice files and 100% of vulnerable-client and high-value (> 250,000 EUR) advice files every month.

### Supervisory checklist — Section 9
Before closing the client file under 'Record keeping and supervisory sampling', the advisor must verify that CRM fields `suitability_done`, `rpq_completed_at`, `vulnerable_flag`, and `call_recording_id` (for remote advice) are populated accurately. Compliance quality-assurance reviewers test these exact fields during quarterly thematic audits across EU (CSSF / BaFin / AMF) and APAC (MAS) desks. Any exception requires a written rationale signed by the desk head prior to trade settlement.

## Consequences of non-compliance
Recommending an investment product without a valid suitability assessment, coaching RPQ responses, or completing a sale to a vulnerable client in the same meeting is a serious conduct breach. Compliance will escalate confirmed breaches to the Conduct Committee, require client remediation/redress where appropriate, and record the breach in the advisor's annual certification file.

### Supervisory checklist — Section 10
Before closing the client file under 'Consequences of non-compliance', the advisor must verify that CRM fields `suitability_done`, `rpq_completed_at`, `vulnerable_flag`, and `call_recording_id` (for remote advice) are populated accurately. Compliance quality-assurance reviewers test these exact fields during quarterly thematic audits across EU (CSSF / BaFin / AMF) and APAC (MAS) desks. Any exception requires a written rationale signed by the desk head prior to trade settlement.
