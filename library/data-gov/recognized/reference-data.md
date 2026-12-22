# reference-data

Recognized terms. Shared entity and code-set names. A quality rule note wins where a rule is in force. Building the table that stores a golden record is out of scope. The survivorship standard, once adopted, is a standard.

## Master data

id: master-data
status: recognized
source_terms:
  - Master data

Master data is the shared data about a core entity, such as a customer or a product. The definition of that entity is a glossary or standard concern for this team. Building or blessing the table belongs to the data-engineering peer.

Source: the data-governance term list. This entry records the industry word. It grants no seat, gate, or write.

## Reference data

id: reference-data
status: recognized
source_terms:
  - Reference data

Reference data is a shared code set, such as a country or a status. This team may cite it. It does not publish the code set as a warehouse table.

Source: the data-governance term list. This entry records the industry word. It grants no seat, gate, or write.

## Golden record

id: golden-record
status: recognized
source_terms:
  - Golden record

A golden record is the trusted representation of one entity. It may combine attributes from more than one source. It is not always one surviving source row. The survivorship standard, when adopted, is a standard in this program. The table that stores the record belongs to the data-engineering peer.

Source: the data-governance term list. This entry records the industry word. It grants no seat, gate, or write.

## Survivorship rules

id: survivorship-rules
status: recognized
source_terms:
  - Survivorship rules

Survivorship rules say which source wins for each attribute when master-data values disagree. Adopted as a standard, they are a program-owner promise. Writing them into a pipeline belongs to the data-engineering peer.

Source: the data-governance term list. This entry records the industry word. It grants no seat, gate, or write.
