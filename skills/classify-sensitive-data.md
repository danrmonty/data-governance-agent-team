# Classify sensitive data

Use this when someone asks whether a field or asset is personal data, PII, sensitive data, special category data, or otherwise sensitive, or when a privacy draft must call out classification. The privacy drafter writes the proposal. The control analyst may use the same checks when a scan hit names a possible class. Neither seat adopts the class.

A question about the class the approved scheme already names is an inquiry. Use [bind one artifact](bind-artifact.md). A request to scan a database, apply a column tag, mask a column, or delete rows is out of scope. Name the data-engineering peer or the bound scanner and stop that part of the work.

## Bind the scheme

1. Cite the approved classification scheme id and version. The scheme says how sensitive an asset is and which handling rules follow.
2. If no approved scheme exists, send the draft back. Do not invent a class, a label, or a handling rule.
3. Cite the adopted regulatory scope, or record that the scope is missing. A statute name is not adopted scope.

Until the scheme draws the line, a draft that needs a distinction among personal data, sensitive data, and special category data is a send-back. Do not guess a stricter or looser class.

## Gather evidence

Use [collect evidence](collect-evidence.md). A source is a citation, a scan output from the bound `scan_output` port, a catalog or lineage citation from a bound port, a peer's published id, or a decision record.

A column name, a description, a product sensitivity label, or an unbound scanner name is a lead. Record the lead. Do not treat it as a class.

These metadata leads may open a check. They do not decide the class:

| Lead | Why it is only a lead |
| --- | --- |
| Name, email, phone, government id, account number, device id | May identify a person. The scheme still names the class |
| Birth date, postal code, IP address, location | May identify a person when linked. Linkage stays unknown until evidence shows it |
| Health, biometric, or other special-category wording | Special category data waits on the scheme and the adopted scope |
| Password, token, key, or other secret | A secret is not sensitive data and not special category data |
| Free-text or notes | The column name may hide personal data. A missing scan does not clear the field |

Do not copy personal data, sample rows, or a free-text dump into the artifact store, a pack, or a prompt. Configure `scan_output` to return approved metadata fields and a redacted excerpt where one is needed. Raw values, samples, credentials, and unapproved free text remain at the source or in the restricted evidence store; they do not enter a prompt merely because the scanner returned them. A missing scan does not infer a class and does not clear a field.

## Propose the class

The proposal records:

- The asset or field id.
- The approved scheme id and version.
- The class the scheme already names, or that the class stays unknown.
- Whether the field is personal data, and whether PII is the scheme's word for that field. The two overlap. They are not synonyms.
- Whether the scheme marks the field as sensitive data. Sensitive data is not a synonym for PII.
- Whether the adopted scope and the scheme name special category data. If either is silent, leave that class unnamed.
- The handling rules the scheme already attaches to that class.
- The regulatory basis the adopted scope already records, or that the basis is missing.
- The evidence ids.
- The leads that were not treated as classes.
- Whether the proposal would change the scheme.

The proposal is not the classification. A scan output that says a column is personal data is a finding. The analyst does not adopt a class from that output. A product label is not the scheme.

If the proposal would change the scheme, send one packet to the program owner. This group does not edit the scheme.

## Never

- Scan a database, profile rows, or run a classifier over stored values.
- Apply, change, or remove a column tag.
- Relabel, mask, or delete stored data.
- Adopt a class, a scheme, or regulatory scope.
- Copy personal data into the artifact store.
