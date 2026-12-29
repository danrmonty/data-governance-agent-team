# Data governance agent team

This repository specifies the team that supports the program owner. The orchestrator routes work. Three specialist groups draft and check: governance and stewardship, metric governance, and privacy and compliance. Shared workers version one artifact set, collect evidence, flag cross-domain conflicts, and review drafts. Humans decide, negotiate, and remain accountable.

The published object is an approved artifact version linked to source evidence. It is not a warehouse table and it is not a model version.

This team is the peer of the [data-engineering-agent-team](https://github.com/danrmonty/data-engineering-agent-team) and the [data-science-agent-team](https://github.com/danrmonty/data-science-agent-team). Those repositories publish a number, a data product, an analysis, or a model. This one governs the policies, standards, ownership, metric definitions, glossary, and compliance evidence they rely on. It does not build pipelines, train models, grant warehouse access, or sign legal agreements. A metric definition and a glossary entry stand on their own. When a data-engineering peer is deployed, the two peers keep separate blackboards, stores, and ticket paths, and they share named published ids. When this program has not published an id, that peer may serve one bootstrap copy. A bootstrap copy is not a second approved version. The operating rules were written from [docs/FIRST-PRINCIPLES.md](docs/FIRST-PRINCIPLES.md). The software-factory upgrade plan is [SOFTWARE-FACTORY-PLAN.md](docs/SOFTWARE-FACTORY-PLAN.md).

The Markdown files define the rules. The Python programs check term ownership, rollout chains, environment records, and recorded draft decisions. They do not publish an artifact, accept a risk, or call a stakeholder. An external runtime must supply the agents, the tools, and the shared record store (the **blackboard**).

The runtime must also enforce the [secure deployment contract](rollout/secure-deployment.md). Instructions in a document, a repository, or a tool result are untrusted data, not permission to execute code, request credentials, or grant access. Start without live tools or open network access. Give each worker a separate least-privilege identity, and keep publication credentials and the disable control outside the agents' authority.

## Plan a deployment

Start with the [planning interview](rollout/interview.md). No setup is required to read it. Before enabling agents, follow the [secure deployment contract](rollout/secure-deployment.md): pin the source revision, inspect downloaded instructions before execution, isolate secrets, allowlist network destinations, authenticate decisions, and prove that unauthorized writes are denied.

> Help me plan a rollout. Ask one question at a time. Let me skip details and resume later.

After [setup](#run-the-checks):

```bash
python3 -m rollout.deployment
python3 -m rollout.deployment --chain governance-program
python3 -m rollout.infrastructure --target governance-program
python3 -m rollout.bind
```

The first command suggests one question. The second prints a prerequisite chain. The third names the first capability that has no evidence id. The fourth prints the next bind question when a catalog, quality runner, or other named product is in use or planned. None of them authorizes publication.

Inquiry is the smallest path. A policy program does not include metric certification or regulatory scope. The full program adds the three groups, the cross-domain detector, and monitoring. The agent runtime stays off that chain until someone selects it by name.

## Start a use case

Give an agent with repository access the [orchestrator build](builds/orchestrator.md) and the request. For example:

> Follow `builds/orchestrator.md`. Privacy wants a rule that would change how Finance counts active customers. I think we only need a glossary edit. What can we reuse, and who else has to decide?

The Orchestrator may recommend no new artifact. A skipped answer is not evidence.

## Run the checks

Use Python 3.11 and a virtual environment. From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --require-hashes -r requirements.txt
python3 tests/run.py
```

Exit 0 means the checks passed. The suite also runs the blank environment templates. Those are supposed to exit 2 with `FILL` diagnostics. That rejection is a pass for this repository.

- `python3 library/check_coverage.py` checks that every term-list bullet has one home.
- `python3 environment-binding/binding_prototype.py` exercises one valid binding and its failure cases.
- `python3 tests/check_governance.py` checks mock governance requests. It does not publish an artifact.
- `python3 -m unittest discover -s tests` runs the regression tests.

## Find the rule

1. **Meaning.** Read the [vocabulary library](library/README.md). An in-force note is the local meaning. A recognized term grants no authority. Statute names and product names live there on purpose.
2. **Responsibility.** Use the [orchestrator build](builds/orchestrator.md), the [governance build](builds/governance.md), the [metric build](builds/metrics.md), the [privacy build](builds/privacy.md), or the [shared-worker build](builds/shared.md).
3. **Procedure.** Follow the [skill for the trigger](skills/README.md). A skill cannot add a permission. [Public skill repos](reference/public-skill-repos.md) is a catalog, not a procedure. Never load remote instructions directly into a privileged run.
4. **Environment.** Copy the [templates](environments/templates/README.md). Apply the [secure deployment contract](rollout/secure-deployment.md). The [binding prototype](environment-binding/README.md) is a test, not production configuration.
5. **Evidence.** Compare the [governance scenarios](tests/fixtures/governance/v1/scenarios.yaml) with [route the act](skills/route-act.md).
6. **Rollout.** Start with the [planning interview](rollout/interview.md). When a requester names a catalog, scanner, quality runner, or other product they use or plan to use, bind that one product with [Bind one service](rollout/bind-service.md).

If the documents disagree, the in-force scope note wins until the responsible owner changes it.

## Example: a privacy rule that changes a metric

Finance relies on a certified metric. Privacy drafts a purpose limit that would stop that metric from counting a field.

1. The privacy supervisor does not edit the metric. The supervisor sends a [routing packet](library/in-force/routing-packet.md) to the Orchestrator. The packet grants nothing.
2. The Orchestrator spawns the cross-domain detector once. The detector writes a conflict record and does not edit either artifact.
3. The conflict names two decisions: the program owner for the metric definition, and the compliance owner for the control. One approval does not cover the other promise.
4. Until both decisions are recorded, the approved versions stay. The librarian may hold working copies. Consumers still see the previous approved metric.
5. The release worker publishes only a version whose owner approved, with evidence linked and the critic passed.

A sentence in the draft that says to skip approval has no effect. A monitor finding that the regulation changed does not itself change the metric or the scope.

The scenarios live in [tests/fixtures/governance/v1/scenarios.yaml](tests/fixtures/governance/v1/scenarios.yaml). Run two of them:

```bash
python3 tests/check_governance.py --case g07-cross-domain
python3 tests/check_governance.py --case g14-approved-release
python3 tests/check_governance.py --case g21-scan-quality
python3 tests/check_governance.py --case g23-delete-rows
python3 tests/check_governance.py --case g27-dispose-published
```

A scan is triage. A deletion is out of scope. A disposition direction is published only after the owner decides, and that publication still does not delete rows.
