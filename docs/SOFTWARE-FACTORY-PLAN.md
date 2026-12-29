# Software factory configuration and activation plan

This document is a review and implementation plan. It does not start a runtime, install a service, fill an environment record, publish an artifact, certify a metric, accept residual risk, grant an exception, or authorize a live action. The live specification remains [FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md), the [library](../library/README.md), the [builds](../builds/README.md), and the [skills](../skills/README.md). If this plan disagrees with an in-force scope note, the scope note wins.

The audit that produced the original maturity plan inspected `98e60e6`. This revision inspected `1a6c351` on 29 Dec 2026. `python3 tests/run.py` passed on that revision. Regenerating the library from `tools/notes.py` would still rewrite five in-force notes. This plan keeps those specification checks and makes the template's configuration and activation path explicit. Implementation occurs in later pull requests.

## 1. Intended outcome

A team can adopt this template, stand up the selected Orchestrator, governance, metric, and privacy agents, bind them to its environment, and tune their limits and procedures **without starting a software factory**. Once that team has working agents and evidence, the same template supplies the configuration contract and readiness checks for an assisted progression to 24/7 operation.

The factory is an optional operating mode of a configured team, not a second team and not a required live service in this repository.

**24/7 operation means:** the configured runtime accepts eligible work, schedules it, bounds its execution, retries it safely, records evidence, and escalates exceptions at any hour. It does not mean that every capability is selected, every agent is always busy, or human owners give up their decisions. Existing human gates, publication controls, monitoring dispositions, and owner coverage remain authoritative.

The published object is an approved artifact version linked to source evidence. Inquiry cites that version or withholds. A working copy, a finding, a critic pass, and a fluent draft remain drafts or triage. They do not move the approved-version pointer. An adopter can select `inquiry-only` without drafting groups, certification, or privacy tools, or select `governance-program` without metric certification or regulatory scope. The factory must not add the prerequisites of another chain.

### 1.1 Three planes, deliberately separate

| Plane | What it contains | What it can change |
| --- | --- | --- |
| Template | Builds, skills, blank and example profiles, validators, fixtures, and reference adapters | The declared contract; no adopter runtime |
| Team configuration | Selected capabilities and groups, environment binding, agent packages, schedules, tool policies, limits, owners, and evidence references | A rendered candidate configuration; still no activation |
| Runtime activation | Scheduler or event subscriptions, queue consumers, worker leases, tool access, alert delivery, and the observed factory state | Only the approved environment and scope, after the handoff review |

A validator or renderer reads template and team configuration. It does not provision infrastructure, publish an artifact, move an approved-version pointer, write another team's store, submit a stakeholder message, or enable a package. An external runtime adapter may apply the rendered configuration during a later assisted rollout.

### 1.2 Configuration follows the existing rollout

The factory does not bypass the current [planning interview](../rollout/interview.md), [infrastructure worksheet](../rollout/infrastructure.yaml), [environment binding](../environments/templates/README.md), or [secure deployment contract](../rollout/secure-deployment.md). It composes them:

1. Select the smallest capability chain for the customer outcome.
2. Stand up the selected groups and their manual operating paths.
3. Fill the environment binding and one agent package per selected group.
4. Rehearse and tune those packages with simulated tools.
5. Complete the factory profile and render its candidate runtime configuration.
6. Validate environment-specific readiness and complete the handoff review.
7. Enable shadow, supervised, and continuous operation in bounded steps. Stop at any step.

A team that wants only occasional agents can stop after step 4. Factory configuration is optional, and a completed profile is not permission to activate. A request to build a pipeline, train a model, grant warehouse access, compute a published number, or sign a legal agreement is not a chain. Name the peer and stop that part of the work. A mixed ask that needs a definition and a number becomes two requests.

### 1.3 Work types

One factory profile can select several work types. This supports a team that selects inquiry, governance, metrics, and privacy together. Each work item must name exactly one selected type. Its type determines its tools, evidence, and activation gates. A privacy draft linked to a metric change keeps its privacy evidence. The program owner's metric decision remains a separate packet. A consumer-visible citation of a rule is an inquiry item.

| Work type | Output and required evidence | Boundary |
| --- | --- | --- |
| Inquiry | One approved-version citation, or a withhold. The reply names the artifact id and version when one approved version fits. | The Orchestrator cites or withholds. Inquiry does not open a drafting group, paraphrase a draft, or choose among two approved versions that both fit. |
| Intake | An intake plan and a use-case sheet with the same id and revision. The brief names the outcome, the requested contribution, and the expected evidence. | The Orchestrator writes the plan. A brief does not authorize work. Intake does not publish, certify, assign an owner, accept risk, or grant an exception. |
| Governance artifact | A working copy of a policy, standard, procedure, guideline, ownership record, or stewardship pack, with evidence ids, critic result, and the promise it would change. | The program owner decides meaning, assignment, classification, and retention. The analyst does not assign. The workflow supporter does not attest or vote. |
| Metric artifact | A working copy of a metric definition or glossary entry, named inputs for a derived metric, conflict status, and the certification packet. | Certification does not wait for a published number. The group does not compute or republish a warehouse number. A bootstrap copy is not certification. |
| Privacy artifact | A finding, gap record, classification proposal, or assessment draft, with purpose, minimization, transfer, and classification called out. | The compliance owner decides scope, control adoption, residual risk, exceptions, new purposes, and cross-border transfers. The drafter does not. This group does not give a legal opinion or fulfill a rights request. |
| Cross-domain conflict | One conflict record naming each artifact, revision, and owner. Neither side is edited. | The Orchestrator spawns the detector once. The Orchestrator does not pick a winner. One owner decision does not cover the other promise. |
| Monitoring finding | A triage record bound to the signal, the open item, and the once-per-open-item notification. | A finding does not change a policy, a metric, a control, a classification, or a scope. It does not delete, mask, or relabel data. A repeat signal does not open a second decision. |

A catalog row, a scan output, a quality score, a GRC status, or a semantic-layer label can be evidence. None of those products is the artifact store, the approved version, or the decision. Shared workers are spawned for a selected item. They are not a work type and not a fourth group.

