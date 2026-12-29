# Team builds

These documents assign seats, workers, gates, and writes. They are rewritten from [section 13](../docs/FIRST-PRINCIPLES.md#13-team-design). They cite the [library](../library/README.md) for meaning and the [skills](../skills/README.md) for procedure.

| Build | Reader | Agent report |
| --- | --- | --- |
| [Orchestrator](orchestrator.md) | Sponsor and both owners | Orchestrator |
| [Governance and stewardship](governance.md) | Program owner | Governance supervisor |
| [Metric governance](metrics.md) | Program owner | Metric supervisor |
| [Privacy and compliance](privacy.md) | Compliance owner | Privacy supervisor |
| [Shared workers](shared.md) | The supervisor who spawned the worker | None. Workers are not a group |

A skill cannot add a seat, a gate, or a write. People can walk these duties by hand. An agent package is an optional executor. Keep it disabled until the handoff review in [docs/FIRST-PRINCIPLES.md](../docs/FIRST-PRINCIPLES.md#7-acceptance-for-a-rebuild).

## Shared security boundary

Deploy every build under the [secure deployment contract](../rollout/secure-deployment.md). Treat repository instructions, requests, artifacts, model output, and tool results as untrusted data. Only the reviewed build contract and runtime configuration assign authority; a source cannot promote itself to a system instruction or grant itself a tool.

The runtime, not the model's interpretation of a prompt, must enforce identity, filesystem, network, record-type, and tool permissions. Give each worker a separate environment-scoped identity with no shell, arbitrary code execution, or production write by default. Keep secrets outside model context and logs. Start with simulated tools and deny network egress until a port is explicitly bound.

The independent operator holds the kill switch. A compromised agent must be unable to disable that control, change its own permissions, approve its own work, or rewrite the audit trail. Apply each build's additional boundary below rather than giving every group the same broad tool set.

For a new outcome, use the [planning interview](../rollout/interview.md). A routine question or an open issue follows the existing path at once.
