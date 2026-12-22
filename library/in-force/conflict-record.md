---
id: conflict-record
label: conflict record
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - consistency-detector
  - metric-consistency
  - routing-packet
---

# conflict record

## Definition

A conflict record says two artifacts, or an artifact and a rule, cannot both be treated as approved.

## Scope in this org

The cross-domain consistency detector writes it for a conflict that crosses groups. A group's own checker writes it for a conflict inside that group. Nobody edits an artifact to hide the conflict. Publication, certification, and gap closure wait until the matching owner records a decision. The orchestrator routes a cross-domain conflict back to the supervisors it names. It does not pick a winner.

## Not this term

- A quiet edit that removes the clash.
- An approval.
- A maturity score.

## Source

the consistency-checking duty in the team design.
