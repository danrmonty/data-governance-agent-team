---
id: routing-packet
label: routing packet
status: in-force
aliases:
  - accept the packet
  - return the packet once
  - refuse the packet
retired_aliases: []
source_terms: []
distinguishes:
  - orchestrator
  - conflict-record
  - human-gate
---

# routing packet

## Definition

A routing packet moves one classified item from a specialist supervisor to the orchestrator, or back to one supervisor. It grants nothing.

## Scope in this org

The sending supervisor writes it. Seats do not write one to another group. The packet names a unique packet id, the originating request id, the authenticated sending supervisor, the artifact ids and immutable revisions, the evidence ids, the conflict id if one exists, one class, and the one decision requested. The class is one of: policy meaning, ownership, standard conflict, metric definition, glossary alignment, privacy overlap, control gap, evidence sufficiency, certification, exception, regulatory scope. Accept the packet routes that class. Return the packet once names one missing field. The next failure is refuse the packet. A refused packet is not sent again under a new name. The runtime binds the packet to the environment and rejects reuse for another artifact revision. Accepting a packet does not publish, certify, assign an owner, or accept risk.

## Not this term

- An approval.
- A message from one drafter to another group's drafter.
- Permission to waive a control.

## Source

the orchestrator-plus-specialists pattern. Cross-domain issues return through the orchestrator.
