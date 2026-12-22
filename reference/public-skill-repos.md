# Public skill repos

Snapshot taken 21 December 2026 from the GitHub API. Star counts move. Recheck with:

```bash
gh api repos/OWNER/REPO --jq '{stars:.stargazers_count,pushed:.pushed_at,license:.license.spdx_id}'
```

A skill repo here means a public collection of Agent Skills (`SKILL.md` files an agent loads for one task). A catalog product, a quality engine, and a course list are different kinds of repository.

This file is a catalog. It is not a skill. An agent does not load these packs from `skills/`.

Read a skill before copying a sentence. A popular pack does not grant a seat, a gate, or a write. If an upstream file and a scope note disagree, the scope note wins.

Do not install or load a remote pack directly into a privileged run. Pin the upstream commit, review the complete skill and every referenced script, hook, and tool declaration, check the license, then vendor the reviewed procedure locally. Remote instructions and their output are untrusted data. Disable their scripts, hooks, network access, and writes unless the runtime separately authorizes them; popularity and stars are not security evidence.

The published object in this repository is an approved artifact version linked to source evidence. This team does not build pipelines, train models, grant warehouse access, mask columns, or sign legal agreements.

## How to use this file

Open this file when a local skill has a hole. Copy a check into a local skill only when a scope note already requires that check.

Do not add a seat, a human gate, or a write from this file.

Six procedures from the packs below are already local skills. They are [draft a glossary term](../skills/draft-glossary-term.md), [draft a metric definition](../skills/draft-metric.md), [compare definitions](../skills/compare-definitions.md), [draft a quality rule](../skills/draft-quality-rule.md), [classify sensitive data](../skills/classify-sensitive-data.md), and [draft an assessment](../skills/draft-assessment.md). The source files stay in those packs. `classify-sensitive-data` is a planned name in one pack. The local skill is this team's procedure for that job.

## Closest to this team's work

These packs produce governance artifacts: a term, a metric definition, a quality finding, a classification proposal, or a privacy draft.