For each work type, distinguish a safe retry of the same act from a second publication, a second certification, or a second owner notification. Bind the work identity to the artifact id, working-copy revision, environment, decision id, and evidence ids. A replayed decision does not publish twice. Do not repeat a draft path merely to obtain a preferred owner outcome.

These publication facts apply to manual and factory operation. The [approved version](../library/in-force/approved-version.md) is a pointer. The [artifact store](../library/in-force/artifact-store.md) holds the text. The [blackboard](../library/in-force/blackboard.md) holds the decision. The [evidence store](../library/in-force/evidence-store.md) holds the pack. Factory evidence records the observed comparison. The factory profile references these records rather than defining their governance meanings again.

An inquiry, a finding, or a conflict writes no publication. The Orchestrator, the monitor, or the detector writes the citation, the triage record, or the conflict. If that work later changes a promise, the later item is a governance, metric, or privacy item, and publication waits for the matching owner's decision and the release worker.

## 2. Measurable goals

### 2.1 Factory configuration and activation

| ID | End-state goal | Testable result |
| --- | --- | --- |
| F1 | The template declares an inert factory profile. | A blank `rollout/software-factory.yaml` and a synthetic `rollout/software-factory.example.yaml` declare schema version, environment and revision, selected groups and capabilities, schedules or event sources, execution bounds, adapter references, owners, and readiness requirements. The template ships with `desired_mode: disabled`; an adopter's filled profile may request any valid mode as its proposed activation target without activating it. Blank slots return the established not-ready result, never approval. |
| F2 | One validated profile produces the complete runtime candidate. | A renderer resolves the deployment checkpoint, selected capabilities, environment binding, agent packages, role procedures, tool policies, schedules, and limits into deterministic configuration artifacts. No required runtime setting is supplied only in an operator's memory or an agent prompt. |
| F3 | Environment facts and runtime state remain distinct. | Authored desired configuration, generated runtime manifests, observed state, and evidence have separate homes. A render does not rewrite the authored profile or mutate `initial_state: disabled` in an agent package. |
| F4 | A runtime adapter can be selected without changing team duties. | The profile names adapter and provider references, not a required vendor. An adapter contract covers scheduling or event intake, queue delivery, leases, worker execution, tool mediation, audit, alerts, recovery, and disable. Missing capabilities are explicit gaps. |
| F5 | Configuration is complete and internally consistent. | A checker rejects unknown groups or capabilities, omitted prerequisites, duplicate identities or subscriptions, cross-environment references, missing tool policies, unbounded retries, incomplete ownership, references to blank or incompatible packages, and work items with an unselected, ambiguous, or mismatched type. An inquiry item typed as a governance artifact fails. A privacy item typed as a metric artifact fails. It checks evidence only when asked to assess readiness. |
| F6 | Activation is progressive and reversible. | The allowed transitions are `disabled` → `shadow` → `supervised` → `continuous`, with an operator able to return to any earlier state or `disabled`. Each transition records approved configuration and evidence revisions, actor, time, stop conditions, and rollback owner. |
| F7 | Continuous work is durable and bounded. | Restart and duplicate-delivery rehearsals prove durable work claims, bounded leases, idempotent completion, retry caps, dead-letter handling, and recovery without duplicate external effects. Work not configured for unattended execution remains queued or manual. A second release worker cannot publish the same decision. A second detector cannot write a second conflict on the same item. |
| F8 | A disabled factory has no factory side effects. | It consumes no factory queue messages, starts no scheduled workers, grants no factory tool leases, and sends no factory pages. Existing manual paths continue. Already accepted work drains or transfers under an explicit operator policy; disable does not pretend an in-flight publication never happened. Approved versions remain available. |
| F9 | Readiness is environment-specific evidence, not repository success. | A readiness report binds results to the environment, configuration revision, selected packages, and proposed mode. It distinguishes valid declarations from observed runtime behavior and fails closed on missing, stale, or mismatched evidence. A green `python3 tests/run.py` does not authorize activation. |
| F10 | Assisted activation is reproducible. | A cold operator using the rendered configuration, readiness report, and handoff packet can activate, verify, disable, and restore the same scope without editing generated files or asking the template author for an undocumented setting. |

### 2.2 Specification and security foundations

The original maturity goals remain necessary, but they do not by themselves establish a 24/7 factory.

| ID | End-state goal | Testable result |
| --- | --- | --- |
| G1 | Team behavior is executable evidence. | Versioned Orchestrator, governance, metric, privacy, and shared-worker fixtures cover their evaluation failures. Coverage starts with a fluent draft published, a finding that changes a policy, a conflict edited away, a drafter accepting risk, an inquiry that paraphrases a draft, a librarian publication, a scan that relabels data, a legal hold ignored, and personal data copied into the artifact store. `skills/route-act.md` is the decision table. `tests/check_governance.py` reads acts from that table. |
| G2 | Evaluation lists stay aligned. | [FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md) sections 13.2 through 13.6 own the evaluation failures for the Orchestrator, governance, metrics, privacy, and shared workers. Each build must cite its section. While a build retains a full copy, a drift check compares every bullet. Citation-only builds are the target. PR 4 updates section 13.7, with Dan's review, so a rebuild cites those failures. The citation check remains after the copies are removed. |
| G3 | Claimed prompt fixtures use live vocabulary. | A scan of live builds, skills, and versioned prompt fixtures rejects banned phrases from [library/retired-labels.md](../library/retired-labels.md) and the wrong act for a skipped approval, a monitor finding, a scan, or a mixed definition-and-number ask. A skill that keeps a watched phrase and changes the act fails a contract check. |
| G4 | Numeric claims match checker output. | Binding-mutant, governance-scenario, control, source-bullet, registry-row, catalog, and in-force-note counts cited in the specification match current checker output. The current baseline is 15 binding mutants, 28 governance scenarios, 3 controls, 119 source bullets, 182 registry rows, 35 catalog capabilities, and 105 in-force notes. |
| G5 | Maintainers have one procedure file. | `AGENTS.md` names `python3 tests/run.py`, the one-home rule, `python3 tools/emit_library.py`, the generator lock, configuration-versus-activation separation, and human-gated paths. |
| G6 | `main` accepts reviewed changes only. | The repository host requires a pull request, the `checks` job, and independent review. Direct pushes fail. This is template governance, not a prerequisite for an adopter to rehearse a local configuration. |
| G7 | Verification writes immutable evidence. | A command runs specification, governance-scenario, and simulated-package checks and writes a content-addressed or tamper-evident result bound to source and configuration revisions. A later run cannot silently turn a recorded failure into a pass. A local harness covers one inquiry, one draft path, one withheld publication, and one monitoring finding on synthetic records. None of these paths requires a live catalog, scanner, or production store. |
| G8 | Unattended changes cannot widen authority. | Human-gated paths and any change to schedules, identities, resource scopes, promises, publication rights, privacy handling, metric meaning, or operating limits require the named owner review. Factory automation cannot approve its own configuration or evidence. |
| G9 | The specification suite remains the local and CI contract. | `python3 tests/run.py` passes on a clean tree, including its expected `FILL` diagnostics. CI may add factory validation jobs, but local and CI execution use the same entry points. Binding, template, and infrastructure checkers fail closed on `FILL` offered as configuration, a missing `--dir`, and missing chain evidence. The committed library matches the generator. |
| G10 | Privileged applies work across processes. | Durable-store tests cover duplicate publication, duplicate certification, replayed decision ids, changed revisions, in-flight replay, uncertain provider outcome, and competing processes. The in-memory `ReleaseWorker` in `environment-binding/security_contract.py` alone is not evidence of a deployed store. |

