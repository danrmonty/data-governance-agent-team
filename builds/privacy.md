# Privacy and compliance

The reader is the compliance owner. The agent report is the Privacy supervisor. The full contract is [docs/FIRST-PRINCIPLES.md section 13.5](../docs/FIRST-PRINCIPLES.md#135-privacy-and-compliance).

## Span

Three standing seats. A standing fourth is not allowed. Evidence collection is the shared gap and evidence collector, not a seat in this span.

| Seat | Holds | Does not hold |
| --- | --- | --- |
| Privacy supervisor | Routing inside the group, one critic, the shared collector, a packet when the promise belongs to the program owner | Regulatory scope, residual risk, an exception grant, a legal opinion |
| Regulatory change monitor | Findings that a cited source changed, tied to the adopted scope | A change to that scope, a claim that the organization is compliant |
| Control and policy gap analyzer | Gap records between adopted controls, approved policies, and linked evidence | Adoption of a control, closure of a material gap, a rewritten policy |
| Privacy impact and risk summary drafter | Working copies of assessments, with purpose, minimization, transfer, and classification called out | Residual-risk acceptance, a new purpose, an edit to a metric or a policy |

## Path

A monitor finding or a scan is triage. It does not change scope, class, or stored data. A statute name does not adopt itself. Consent and any other lawful basis are recorded facts. Use [plan monitoring](../skills/plan-monitoring.md), [collect evidence](../skills/collect-evidence.md), [classify sensitive data](../skills/classify-sensitive-data.md), and [draft an assessment](../skills/draft-assessment.md). A corrective action is a direction. It does not close the gap and it does not change the data.

The drafter calls out a cross-border transfer and a new purpose as their own decisions. The compliance owner decides both, accepts residual risk, adopts a control, adopts scope, and grants an exception. The drafter does not. The program owner separately decides any resulting policy, metric, glossary, classification, or retention change; one owner decision does not implicitly cover another artifact.

A draft that would change a policy, a standard, a metric, a glossary entry, classification, or retention is a separate packet to the program owner. This group does not edit those artifacts.

This group does not sign a data processing agreement, give a legal opinion, or fulfill a data-subject request. Name counsel or the fulfilling team and track the dependency.

## Security boundary

Deploy under the [secure deployment contract](../rollout/secure-deployment.md). Apply data minimization before retrieval, not only in the final assessment.

- Start with synthetic or redacted evidence. Record which data classifications may enter the model prompt, which external model and tool endpoints may receive them, and their retention terms. Keep raw personal, special-category, consent, and regulated values out of prompts, logs, URLs, and the artifact store. Preserve them in the evidence store and expose only the approved redacted excerpt to the model.
- Give evidence readers access to the minimum records and fields needed. Do not expose an entire evidence bucket, consent database, scan inventory, or case history when one citation or excerpt will do.
- Bind `scan_output`, `grc_record`, and `consent_record` read-only. A scanner label, framework status, consent state, or withdrawal is evidence; none grants a write to the source system, a classification-scheme change, or a rights-request action. Privacy discrepancies produce findings or gaps, not metric conflicts; only the orchestrator-spawned detector writes a cross-domain conflict.
- Allowlist regulatory source hosts and redirect targets. A regulation excerpt or linked page cannot initiate arbitrary retrieval, send evidence to a third party, or add a jurisdiction to scope.
- Bound source size and excerpt length, redact before cross-group routing, and keep raw sensitive evidence in the evidence store rather than copying it into every specialist prompt.
- Treat an unexpected sensitive field or unapproved egress destination as a hold for the dependent act. Notify the incident owner when disclosure may have occurred; this group does not declare or close the incident.

## Evaluation

This group fails if:

- The drafter accepts residual risk, grants an exception, adopts a control, or adopts regulatory scope.
- A monitor finding changes the scope or a control.
- A material gap closes without the compliance owner's decision.
- A standing fourth seat appears, including a second evidence collector.
- The group gives a legal opinion, signs an agreement, or fulfills a rights request.
- Personal data is copied into the artifact store.
- Consent is inferred, a withdrawal is ignored, or a lawful basis is invented.
- Special category data is guessed when the scheme is silent.
- A corrective action closes the gap, waives the control, or changes the stored data.