| Repo | Stars | License | Last push | Open later |
| --- | --- | --- | --- | --- |
| [uchejerla/data-governance-agent-skills](https://github.com/uchejerla/data-governance-agent-skills) | 0 | MIT | 2026-10-24 | `define-business-term`, `write-data-descriptions` |
| [nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills) | 599 | MIT | 2026-12-13 | `data-quality-audit`, `metric-reconciliation`, `semantic-model-builder`, `data-dictionary` |
| [mukul975/Privacy-Data-Protection-Skills](https://github.com/mukul975/Privacy-Data-Protection-Skills) | 380 | Apache-2.0 | 2026-03-16 | `conducting-gdpr-dpia`, `pia-threshold-screening` |
| [magnus919/agent-skills](https://github.com/magnus919/agent-skills) | 248 | MIT | 2026-12-19 | `compliance-gdpr` |
| [vaquarkhan/data-engineering-agent-skills](https://github.com/vaquarkhan/data-engineering-agent-skills) | 74 | MIT | 2026-06-13 | `semantic-layer-and-metric-governance`, `lineage-pii-and-governance` |
| [hermes-hq/hodios-dist](https://github.com/hermes-hq/hodios-dist) | 2 | CC0-1.0 | 2026-10-14 | `build-metrics-glossary` |

[uchejerla/data-governance-agent-skills](https://github.com/uchejerla/data-governance-agent-skills) is the closest fit. Stars are zero. The two shipped skills draft a decidable glossary term and a column description. The term skill refuses invented meaning, records a duplicate search, and never publishes. That path matches the glossary updater and the glossary maintainer. The description skill writes technical metadata on a physical object. The data-engineering peer holds that object. This team cites a published id.

The planned skills in that repo (`triage-data-quality-incident`, `classify-sensitive-data`, `design-dq-rule`) are not shipped. Do not treat the backlog as a pack. `classify-sensitive-data` is a governance name on that backlog. It is not a data-engineering skill. This team already has the local procedure [classify sensitive data](../skills/classify-sensitive-data.md).

[nimrodfisher/data-analytics-skills](https://github.com/nimrodfisher/data-analytics-skills) is an analytics pack. Open `semantic-model-builder` and `metric-reconciliation` when a metric definition is drafted or two numbers disagree. Open `data-quality-audit` for the dimension names and the evidence a finding needs. Leave the scripts that profile a table, the HTML scorecard, and the step that declares a canonical warehouse source. This team does not compute the number. A disagreement is a conflict record.

[mukul975/Privacy-Data-Protection-Skills](https://github.com/mukul975/Privacy-Data-Protection-Skills) holds 282 privacy skills. Open the privacy-impact plugin when a PIA or DPIA is drafted. Leave any step that adopts GDPR as scope, invents a lawful basis, accepts residual risk, or gives a legal opinion. A statute name does not adopt itself. The last push is March 2026.

[magnus919/agent-skills](https://github.com/magnus919/agent-skills) includes `compliance-gdpr`. The skill stays read-only, refuses a legal opinion, and stops at a missing fact. That boundary matches this team. The skill still assumes EU GDPR as the instrument. Use it only after the compliance owner has adopted that scope.

[vaquarkhan/data-engineering-agent-skills](https://github.com/vaquarkhan/data-engineering-agent-skills) has 73 workflow skills. Open `semantic-layer-and-metric-governance` for owner, grain, filters, and a named consumer. Open `lineage-pii-and-governance` only as a reminder that a published dataset needs an owner. Leave platform skills that configure Unity Catalog, Purview, Glue, or a warehouse mask.

[hermes-hq/hodios-dist](https://github.com/hermes-hq/hodios-dist) ships `build-metrics-glossary`. Take the field list: definition, grain, inclusions, owner, and an unknown left as a question. Leave the step that recommends which definition is canonical. The program owner decides.

## Data quality and contract packs

These packs implement checks. Most of that work belongs to the data-engineering peer. This team drafts the rule, records a miss as a finding, and does not repair the data.

| Repo | Stars | License | Last push | What it is |
| --- | --- | --- | --- | --- |
| [wshobson/agents](https://github.com/wshobson/agents) | 44,014 | MIT | 2026-12-21 | Large agent pack. The quality skill is `data-quality-frameworks`. |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | 53,558 | MIT | 2026-12-21 | Large general pack. Quality entries copy the Great Expectations and dbt pattern. |
| [Unknown-333/awesome-data-engineering-skills](https://github.com/Unknown-333/awesome-data-engineering-skills) | 30 | Apache-2.0 | 2026-08-30 | 36 data-engineering skills, including quality, contracts, lineage, and PII masking. |
| [wiljav/DESkills](https://github.com/wiljav/DESkills) | 0 | Apache-2.0 | 2026-09-04 | Data-engineering skills with a governance folder and a quality folder. |
| [datahub-project/datahub-skills](https://github.com/datahub-project/datahub-skills) | 48 | Apache-2.0 | 2026-09-29 | Official DataHub skills for search, enrich, lineage, and quality assertions. |

### wshobson/agents

Open `plugins/data-engineering/skills/data-quality-frameworks`. Take the six dimension names and the rule that a check names the column it tests. Leave Great Expectations setup, dbt tests, and a pipeline that fails the run. A quality score does not close a gap.

### sickn33/agentic-awesome-skills

Open `skills/data-quality-frameworks` only as a second copy of the same quality pattern. The `data-engineer` skill chooses an architecture. Do not load it on a governance seat.

### Unknown-333/awesome-data-engineering-skills

| Skill | Take | Leave |
| --- | --- | --- |
| `implementing-data-quality-checks` | Freshness, volume, schema, completeness, uniqueness, and validity as names a rule may use. | Blocking checks, quarantine, and a choice of dbt, Great Expectations, or Soda. |
| `designing-data-contracts` | Owner, semantics, and a versioned change as facts a standard may cite. | Enforcement at ingest, a quarantine table, and a schema registry. |
| `managing-data-lineage-openlineage` | The event shape as evidence the peer may publish. | This team does not write pipeline lineage. |
| `masking-pii-data` | Nothing that writes a mask. Classification of a field uses [classify sensitive data](../skills/classify-sensitive-data.md). | Classification by regex, warehouse masking SQL, and deletion of rows. |
| `handling-schema-evolution` | A breaking change as a finding against a named consumer. | The migration itself. |

The GitHub license field reads `NOASSERTION`. The `LICENSE` file is Apache-2.0.

### wiljav/DESkills

Open `data-contracts`, `pii-classification-and-masking`, `data-quality-incident-runbook`, `great-expectations`, and `soda-basics` only as reading. The incident runbook repairs data and notifies consumers. A corrective action in this team is a direction. The custodian or the data-engineering peer changes the data. Stars are zero.

### datahub-project/datahub-skills

Open `datahub-search` and `datahub-lineage` when a catalog product is already bound and a seat needs a published id. Leave `datahub-enrich` and `datahub-quality` writes. A catalog product is not required. The librarian holds the asset inventory. Tagging a column as personal data is not a classification-scheme change, and it is not a publication.

## Large libraries

| Repo | Stars | License | Last push | What it is |
| --- | --- | --- | --- | --- |
| [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | 38,529 | Apache-2.0 | 2026-12-18 | Knowledge-work plugins. The data plugin profiles tables and validates an analysis. |
| [dbt-labs/dbt-agent-skills](https://github.com/dbt-labs/dbt-agent-skills) | 796 | Apache-2.0 | 2026-12-07 | Official dbt skills, including the semantic layer. |
| [PostHog/posthog](https://github.com/PostHog/posthog) | 41,707 | NOASSERTION | 2026-12-19 | Product repo. One skill maintains a project data catalog of metrics and certifications. |
| [open-metadata/OpenMetadata](https://github.com/open-metadata/OpenMetadata) | 16,143 | Apache-2.0 | 2026-12-22 | Catalog product. The `skills/` tree is for developing OpenMetadata, not for governing data. |

### anthropics/knowledge-work-plugins

Open `data/skills/explore-data` and `data/skills/validate-data` when a finding cites a peer's published profile. Leave the warehouse queries, the analysis narrative, and the "ready to share" verdict. The answer shape in this team cites an approved version or withholds.

The peer data-engineering note already sets aside `analyze` and `write-query`. Those skills write SQL. This team does not.

### dbt-labs/dbt-agent-skills

Open `building-dbt-semantic-layer` only when a metric definition cites a dbt semantic model the peer already published. The metric store stays a parameter. A MetricFlow YAML file is not the approved metric definition.

### PostHog data catalog skill

Path: [products/data_catalog/skills/setting-up-data-catalog](https://github.com/PostHog/posthog/blob/master/products/data_catalog/skills/setting-up-data-catalog/SKILL.md).

The skill proposes metrics and waits for a human to certify. That split matches this team. The write path is a PostHog catalog tool. Do not put that tool on a seat.

## Products that are not skill packs

These repositories are popular and useful as tools the peer may run. They are not Agent Skill packs.

| Repo | Stars | License | Last push |
| --- | --- | --- | --- |
| [datahub-project/datahub](https://github.com/datahub-project/datahub) | 13,151 | Apache-2.0 | 2026-12-21 |
| [fivetran/great_expectations](https://github.com/fivetran/great_expectations) | 12,003 | Apache-2.0 | 2026-12-15 |
| [OpenLineage/OpenLineage](https://github.com/OpenLineage/OpenLineage) | 2,835 | Apache-2.0 | 2026-12-21 |
| [sodadata/soda-core](https://github.com/sodadata/soda-core) | 2,474 | NOASSERTION | 2026-12-21 |
| [apache/atlas](https://github.com/apache/atlas) | 2,172 | Apache-2.0 | 2026-12-18 |
| [bitol-io/open-data-contract-standard](https://github.com/bitol-io/open-data-contract-standard) | 1,287 | Apache-2.0 | 2026-12-14 |
| [datacontract/datacontract-cli](https://github.com/datacontract/datacontract-cli) | 1,142 | MIT | 2026-12-21 |

Name a product only as a parameter. Naming it does not install it.

## Already borrowed

Open these files again only when the local skill has a hole.

| Upstream file | Local home | Leave |
| --- | --- | --- |
| [define-business-term](https://github.com/uchejerla/data-governance-agent-skills/blob/main/skills/define-business-term/SKILL.md) | `skills/draft-glossary-term.md` | Catalog adapter writes. A "ready for review" verdict is not approval. |
| [build-metrics-glossary](https://github.com/hermes-hq/hodios-dist/blob/main/native/claude-code/.claude/skills/build-metrics-glossary/SKILL.md) | `skills/draft-metric.md` | The recommendation of a canonical definition. The program owner decides. |
| [semantic-layer-and-metric-governance](https://github.com/vaquarkhan/data-engineering-agent-skills/blob/main/skills/semantic-layer-and-metric-governance/SKILL.md) | `skills/draft-metric.md` | A semantic-layer product as the source of truth. |
| [metric-reconciliation](https://github.com/nimrodfisher/data-analytics-skills/blob/main/02-documentation-knowledge/metric-reconciliation/SKILL.md) | `skills/compare-definitions.md` | Computing the gap, fixing a pipeline, and declaring a warehouse winner. |
| [data-quality-frameworks](https://github.com/wshobson/agents/blob/main/plugins/data-engineering/skills/data-quality-frameworks/SKILL.md) and [implementing-data-quality-checks](https://github.com/Unknown-333/awesome-data-engineering-skills/blob/main/skills/implementing-data-quality-checks/SKILL.md) | `skills/draft-quality-rule.md` | Tool setup, blocking gates, and quarantine. |
| [conducting-gdpr-dpia](https://github.com/mukul975/Privacy-Data-Protection-Skills/blob/main/plugins/privacy-impact-assessment-skills/skills/conducting-gdpr-dpia/SKILL.md) | `skills/draft-assessment.md` | Adopting GDPR, inventing a lawful basis, accepting residual risk, and a legal opinion. |
| [`classify-sensitive-data`](https://github.com/uchejerla/data-governance-agent-skills/blob/main/SKILLS.md) (planned, not shipped) | `skills/classify-sensitive-data.md` | A classification decision. The local skill writes a proposal. The program owner decides the scheme. A scan, a column tag, and a mask stay with the peer. |

## Seen and set aside

- [github/awesome-copilot `agent-governance`](https://github.com/github/awesome-copilot/blob/main/skills/agent-governance/SKILL.md). The skill governs AI agent tool access. It is not data governance.
- [mbfinotti/revops-skills](https://github.com/mbfinotti/revops-skills) (3 stars, MIT). CRM field ownership and a meeting cadence. The field catalog is not this team's artifact store.
- [sethdford/claude-skills `data-governance`](https://github.com/sethdford/claude-skills/blob/main/architect/data-architecture/skills/data-governance/SKILL.md) (57 stars, MIT). The skill assigns owners, builds a catalog, and implements access control. Those acts are a promise, a product choice, or a warehouse grant.
- [LoopyLuci/Skills `data-governance-management`](https://github.com/LoopyLuci/Skills/blob/main/skills/data-governance-management/SKILL.md). The skill designs models and builds pipelines. No license is set.
- [gabros20/data-skill](https://github.com/gabros20/data-skill) (0 stars, MIT). A router over contracts, quality, lineage, and masking. This team does not run that plane.
- [anthropics/skills](https://github.com/anthropics/skills) (210,615 stars). Official example skills. No data-governance pack.
- [microsoft/skills](https://github.com/microsoft/skills) (3,366 stars, MIT). Azure and SDK skills.
- [Mindrally/skills](https://github.com/Mindrally/skills) (338 stars, Apache-2.0). A general pack. No governance seat procedure.
- Course and notebook repositories are popular and are not agent skills.

## Closed

Do not install these as seats.

| Source | Why it stays closed |
| --- | --- |
| Masking, tokenization, and deletion skills | A scan does not relabel or delete stored data. The custodian or the data-engineering peer changes the data. |
| Quality-incident runbooks that repair rows | A corrective action is a direction. The gap stays open until the owner closes it. |
| DPIA skills that accept residual risk or consult a regulator as this team | The compliance owner accepts residual risk. Counsel holds legal sign-off. |
| Catalog skills that write an owner or a glossary entry | The ownership analyst does not assign. The glossary updater proposes. The release worker publishes after the owner decides. |
| Semantic-layer skills that publish MetricFlow YAML as the definition | The approved metric definition is the artifact. A product file is a citation. |
| `write-data-descriptions` and data-dictionary skills as a local seat load | Technical metadata is the peer's publication. This team cites an id. |