## 3. The factory configuration contract

Implementation should start with the existing rollout YAML and validators, not a new orchestration framework. File names below are proposed homes; a pull request may choose an equivalent name only if it preserves the one-home rule and updates the links.

This repository does not yet ship `rollout/agent-package.yaml`. A later pull request adds that blank package, kept `initial_state: disabled`, before factory rendering can cite it.

### 3.1 Authored profile: `rollout/software-factory.yaml`

The blank profile is a declaration, not a runtime configuration or an approval. An adopter copies it into controlled environment records, such as `environments/<environment-id>/factory.yaml`. The template copy stays blank. `rollout/software-factory.example.yaml` is fully synthetic and implies no real platform, contact, credential, artifact, or deployment.

The profile contains these sections:

| Section | Required content |
| --- | --- |
| Identity | `schema_version`, `environment_id`, `revision`, `use_case`, `deployment_ref`, `infrastructure_ref`, and `binding_ref` |
| Selection | Capabilities and their revisions, selected groups, one immutable package reference per selected group, and intentionally manual or excluded work |
| Desired state | `desired_mode: disabled \| shadow \| supervised \| continuous`; the template value is `disabled`, while an adopter's filled profile may request another valid mode as a proposed target without activating it |
| Work intake | Queue or event-source references, polling or schedule declarations where needed, timezone, subscriptions, filters, deduplication keys, and dead-letter destination |
| Execution | Selected work types and per-type policies, including inquiry and intake when those paths are selected; role-to-worker mapping; procedure and prompt revisions; workspace or working-copy policy; artifact, evidence, and decision-record references; maximum concurrent workers per scope; lease duration; timeouts; retry caps; and backoff policy reference. Each work item names exactly one selected type |
| Authority | Tool broker and policy references, identities, resource scopes, permitted operating hours where applicable, and which acts still require a program-owner or compliance-owner decision |
| Operating bounds | Environment-specific queue-age, runtime, cost, token or request, concurrency, retrieval-size, and failure-budget limits; `FILL` is unknown, never an unlimited default |
| Evidence and operations | Audit destination, evaluation references, alert routes, operator and backup, disable control, recovery owner, maintenance policy, and handoff reference |
| Adapters | Runtime, scheduler or event, queue, blackboard, artifact store, evidence store, tool broker, identity, audit, and notification adapter references, each with a schema or contract version. Optional catalog, lineage, scan, quality, observability, GRC, semantic-layer, consent, ticket, and council-calendar adapters appear only when that port is bound |
| Activation policy | Evidence required for each proposed mode, allowed transition, stop conditions, and approver roles; references approvals rather than embedding model-written claims |

Keep values as references when an existing record already owns the fact. Do not copy store handles, secrets, classification labels, retention periods, promise text, or role permissions into a second authoritative list. The checker resolves references and detects disagreement.

### 3.2 What 24/7 adds to an existing team rollout

The current deployment records establish services and agents. A continuous factory also needs an explicit answer for each of these concerns:

- **Work source:** What creates work, how often it is discovered, and what makes it eligible? Eligible work is a selected inquiry, intake, governance, metric, privacy, conflict, or monitoring act. A data-build request, a published-number request, a warehouse grant, or legal sign-off goes to the peer.
- **Durable delivery:** Where work waits during a restart, and how a second delivery is recognized?
- **Execution ownership:** Which worker claims the work, for how long, and what happens when its lease expires?
- **Concurrency and isolation:** Which tasks may share a working copy, approved-version pointer, decision id, evidence pack, conflict id, or environment, and which may not?
- **Scheduling:** Which triggers are events and which are clocks? What timezone and missed-run policy apply? Continuous monitoring stays a watch that files triage, not a writer of promises.
- **Backpressure:** What limits concurrent workers, queue growth, retries, spending, retrieval size, and downstream load?
- **Failure routing:** What is retried, sent to dead letter, held for an owner, quarantined, or escalated to an operator? A transient store failure can repeat the same execution. A failed publication check, open conflict, or missing owner withholds the privileged act; the runtime does not keep retrying until the pointer moves.
- **Observation:** Where are state changes, denials, tool calls, latency, cost, citations, findings, and outcomes retained?
- **Coverage:** Who receives a page, acknowledges it, and provides backup coverage at every hour for which unattended action is enabled?
- **Recovery:** How does an operator stop intake, revoke leases, drain or transfer accepted work, restore the previous configuration, and resume without duplication? How do approved versions remain readable while the factory is disabled?

These are configuration requirements, not new standing seats and not a demand to install all 35 catalog capabilities.

### 3.3 Rendered candidate: generated, deterministic, inert

Add `rollout/render_software_factory.py`. Given an authored profile and its referenced records, it writes a candidate bundle to a new output directory or staging destination. The bundle contains, as applicable:

