# Vocabulary library

The [registry](registry.md) lists every label this team may use. Resolve a label before a plan, a record, a prompt, or a tool call.

## Two statuses

**In force.** A term a build uses as a duty, a gate, a write, or a banned synonym. Governance files are `library/data-gov/in-force/<id>.md`. Shared notes use `library/in-force/<id>.md`. The scope note is the local meaning.

**Recognized.** A term from the term list that an agent may need to read. A recognized term does not create a seat, a gate, or a write. Entries live in `library/data-gov/recognized/`.

## Precedence

1. The in-force scope note is the local meaning. The industry sentence applies only where that note is silent.
2. The [orchestrator build](../builds/orchestrator.md), the [governance build](../builds/governance.md), the [metric build](../builds/metrics.md), the [privacy build](../builds/privacy.md), and the [shared-worker build](../builds/shared.md) assign duties. A recognized term does not assign a seat. A skill does not assign a seat.
3. If a build or a skill conflicts with a scope note, stop the affected action. The orchestrator records the conflict. The responsible owner resolves it.
4. Retired labels are in [retired-labels.md](retired-labels.md).

## What this library does not do

The library does not install a catalog, a metric store, a GRC tool, or a consent platform. It does not add a seat because a word appears on the term list. It does not adopt a statute because the statute is named.

## Validate

From the repository root, after [setup](../README.md#run-the-checks):

```bash
python3 library/check_coverage.py
```

Exit 0 means every source bullet has one owner, every id is unique, and every registry row opens the right file.
