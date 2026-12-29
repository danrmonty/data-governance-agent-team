---
id: release-worker
label: release worker
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - approved-version
  - artifact-librarian
  - human-gate
---

# release worker

## Definition

The release worker is the only role that moves an approved version.

## Scope in this org

The worker runs after the matching owner's decision record exists, the evidence ids are linked, the critic has passed, and no conflict record is open. During a refused decision the worker does not move the pointer. The worker does not decide the publication and does not edit the text. No other role holds the publication tool.

## Not this term

- The librarian's working-copy write.
- The owner's decision.
- A drafter publishing their own text.

## Source

separation of duty in section 2.3 of docs/FIRST-PRINCIPLES.md.