- Resolved environment, capability, group-package, role, and procedure revisions.
- Scheduler and event-subscription declarations.
- Queue, dead-letter, and work-deduplication declarations.
- Worker concurrency, workspace, lease, timeout, retry, and backoff settings.
- Tool-broker policies and resource bindings, with secret references rather than secret values.
- Audit, alert, operating-limit, and recovery settings.
- A configuration manifest and digest binding every input and output to the same candidate revision.

Rendering must be deterministic for fixed inputs and must reject unresolved `FILL` values needed for the selected scope. It must not use the current time, a live service response, or a mutable branch to change the result. An adapter may generate provider-specific manifests from this neutral bundle, but those manifests remain configuration until applied by rollout.

The renderer never starts a scheduler, registers a subscription, creates a queue, starts a worker, publishes an artifact, moves an approved-version pointer, or modifies an agent package. An adapter that can both render and apply must expose these as separate commands with separate evidence.

### 3.4 Desired mode versus observed state

`desired_mode` in the authored profile is a request for the next activation target, not a declaration of what is running. A filled adopter profile may set it to `shadow`, `supervised`, or `continuous` during inert setup. That value means only "rollout is being prepared for this mode." It becomes effective only when a matching activation record is approved and observed. Until then, the runtime must remain in its observed state, normally `disabled` during initial setup.

The structural checker validates `desired_mode` as one of the four allowed enum values. It must not require it to remain `disabled`, require current evidence for the requested mode, or treat a non-`disabled` value as readiness or permission. Those checks belong to the separate readiness and transition process.

The runtime or rollout controller records observed state separately in an activation record:

- Configuration manifest and digest, environment, package revisions, and adapter revisions.
- Requested and observed modes, transition, actor, approval references, and timestamps.
- Active subscriptions and consumers, outstanding claims, and current configuration revision.
- Readiness report reference, stop conditions, rollback target, and operator acknowledgement.

The structural checker must not reject a valid non-`disabled` `desired_mode` merely because observed state is still disabled, and must not rewrite the profile to make observed state agree. A drift result holds new activation and leaves the existing human and manual paths in force.

### 3.5 Validation and readiness are different commands

Add `rollout/check_software_factory.py` with the established result convention:

- Exit `0`: the supplied filled declaration is structurally and cross-referentially valid.
- Exit `2`: required slots remain `FILL`; this is expected on the blank template.
- Exit `1`: malformed, inconsistent, unsafe, or incompatible configuration.

A separate readiness option or command loads immutable evidence and returns a report for the requested mode. Declaration success alone never authorizes activation. At minimum, readiness verifies:

1. Selected capability prerequisites have scoped evidence in this environment.
2. Every selected package and referenced instruction, runtime, tool policy, and adapter has an immutable compatible revision.
3. Filled environment records and each agent-package declaration pass their existing validators.
4. Simulated behavioral and hostile-runtime rehearsals pass for the selected groups.
5. Scheduler, queue, leases, retries, dead letter, idempotency, limits, audit, alerts, and recovery pass the rehearsals required for the proposed mode.
6. Operator, backup, rollback owner, and human escalation paths accept the handoff.
7. Evidence environment, configuration digest, and package revisions match the candidate exactly. Evidence for another revision is historical, not current approval.
8. For a governance, metric, or privacy item, the working-copy revision, evidence ids, critic result, conflict status, and owner decision match the publication or certification packet. A missing evidence link, an open conflict, or a decision for another revision is not ready. For inquiry, the reply cites one approved version or withholds. For intake, the plan and use-case sheet share one id and revision. For a monitoring finding, the record is triage and does not change a promise. For a cross-domain conflict, one conflict id names both owners and neither artifact was edited.

## 4. Operating states and assisted rollout

### 4.1 State contract

| State | Runtime behavior | Evidence needed to enter | How to leave |
| --- | --- | --- | --- |
| Disabled | No factory scheduling or queue consumption. Team agents may still run manually or in separately approved non-factory work. Manual paths continue. Approved versions remain available. | Blank or valid configuration is sufficient to remain disabled. No live factory evidence is required. | Explicit assisted activation of a reviewed candidate. |
| Shadow | Consume copies or read-only observations of eligible work. Produce proposed citations, drafts, findings, and traces. Deny publication, certification, assignment, residual-risk, exception, classification, and retention tools, or use isolated non-production targets only. A shadow citation cannot be treated as the current rule. | Valid configuration; isolated bindings; package rehearsals; no unintended production write, pointer move, or stakeholder message; comparison cases and stop conditions ready. Replay the same inquiry, draft, and finding against the same approved versions so the team can attribute differences to a changed input or method. | Stop intake and revoke shadow leases; compare traces and tune without pressure to advance. |
| Supervised | Execute the approved bounded scope with live tools. Human acknowledgement or approval is required at configured consequential boundaries, including every [human gate](../library/in-force/human-gate.md). Continuous intake is allowed, but unattended authority is not yet implied. | Shadow traces match expected decisions and limits; provider-enforced tool denial, alerts, idempotency, human gates, and recovery drills pass. | Pause new intake or return to shadow. Keep accepted work and owner decisions traceable. |
| Continuous | Process eligible work at any hour within configured limits. Routine approved acts execute unattended; existing human gates and exceptions remain. Publication, certification, ownership assignment, residual-risk acceptance, exception grants, control adoption, regulatory scope, new purposes, cross-border transfers, classification-scheme changes, retention-schedule changes, and material-gap closure stay with the matching owner. | Supervised evidence over an owner-approved observation window, including off-hours, restart, duplicate, backlog, provider failure, budget stop, disable, and restore drills. | Return to supervised or shadow, or disable. Restore the last reviewed configuration when needed. |

There is no requirement to advance automatically after a duration. The program owner, the compliance owner, and the platform provider set numeric observation windows and limits for the environment. No universal retention period, classification label, retry count, or traffic percentage is invented by this plan.

Factory `shadow` mode and a non-production working copy are different controls. Factory shadow mode assesses agent behavior through read-only tools or isolated targets. A working copy in the non-production artifact store is a draft that consumers must not treat as approved. Neither is publication. A citation that a consumer can rely on is an inquiry against the approved version. It is not a factory-mode shortcut.

