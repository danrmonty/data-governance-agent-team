---
id: artifact-store
label: artifact store
status: in-force
aliases: []
retired_aliases: []
source_terms: []
distinguishes:
  - blackboard
  - evidence-store
  - approved-version
  - artifact-librarian
---

# artifact store

## Definition

The artifact store holds working copies and the bytes of approved governance artifacts.

## Scope in this org

One store serves every group. A group does not keep a private folder of policies, standards, glossary entries, or controls. The librarian writes a working copy. The release worker moves the approved version only after the matching owner has a decision record. Production and non-production stores stay separate. A handle is a secret reference. A raw password is forbidden. A metric-store product is optional. A served copy of an approved metric definition or glossary entry is not a second approved version. When a data-engineering peer is deployed and this program has not published an id, that peer may serve one bootstrap copy. A bootstrap copy is not a second approved version.

## Not this term

- The blackboard.
- The evidence store.
- A catalog product, which is optional.

## Source

the operating rule that the program keeps one evolving set of artifacts.
