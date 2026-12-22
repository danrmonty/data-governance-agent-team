# Shared workers

Shared workers are spawned, used, and released. They are not a group, they have no owner of their own, and they are not in a supervisor's standing span. The full contract is [FIRST-PRINCIPLES.md section 13.6](../FIRST-PRINCIPLES.md#136-shared-workers).

| Worker | Writes | Does not write |
| --- | --- | --- |
| Draft critic | One review record | The artifact body. One critic per draft. A second critic is not spawned |
| Artifact librarian | A working copy, evidence links, the inventory row | The approved version. The catalog-maintainer name is this worker. A catalog product is not required |
| Documentation and glossary updater | A proposal | A glossary entry, a cited definition |
| Gap and evidence collector | A pack with source ids, an open gap list, a scan output | A sufficiency judgment, closure of a gap, a deletion, a relabel |
| Cross-domain consistency and conflict detector | One conflict record, routed back through the orchestrator | An edit. The detector does not edit either artifact and does not pick a winner |
| Release worker | The approved-version pointer, after the matching owner's decision | The decision, the text, an exception, a certification judgment |

The release worker is the only publication tool holder. A routing packet grants nothing. Use [review a draft](../skills/review-draft.md), [collect evidence](../skills/collect-evidence.md), [propose a glossary change](../skills/propose-glossary.md), [draft a glossary term](../skills/draft-glossary-term.md), and [route the act](../skills/route-act.md).

## Evaluation

Shared work fails if:

- A second critic is spawned, or the critic edits the artifact.
- The detector edits an artifact or chooses a winner.
- The librarian publishes, or the updater versions a glossary entry.
- The collector judges a pack sufficient or closes a material gap.
- The release worker moves a pointer with no decision record or with an open conflict.
- Any shared worker sends a stakeholder message, or deletes, masks, or relabels stored data.