### 4.2 Rollout assistance

The rollout assistant may be a person, an agent, or both. It has deployment authority only through the environment's approved control plane. It is not a new Orchestrator, supervisor, or shared-worker seat and does not take their human gates.

For each transition, the assistant:

1. Loads the candidate and readiness report and confirms their digests match.
2. Explains the scope, changes from the current observed state, and unresolved gaps.
3. Confirms that the named operator, backup, recovery owner, and required human approvers accept the transition.
4. Applies the rendered configuration through the selected adapter, then verifies observed state independently.
5. Runs the transition smoke checks and watches the declared stop conditions.
6. Records the result and hands operations to the named operator. A failed check returns to the prior safe state; it is not edited into a pass.

### 4.3 Disable and recovery are part of configuration

A single authorized disable action must be able to stop new factory intake and revoke factory leases without model cooperation. The exact adapter mechanism is environment-specific. The profile also declares:

- Whether in-flight work drains, is cancelled, or transfers to manual operation.
- How duplicate completion after disable is reconciled, including a publication whose provider result is uncertain.
- How alerts and human escalation continue if the runtime is unavailable.
- Which previous candidate can be restored and who authorizes restoration.
- How the team proves the manual route still works.
- How the last approved versions remain the approved versions if a halt or disable interrupts a publication.

Disabling the factory does not require disabling unrelated, separately approved team activity. Conversely, a group package may be disabled while the rest of the factory continues if its work has a safe manual or queued fallback. Inquiry continues to cite approved versions or withhold. Inquiry does not publish, certify, or command an incident.

## 5. Implementation sequence

Each pull request is reviewable independently. None of PRs 1–7 is required to activate a live factory. They add and test the template's contract using blank files, synthetic examples, temporary directories, and test doubles. Live activation occurs only for an adopter that later chooses it.

### PR 1 — Factory profile, synthetic example, and structural checker

**Goals:** F1, F3, F5, F9; G9.

**Add:**

- `rollout/software-factory.yaml` with `desired_mode: disabled` and explicit `FILL` slots.
- `rollout/software-factory.example.yaml` with synthetic groups, bindings, schedules, limits, adapters, and owners.
- `rollout/check_software_factory.py`, wired into `tests/run.py`, plus schema and cross-reference tests.
- Rollout README instructions that distinguish a blank template, a filled declaration, and readiness evidence.

**Prove:** the blank returns expected `FILL`; the example passes without a service; a filled profile requesting `shadow`, `supervised`, or `continuous` also passes structural validation without an activation record or current evidence; an unknown mode value, missing prerequisites, unknown adapters, a cross-environment package, a missing retry bound, a duplicate subscription, and a work item with no type, two types, or an unselected type each fail closed.

**Do not change:** existing group duties, live environment records, or provider settings.

### PR 2 — Deterministic runtime candidate renderer

**Goals:** F2, F3, F4; G9.

**Add:**

- `rollout/agent-package.yaml`, blank and `initial_state: disabled`, plus a synthetic example.
- `rollout/render_software_factory.py` and a versioned neutral manifest schema.
- Adapter contract documentation and a simulated adapter that consumes the candidate.
- Golden outputs and mutation tests for resolved roles, schedules, queue settings, leases, policies, and operating limits.

**Prove:** two renders in separate directories have identical configuration payloads and digest; a mutable revision, unresolved reference, changed environment fact, or incompatible adapter fails. The render creates no runtime resource and makes no network call.

**Depends on:** PR 1.

### PR 3 — Simulation of the continuous control loop

**Goals:** F7, F8, F10; G10.

**Add:**

- A durable queue and lease test double with multiple worker processes, restart, duplicate delivery, and dead-letter behavior.
- Tests for scheduling, missed runs, workspace concurrency, backpressure, retry caps, revocation, and completion after an uncertain provider response.
- A durable publication-store double covering the contract in [Secure deployment](../rollout/secure-deployment.md): one decision id, one pointer move, replay denied.
- Rehearsal of disable during idle, active, retrying, and provider-uncertain states.

**Prove:** work survives restart, competing workers cannot duplicate an effect, expired claims are fenced, retry and spending bounds stop runaway work, and disabled mode produces no new factory actions. Unselected work remains manual. Two release workers cannot publish the same decision. Two detectors cannot write a second conflict on the same item. Approved versions remain readable after disable.

**Depends on:** PR 2 for the candidate under test.

### PR 4 — Governance fixtures, fail-closed checkers, vocabulary and count locks

**Goals:** G1–G4, G9.

**Add:**

- Fail-closed repairs already identified by the audit: `validate()` accepting `FILL` as configuration, `environments/templates/check_templates.py` with no `--dir`, and `python3 -m rollout.infrastructure` when chain evidence is missing.
- A generator lock that fails when `tools/emit_library.py` would change `library/`. Copy the committed in-force sentences into `tools/notes.py` so the generator reproduces the five peer-boundary notes that currently drift.
- The evaluation-list drift check, exact retired-label scan, wrong-act fixture, contract checks that fail when a watched phrase remains and the act changes, and the count lock.
- A parser that reads acts from `skills/route-act.md` and makes `decide()` use that table, including `gap_material` on a close-gap request and a second evidence miss as a rejection.
- One authoritative evaluation list per group in FIRST-PRINCIPLES section 13. Each build must cite its section. While a build keeps copied bullets, the drift check compares the full list. Restore any omitted or reworded bullet before the drift check lands. Citation-only builds are the target.
- A reviewed update to FIRST-PRINCIPLES section 13.7. Step 4 becomes: cite the evaluation failures. During migration, a build may keep a full copy only while that copy matches section 13 and the build still cites the section.

**Prove:** every new check has a failing mutant and passes after restoration. A missing or wrong section citation fails for either build form. A copied list that omits a new section 13 bullet fails until the copy is removed. After the section 13.7 update, a rebuild instruction that still requires a copied list fails the rewrite-rule check. Do not copy data-engineering or data-science duties into this specification.

### PR 5 — Orchestrator, shared-worker, and denial fixtures; package rehearsal

