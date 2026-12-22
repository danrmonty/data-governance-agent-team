# Metric governance

The reader is the program owner. The agent report is the Metric supervisor. The full contract is [FIRST-PRINCIPLES.md section 13.4](../FIRST-PRINCIPLES.md#134-metric-governance).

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

The semantic checker records a semantic conflict inside this group. Use [compare definitions](../skills/compare-definitions.md). A pipeline lineage row that contradicts the named inputs is that kind of conflict. A privacy rule or a standard that would change the definition goes through the orchestrator to the cross-domain detector. Neither checker edits the artifact to force a match.

The glossary updater may only propose. Use [draft a glossary term](../skills/draft-glossary-term.md) and [propose a glossary change](../skills/propose-glossary.md). The maintainer reviews the proposal before the librarian versions an entry. A cited definition changes only through the program owner.

Certification waits until the owner is recorded, the critic has passed, evidence is linked, and no conflict is open. The release worker then moves the approved version. Certification is complete at that move. A published number is a separate object and can be absent. When a data-engineering peer is deployed and this program has not published an id, that peer may serve one bootstrap copy. A bootstrap copy is not certification.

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
