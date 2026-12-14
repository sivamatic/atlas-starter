---
id: time-evidence
title: Clock provenance at the regional collector
kind: spec
owner: sre
version: '2.0'
effective: '2026-12-01'
status: current
supersedes: ''
acl: engineering
render:
- md
- pdf
- wiki-html
defects: []
---
## Decision
Current exporters write UTC with Z or an explicit offset. The legacy forwarder has a wall clock with no declared timezone. Its server label is not a timezone guarantee.

## Controls
Do not silently treat an offsetless event as UTC. Compare an independent deploy ID or an offset-bearing gateway event before ordering it. If two orders still fit the evidence, report the ambiguity.

## Handoff
Keep the original string next to the normalized instant and confidence flag. UTC incident start is a dashboard-confirmed impact time, not necessarily the alert delivery timestamp.

## Decision at the desk
Suppose a legacy line says 01:14 and a release controller says 09:12Z. Without the legacy offset, their text ordering proves nothing. An exact release ID in both streams can link the rows, but it does not make the legacy timestamp precise. Use the controller's recorded instant for the deployment. If the legacy message lacks a matching identifier, preserve it as supporting evidence without assigning a minute to the causal timeline. At review, list unresolved clock gaps explicitly so a reader can separate observed order from inferred order. The collector owner, not the model, supplies a missing timezone mapping. Retain a clock correction as a new observation, not as a silent replacement for the source string.