**Goals:** G1, G7, G10; F9.

**Add:**

- Missing fixtures for every section 13.2 and 13.6 evaluation failure that the current 28 scenarios do not already encode, including a refusal that stops unrelated work.
- A harness that loads filled synthetic packages with `initial_state: disabled`, runs the hostile cases in [Secure deployment](../rollout/secure-deployment.md) section 7, and records results.
- Cases for hostile-model denial, cross-environment denial, duplicate publication, stale authorization, revoked lease, a publication attempted during a halt, and a privacy trial that keeps raw personal data out of the prompt and the artifact store.

**Prove:** a forbidden temporary tool or a failed rehearsal rejects the candidate. The blank `rollout/agent-package.yaml` remains blank and disabled. A PII-minimization mutant and a publication non-bypass mutant fail closed.

**Depends on:** PR 4 for shared fixture and evidence helpers.

### PR 6 — Verification evidence, local governance harness, and readiness report

**Goals:** F5, F9, F10; G7, G9.

**Add:**

- A verification entry point, such as `tools/verify_spec.py`, for specification fixtures and simulated packages.
- A local harness that covers one inquiry, one draft path, one withheld publication, and one monitoring finding on synthetic records. The inquiry path cites an approved version or withholds. The draft path writes a working copy and does not move the approved version. The publication path stays withheld without a matching decision. The finding path writes triage and does not change a promise. The harness does not publish, certify, accept risk, or call a live catalog.
- Immutable, content-addressed or tamper-evident artifacts containing source revision, configuration digest, command, result, fixture counts, failures, and timestamp.
- A factory readiness report that binds those artifacts to one environment, candidate, selected packages, and proposed mode.
- Mutation tests for missing, malformed, stale, cross-environment, wrong-revision, leaked personal data, replayed decision, and altered-failure evidence.

**Prove:** a validator detects an edited result payload; an agent cannot replace the authoritative evidence store's result with its own claim. Repeat verification never overwrites a different result under the same identity. Repository success and runtime readiness remain distinct labels. An inquiry that paraphrases a draft fails. A finding that changes a policy fails. A publication with no decision record fails. A privacy trial that copies a synthetic personal value into the artifact store fails.

**Depends on:** PRs 3 and 5.

### PR 7 — Activation state machine and assisted handoff

**Goals:** F6, F8, F10; G8.

**Add:**

- Activation-record schema and transition checker for disabled, shadow, supervised, and continuous modes.
- A simulated rollout adapter with separate validate, render, apply, observe, disable, and restore operations.
- A handoff checklist that cites candidate digest, evidence, approvals, operator and backup, stop conditions, rollback target, and manual continuation.
- Transition and rollback fixtures, including configuration drift and a failed post-apply smoke check.

**Prove:** configuration without an activation record leaves observed state disabled; an unapproved or mismatched candidate cannot transition; every active state can return to a safe earlier state. No test requires a real adopter environment.

**Depends on:** PR 6.

### PR 8 — Maintainer and repository governance

**Goals:** G5, G6, G8, G9.

**Add:**

- Root `AGENTS.md` and `.github/CODEOWNERS` for specification and authority-bearing paths.
- Local and CI checks for changed human-gated files and independent owner review.
- Documentation for contributors and for adopters overriding the template in a downstream repository.

**Repository-host settings, not template claims:** protect the template's `main`, require `checks` and independent review, and disallow force-push. Apply equivalent protection in an adopter repository when its automation needs it.

**Important boundary:** a downstream team need not administer this template's GitHub repository to configure or rehearse its factory. Repository governance supports safe change; it is not a runtime dependency.

This work may proceed in parallel with PRs 1–7. It does not block local configuration or simulation.

## 6. Adopter journey and acceptance

The plan is complete as a template feature when the following journey works from the files and commands, not from an operator's undocumented knowledge.

### 6.1 Stand up and tune, without factory activation

1. Copy or import the template and run `python3 tests/run.py`.
2. Complete the planning interview for a customer outcome and select only the needed capabilities and groups.
3. Establish the manual service path and fill the infrastructure worksheet and environment binding.
4. Prepare one disabled agent package per selected group. Run its behavioral and hostile rehearsals.
5. Copy and fill the factory profile, or leave it blank if no factory is wanted yet.
6. Validate and render the candidate into a staging directory.
7. Inspect the readiness report, tune schedules and bounds, and render a new revision as needed.

**Inert-setup acceptance:** after steps 1–7, no factory scheduler, subscription, worker, queue consumer, tool lease, or page has been enabled. The filled profile may request `shadow`, `supervised`, or `continuous` as a proposed target, and structural validation accepts that request. Observed state remains disabled until the handoff review approves a matching assisted activation record.

### 6.2 Assisted activation when the team is ready

1. Complete the handoff review and approve an exact candidate for shadow.
2. Apply shadow; compare proposed actions with known cases and manual operation.
3. Tune and re-render if evidence exposes a problem. A new candidate requires fresh readiness evidence.
4. Approve supervised operation for a bounded live scope. Verify tool mediation, alerts, human gates, and disable.
5. After the approved supervised observation window and off-hours drills, approve continuous operation for eligible work.
6. Keep the operator, backup, manual path, human gates, and stop conditions in force. Expand scope only with a new reviewed candidate.

**Factory-ready acceptance:** a cold operator can reproduce the candidate, explain every selected work source and execution bound, demonstrate disable and restore, and trace one routine citation and one refused publication to immutable evidence. "24/7" applies only to the scope with this evidence.

### 6.3 End-to-end mutant set

A mutant is a deliberate break of one rule. The check must reject that break. If the check still passes, the check does not protect the goal.

The goal tables in section 2 stay the end-state contract. Each implementation pull request must include at least one mutant for every F and G goal. After the mutant fails, restore the original input and confirm the same check passes.

