---
id: derived-metric
label: Derived metric
status: in-force
aliases: []
retired_aliases: []
source_terms:
  - Derived metric
distinguishes:
  - metric-definition
  - certification
---

# Derived metric

## Definition

A derived metric is a metric defined from other metrics.

## Scope in this org

It names every direct input's id and approved version. Those named inputs are its semantic lineage. If an input is uncertified, superseded, or conflicting, if transitive inputs contain a dependency cycle, or pipeline lineage contradicts the named inputs, the derived metric is not certified. A newer input version requires review; it does not recertify the derived metric automatically. The detector records the conflict. The detector does not edit the definition to match the pipeline. Changing an input's definition is a promise on that input, not a silent edit of the derived text.

## Not this term

- A copy that hides its inputs.
- Certification inherited for free.
- A pipeline lineage row used as the definition.

## Source

the governance term list.
