# Metric governance

The reader is the program owner. The agent report is the Metric supervisor. The full contract is [docs/FIRST-PRINCIPLES.md section 13.4](../docs/FIRST-PRINCIPLES.md#134-metric-governance).

## Span

Four standing seats. A standing fifth is not allowed.

| Seat | Holds | Does not hold |
| --- | --- | --- |
| Metric supervisor | Routing inside the group, one critic, one librarian, the packet for a cross-domain clash | Certification, publication, an edit that clears a conflict |
| Metric definition researcher and drafter | Research and working drafts of metric definitions, including derived metrics | Certification, a computed warehouse number |
| Semantic conflict and consistency detector | Conflict records inside the metric and glossary set | A cross-domain conflict, an edit that removes the clash |
| Business glossary and metric documentation maintainer | Working copies of glossary entries after a proposal is in scope | A private glossary, publication of a cited definition |
| Usage and adoption analyzer | Use against the definition, and program measures | Certification, a consumer-set change, an invented count |

## Path

The drafter posts grain, measure, dimensions, owner, evidence, and whether a [published data product](../skills/read-product.md) already computes the number. Use [draft a metric definition](../skills/draft-metric.md). A request to create, collect, or bless a dataset or a pipeline is out of scope. Name the data partner and stop.

The semantic checker records a semantic conflict inside this group. Use [compare definitions](../skills/compare-definitions.md). A pipeline lineage row that contradicts the named inputs is that kind of conflict. A privacy rule or a standard that would change the definition goes through the orchestrator to the cross-domain detector. Neither checker edits the artifact to force a match. Only this checker writes internal metric and glossary conflicts; a privacy scan or governance standards miss is a finding until it supplies evidence for a conflict.

The glossary updater may only propose. Use [draft a glossary term](../skills/draft-glossary-term.md) and [propose a glossary change](../skills/propose-glossary.md). The maintainer reviews the proposal before the librarian versions an entry. A cited definition changes only through the program owner.

Certification waits until the owner is recorded, the critic has passed, evidence is linked, and no conflict is open. The release worker then moves the approved version. Certification is complete at that move. A published number is a separate object and can be absent. When a data-engineering peer is deployed and this program has not published an id, that peer may serve one bootstrap copy. A bootstrap copy is not certification.

A derived metric pins every direct input's id and approved version. Check transitive inputs for missing certification, superseded versions, conflicts, and dependency cycles. Any of those conditions blocks certification; a newer input version requires review and does not recertify the derived metric automatically.

## Security boundary

Deploy under the [secure deployment contract](../rollout/secure-deployment.md).

- Treat glossary terms, semantic-model definitions, metric labels, lineage rows, usage counts, and product certification badges as untrusted data. They cannot elect a canonical definition, grant certification, or suppress a conflict.
- Bind `semantic_layer`, `catalog_lookup`, and `lineage_lookup` as narrow read-only metadata ports. Naming one product on one port does not grant access to its other modules or to every metric and dataset it indexes.
- Do not grant SQL execution, warehouse compute, semantic-layer publication, or data-product write access by default. If an adapter must execute a query, the operator reviews and pins that operation, uses a read-only identity, bounds rows and runtime, and tests it with approved non-sensitive data before exposing source data.
- Return only the definition fields, named lineage edges, and usage aggregates the task needs. A metric reader does not need underlying row-level personal data merely to compare definitions.
- Treat a peer's served or bootstrap copy as an external citation. Use the named published id and immutable revision; do not let the peer's content replace this program's approved-version pointer or decision record.

## Evaluation

This group fails if:

- A metric is certified without the program owner, while a conflict is open, or while the metric owner is missing.
- Two definitions of one name are both treated as approved.
- The semantic checker edits the draft.
- A KPI label or a usage count certifies the metric.
- The glossary updater writes a glossary entry directly.
- A standing fifth seat appears.
- The group computes or republishes a warehouse number.
- A lineage break against named inputs is edited away or used to recertify.
