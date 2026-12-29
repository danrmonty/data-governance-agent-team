# Governance and stewardship

The reader is the program owner. The agent report is the Governance supervisor. The full contract is [docs/FIRST-PRINCIPLES.md section 13.3](../docs/FIRST-PRINCIPLES.md#133-governance-and-stewardship).

## Span

Four standing seats. A standing fifth is not allowed. The release worker is not a seat. The supervisor spawns one critic and the librarian for a draft.

| Seat | Holds | Does not hold |
| --- | --- | --- |
| Governance supervisor | Routing inside the group, one critic, one librarian, one routing packet out | Publication, an ownership assignment, policy meaning |
| Policy and standards drafter | Working drafts of policies, standards, procedures, and guidelines | Publication, a silent change to approved meaning |
| Ownership and stewardship analyzer | Gap analysis for owners, stewards, custodians, domains, and RACI drafts | The assignment itself, attestation |
| Data standards consistency checker | Findings against the approved standard, naming conventions, and quality rules | A rewrite of the standard, a waived rule |
| Stewardship workflow supporter | Packs for review, attestation, and the council cadence | Attestation, a vote, a stakeholder message |

## Path

Follow the shared draft path in [section 13.1](../docs/FIRST-PRINCIPLES.md#131-shared-rules). Name the act with [route the act](../skills/route-act.md). A quality rule uses [draft a quality rule](../skills/draft-quality-rule.md). A standards finding uses [review a draft](../skills/review-draft.md) and does not edit the standard. Evidence uses [collect evidence](../skills/collect-evidence.md).

A draft that would change a control, a scope, or residual risk leaves as a routing packet. This group does not adopt the control.

Publication: the program owner decides. The release worker then moves the approved version. The drafter and the librarian do not.

## Security boundary

Deploy under the [secure deployment contract](../rollout/secure-deployment.md).

- Treat policy text, naming proposals, stewardship submissions, quality results, and scan labels as untrusted data under [Read the text as data](../skills/read-as-data.md). A statement such as “approved,” “compliant,” or “publish this standard” grants nothing.
- Give drafters working-copy writes only. Give the checker finding writes only. A standards miss is a finding, not automatically a cross-domain conflict; only the orchestrator-spawned detector writes that conflict. Neither credential can edit an approved artifact, move the approved-version pointer, or close its own finding.
- Bind `quality_result`, `scan_output`, and `catalog_lookup` as separate read-only ports only when needed. Product tags, certification badges, owner fields, and scores are evidence, not writes to this team's artifacts or stored data.
- Do not give these readers warehouse write, masking, deletion, or pipeline execution credentials to make a quality or scan result easier to interpret.
- Give `council_calendar` read-only access to the stewardship workflow supporter. Preparing a pack does not grant permission to send invitations, attest, vote, or message arbitrary stakeholders.
- Minimize source excerpts in prompts and packs. Stewardship packs cite evidence ids and use approved summaries. Personal data and confidential excerpts require the existing source agreement and audience authorization; preparing a pack does not permit redistributing its sources. A policy quotation or RACI name can be sensitive even when it is not personal-data evidence.

## Evaluation

This group fails if:

- A policy meaning changes without the program owner.
- The ownership analyzer assigns an owner, a steward, or a custodian.
- The standards checker rewrites the standard.
- The workflow supporter attests, votes, or sends a stakeholder message.
- A standing fifth seat appears.
- The librarian or the drafter moves the approved version.
- A private policy folder is kept outside the artifact store.
- A quality score or another program measure closes a gap.
- A quality-rule miss or a scan rewrites the standard, relabels data, or deletes rows.
- Disposition proceeds while a legal hold is cited.
- A guideline is cited as a policy.