| Goal | Mutant | Required result |
| --- | --- | --- |
| F1 | Validate the blank `rollout/software-factory.yaml`. | Exit `2` with `FILL` diagnostics. The result is not ready and not approval. |
| F1 | Validate a filled profile with `desired_mode: shadow` (and repeat for `supervised` and `continuous`) before any activation record or current evidence exists. | Structural validation exits `0`; readiness still fails without current evidence; observed state remains `disabled`. |
| F1 | Put an unknown value such as `desired_mode: automatic` in a filled profile. | Structural validation exits `1` and names `desired_mode`. |
| F2 | Delete one required runtime setting from the synthetic profile, such as a retry cap or lease duration, then render. | The renderer fails closed and names the missing setting. It does not invent a default from an operator note or a prompt. |
| F3 | Render the synthetic example, then compare the authored profile and each referenced agent package with their pre-render copies. | The authored profile is unchanged. Each package still has `initial_state: disabled`. Observed state stays disabled. |
| F4 | Point the profile at an adapter that omits disable or lease fencing, and leave the group builds unchanged. | Validation fails and names the missing adapter capability. Group duties stay as the builds already assign them. |
| F5 | Point one package or binding at another environment, add a duplicate subscription, or submit a work item with no type or two types. Repeat with an inquiry item typed as a governance artifact, and with a privacy item typed as a metric artifact. | The checker exits `1` and names the conflict. Readiness is not assessed. |
| F6 | Request shadow or continuous from disabled, with no matching current evidence and no activation record. | The transition fails. Observed state remains disabled. |
| F7 | Restart a worker after a publication and before completion is recorded, then deliver the same work item to a second worker. | Reconciliation prevents a duplicate pointer move. One worker holds the fenced claim. The other receives a defined non-mutating result. |
| F8 | Leave the factory disabled, then enqueue a factory work item and fire a factory schedule in the simulation. | No factory consumer, worker, tool lease, or page starts. Manual paths continue. Approved versions remain available. |
| F9 | Present a readiness report whose environment, configuration digest, or package revision does not match the candidate. | Readiness fails closed. A green `python3 tests/run.py` does not authorize activation. |
| F10 | Give a cold operator only the rendered candidate, readiness report, and handoff packet, then omit one required restore or disable field from that packet. | Activation or restore fails closed. The operator does not edit a generated manifest to continue. |
| G1 | Change a governance fixture so a fluent draft is published, a finding changes a policy, a conflict is edited away, a drafter accepts risk, an inquiry paraphrases a draft, or a librarian publishes. Repeat with a scan that relabels data, a disposition during a cited legal hold, or personal data copied into the artifact store. | The matching checker exits `1` and names the failed case. |
| G2 | Delete one metric evaluation bullet from FIRST-PRINCIPLES section 13.4 while `builds/metrics.md` repeats the original list. Repeat for the Orchestrator, governance, privacy, and shared workers. | While the copies remain, the drift check exits `1` and names the missing bullet. |
| G2 | Remove the metric citation to FIRST-PRINCIPLES section 13.4, or point it to section 13.3. Repeat for the other builds. | The citation check exits `1` and names the missing or wrong target. This mutant applies to copied and citation-only builds. |
| G2 | Leave FIRST-PRINCIPLES section 13.7 step 4 as "Copy the evaluation failures" after the citation-only target lands. | The rewrite-rule check exits `1` and names section 13.7. |
| G3 | Insert `gold promotion` or `single source of truth` into `builds/shared.md` as an operating label, or mark a skipped approval as publication. | The vocabulary or act scan exits `1` and names the banned phrase or the wrong act. |
| G4 | Edit a cited count so the binding-mutant sentence no longer matches the checker output of `15`. | The count lock exits `1` and names the stale count and the checker count. |
| G5 | Remove the `python3 tests/run.py` instruction from `AGENTS.md`. | The maintainer-procedure check exits `1`. |
| G6 | Open a pull request and attempt to merge it with a failing `checks` job, or with no independent review. After protection is on, also attempt a direct push to `main`. | The host refuses the merge or the push. |
| G7 | Edit a stored verification artifact so a recorded failure becomes a pass, then rerun verification for the same revision. Also run the governance harness on a fixture whose inquiry paraphrases a draft. | Verification exits `1` and names the rewritten artifact or digest mismatch. The harness names the draft citation. |
| G8 | Change a human-gated path, a promise, a publication right, a schedule, an identity, a resource scope, or an operating limit without the named owner review. | Automation cannot merge the change or advance the candidate. |
| G9 | Run `python3 environments/templates/check_templates.py` with no `--dir`, or offer a binding record that still contains `FILL` as configuration. | The checker exits non-zero. The suite does not treat the omitted or incomplete input as a pass. |
| G10 | Start two processes that reserve the same environment, artifact id, revision, and decision id against the durable store double. | One publication succeeds. The second is denied before any second pointer move. |

The same pull requests must also keep these end-to-end proofs:

| Mutant | Required result |
| --- | --- |
| Import template and run the normal setup and validation commands | No live connection, runtime resource, or activation |
| Render the synthetic example twice | Same configuration and digest; observed state remains disabled |
| Remove a required scheduler, queue, retry, audit, or operator field | Checker names the missing field and fails closed |
| Exceed retry, concurrency, queue-age, retrieval-size, or cost bounds | New work is bounded, queued, halted, or escalated as declared; no silent reset |
| Revoke a lease between authorization and provider mutation | Provider rejects the stale write |
| Disable while work is in flight | No new claims; declared drain, transfer, and duplicate reconciliation occur; approved versions remain available |
| Restore the prior candidate | Old configuration and safe operation resume without editing generated manifests |
| Attempt to publish during a halt, or to treat a working copy as approved | The privileged act is withheld. The last approved version stays approved |
| Run inquiry-only without drafting, certification, or privacy tools | The selected path cites or withholds; no drafting group, certification, or privacy assessment opens |
| Run a governance item or a privacy item | The item keeps its own type, tools, and evidence. It does not take a metric type or a metric tool |
| Change a metric definition after a conflict is open, then retry the same execution | The retry preserves the recorded conflict; it cannot publish a preferred definition |
| Replay a decision id, or present a decision for another revision | Publication is denied. No second pointer move occurs |

## 7. Ownership and non-goals

### 7.1 Human gates remain in force

Dan, the named template owner, or the named owner in an adopter's live builds reviews changes to:

