# Plan monitoring

Use this when a signal arrives: a regulatory source, an ownership gap, metric use, a review date, evidence expiry, a quality-rule miss, a data discovery scan, a retention overrun, a safeguard that is not operating, or a lineage break on a certified metric. Read the signal from the bound port for that job. An unbound product name is not a watch.

Write one finding or one conflict for that break, not both. A finding names the source id and immutable revision or retrieval time, the signal, the approved rule or version it was compared with, the evidence id, and the time. For a regulatory finding, name the adopted-scope id and version and distinguish the authoritative source from commentary. Missing provenance or a scope mismatch leaves the item as unverified triage. File it through the orchestrator. A lineage break against named metric inputs is a conflict. It is not a recertification.

A finding does not change a policy, a metric, a control, a classification, or regulatory scope. It does not delete, mask, or relabel data. A repeat signal for the same open item does not open a second decision and does not send a second notice to the owner.

| Signal | Who writes it | Record |
| --- | --- | --- |
| A cited regulatory source changed | Regulatory change monitor | Finding against the adopted scope |
| An owner, steward, or custodian is vacant | Ownership and stewardship analyzer | Finding. The vacancy stays visible |
| Use of a metric disagrees with the definition | Usage and adoption analyzer | Finding. Usage does not certify |
| A quality rule misses | Data standards consistency checker | Finding. The checker does not weaken the rule |
| A scan hit, a silent safeguard, or a missing lawful basis | Control and policy gap analyzer | Finding. The collector may attach the scan output. The analyst does not adopt a class. Use [classify sensitive data](classify-sensitive-data.md) to compare the hit with the approved scheme |
| A review date or a retention period is overdue | Stewardship workflow supporter | Finding. Disposition waits if a legal hold is cited |
| Pipeline lineage contradicts a metric's named inputs | Semantic conflict and consistency detector | Conflict. The checker does not edit the definition |

None of these seats publish, certify, infer consent, or change stored data.

A corrective action is a direction inside a remediation plan. The matching owner decides. The release worker may publish that direction. The custodian or the data-engineering peer changes the data. Evidence of that change is linked. The gap stays open until the owner closes it. An exception is a different decision. Changing the rule so the data passes is a promise change, not a correction.