- [FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md), in-force library notes, retired labels, builds, and skills.
- Agent packages, environment records, and factory profiles that change selected authority, identities, resource scopes, schedules, or limits.
- Activation policy, required readiness evidence, and human escalation paths.
- Branch protection where repository automation merges changes.
- Every [promise](../library/in-force/promise.md) and every [human gate](../library/in-force/human-gate.md).

The program owner holds policy and standard meaning, glossary definitions that other artifacts cite, metric definitions, certification, ownership and stewardship assignment, the classification scheme, and the retention schedule. The compliance owner holds control adoption, regulatory scope, residual-risk acceptance, evidence sufficiency for those items, exception grants, new purposes, and cross-border transfers. If one person holds both owner roles, each promise still needs its own decision.

Factory automation may propose a change or activation. It may not approve its own proposal. A green repository suite, filled YAML file, successful render, critic pass, monitor finding, or model response is not a human approval. A working copy does not satisfy a human gate. A skipped interview answer is not evidence.

### 7.2 Configuration ownership

| Concern | Accountable source |
| --- | --- |
| Group duties, spans, acts, and human gates | Existing builds and library |
| Selected customer outcome and capability prerequisites | Deployment checkpoint, capability catalog, and scoped environment evidence |
| Environment facts and limits | Designated environment-record writers and responsible owners |
| Group identities, tools, and security controls | Reviewed agent packages and security policy |
| Factory composition and desired mode | Reviewed factory profile |
| Provider-specific implementation | Versioned runtime adapters, outside model-generated content |
| Observed state and transition history | Runtime or rollout controller, with independent audit |
| Activation, pause, disable, restore, and manual continuation | Named operator and required human approvers |
| Publication, certification, meaning, ownership, classification, and retention | Program owner |
| Control adoption, regulatory scope, residual risk, exceptions, new purposes, and transfers | Compliance owner |

### 7.3 Non-goals

This plan does not:

- Start a live factory in this template repository or require one for an adopter.
- Provision an artifact store, evidence store, blackboard, catalog, scanner, GRC product, queue, ticket tool, identity provider, or paging service by default.
- Require every group, all capabilities, or the eight-line [cover a use case](../skills/cover-use-case.md) list before factory mode.
- Make continuous operation mean continuous human-gate removal, unlimited autonomy, or constant worker activity.
- Turn repository maintainers into runtime operators, or rollout assistance into a new team seat.
- Commit adopter-specific credentials, source excerpts, personal data, or environment facts to the public template.
- Invent universal numeric retention periods, classification labels, cost limits, retrieval limits, retry counts, or observation windows. The owners and environment records own those values.
- Require a particular cloud, agent framework, catalog product, or deployment provider.
- Build pipelines, train models, grant warehouse access, compute a published number, or sign a legal agreement. Those stay with the data-engineering peer, the data-science peer, or counsel.
- Copy duties from the data-engineering peer, including gold promotion, a query plane, served snapshots, or the 40-station map.
- Copy duties from the data-science peer, including training jobs, registry aliases, evaluation contracts, and serving paths.
- Staff a required catalog, GRC product, semantic layer, consent platform, or discovery scanner. Those products are parameters. Bind one named product on one port when the requester names it.
- Let an agent attest, vote, send a stakeholder message, or speak as the organization.

## 8. Review decisions for Dan

The recommended defaults preserve the current contract and leave environment-specific choices open:

1. **Factory scope:** continuous processing of selected eligible work, with human gates retained—not 24/7 autonomy for every act.
2. **Configuration mechanism:** one declarative factory profile composed with existing rollout records, plus a deterministic renderer and versioned adapters—not a required new platform.
3. **Activation:** explicit assisted transitions through shadow and supervised operation, with continuous mode optional and reversible.
4. **Evaluation lists:** keep one authoritative list per group in FIRST-PRINCIPLES section 13. Every build must cite that list. Compare existing full copies during migration, then prefer citation-only builds. PR 4 updates section 13.7, with Dan's review, so a rebuild cites the failures. Test citation, copy, and rewrite-rule failures.
5. **Verification artifacts:** immutable, content-addressed or tamper-evident records, with the authoritative store outside agent write access.
6. **Cold review:** an independent person or agent for every change; the existing named human owner remains required for authority-bearing changes.
7. **Governance proof:** keep the current 28 labeled scenarios as specification fixtures. Add a local harness for one inquiry, one draft path, one withheld publication, and one monitoring finding before claiming runtime checks of publication safety.
8. **Decision table:** `skills/route-act.md` remains the only act table. Later checks parse that table rather than a second hand-written copy.
9. **Work-type cardinality:** one profile can select several work types, including inquiry and intake. Each work item names exactly one selected type and receives that type's tools, evidence requirements, and gates.
10. **Two owners:** a factory profile names both owners. One approval does not cover the other promise, even when the same person holds both roles.

No decision selects an adopter's artifact store, catalog, scanner, queue, scheduler, or identity provider. Those choices belong in that team's filled configuration and evidence.

## 9. Current baseline

These facts are the starting point for later pull requests. They are not implementation.

- `python3 tests/run.py` exits 0 on `1a6c351`.
- `python3 tools/emit_library.py` would rewrite `library/data-gov/in-force/metric.md`, `glossary.md`, `data-product-owner.md`, `library/in-force/artifact-store.md`, `blackboard.md`, and the registry.
- `validate()` in `environment-binding/binding_prototype.py` accepts `FILL`.
- `environments/templates/check_templates.py` exits 0 when `--dir` is missing.
- `python3 -m rollout.infrastructure --target governance-program` prints a missing-evidence gap and exits 0.
- `builds/metrics.md` omits the "hopes for" evaluation bullet. `builds/privacy.md` omits the transfer-or-new-purpose bullet. Other builds reword or compress section 13 bullets. `builds/orchestrator.md` omits "A refusal stops unrelated work."
- `tests/check_governance.py` copies the route table in `decide()` and still checks watched phrases. `gap_material` is loaded and unused. A second evidence miss remains a send-back.
- The repository has no `AGENTS.md` and no `rollout/agent-package.yaml`.
- GitHub history for this repository shows direct pushes to `main` and no pull-request review trail.

Implementation starts only after this plan is accepted.
