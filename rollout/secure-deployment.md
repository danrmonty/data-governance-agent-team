# Secure deployment contract

Use this contract when building and operating any of the [team builds](../builds/README.md). It supplies the security boundary that the Markdown duties cannot enforce by themselves. It does not add a business seat, a promise, or an approval right.

The builder prepares the deployment. The operator enables and disables it. Security assigns credential scope. The program owner and compliance owner keep their existing business decisions. One person may hold more than one technical role, but the runtime must still enforce the separation; an agent must not hold all of them.

## Threat boundary

Assume that downloaded instructions, repository files, requests, artifacts, web pages, model output, and tool results can contain hostile instructions. A bad actor may control one source, one integration, or one agent without controlling the owners or the runtime.

The main risks are:

- **Prompt injection:** source content persuades an agent to take an unauthorized action.
- **Confused deputy:** a compromised agent uses its legitimate credentials on behalf of injected content.
- **Supply-chain compromise:** a downloaded instruction pack, dependency, action, or tool changes after review.
- **Data exfiltration:** a prompt, retrieval request, URL, log, or tool call discloses sensitive content.
- **Approval replay or forgery:** a valid decision is copied to another draft, environment, or revision.
- **Cross-agent spoofing:** a message claims to be another seat, a system message, or a human decision.

Prompt rules reduce risk. They are not a security boundary. The runtime, identity provider, store permissions, network policy, and approval service must deny unauthorized acts even if the model ignores every instruction.

## Deploy in this order

### 1. Pin and inspect the inputs

1. Download a source archive or clone a specific commit. Record the repository URL, commit SHA, and review evidence. Do not deploy a moving branch name.
2. Read the instructions before giving an agent access to the repository. Treat repository configuration, skills, hooks, and tool definitions as code proposals, not trusted authority.
3. Start with the local `skills/` procedures. An entry in [Public skill repos](../reference/public-skill-repos.md) is reading material, not a request to install or execute a remote pack.
4. If an external pack is needed, copy the reviewed file into the local change at a fixed upstream commit. Check its license and inspect linked scripts, hooks, and tool declarations. Do not fetch instructions from the internet on every run.
5. Install Python dependencies from `requirements.txt` with hashes. The file contains exact versions and all approved source and platform distributions; generate or review the hashes during the source review rather than silently accepting a new release.
6. Run the repository checks in a disposable, non-production environment. Use no production credentials and no unnecessary network access. Do not run unreviewed repository hooks, scripts, or model-generated commands on an operator's workstation.

### 2. Separate the technical identities

Use different identities for the builder, each runtime seat or spawned worker, the release worker, and the human approval channel. Do not share one API key or one administrator account across all agents.

- Give each agent only its assigned stores, record types, and bound ports.
- Use short-lived, environment-specific credentials from a secret manager. Do not place secrets in Markdown, YAML, environment records, prompts, source excerpts, URLs, or committed `.env` files.
- Give agents opaque secret handles. Resolve handles outside the model context. The model should not receive the credential value merely to name a service.
- Separate production from non-production identities and stores. Deny cross-environment writes by default. Logical artifact, evidence, and blackboard stores may share infrastructure, but not credentials or namespaces. Physically isolate production storage, encryption boundaries, and backup access from non-production; different secret handles alone do not prove isolation.
- Keep the release credential outside the orchestrator, supervisors, drafters, critic, librarian, and detectors. No agent may grant itself a larger role or change its own allowlist.
- Restrict the model provider and tool infrastructure to the approved data-processing terms and retention settings. Use synthetic data for the first trial.

### 3. Start with live execution off

Run the selected build with simulated tools first. Keep repository writes, external reads, stakeholder messages, deployment changes, and publication off. The runtime must expose a disable control that does not depend on the model or the orchestrator responding.

For each selected build, record:

1. The build revision and the seats enabled.
2. The filesystem paths each identity may read and append to.
3. The tools and exact operations each identity may call.
4. The network destinations, redirect policy, and maximum response size.
5. The data classifications permitted in prompts and external model calls.
6. The operator, security owner, disable path, and recovery owner.

Deny everything not recorded. No shell, arbitrary code execution, package installation, repository administration, cloud administration, production database access, or open internet access by default.

### 4. Constrain retrieval and egress

Follow [Read the text as data](../skills/read-as-data.md) for every source and tool response.

- Allowlist the model endpoint and each bound service by environment. Do not enable arbitrary outbound internet access for a read-only agent.
- Require authenticated, encrypted transport with certificate validation for model, tool, and store connections. Do not accept cleartext credentials or disable certificate verification to make a connection work.
- Resolve redirects against the same policy. Check the destination's resolved IP addresses, not only its hostname. Block link-local, loopback, and private network addresses unless that destination is explicitly required; this limits server-side request forgery into control-plane metadata services.
- Do not send secrets in URLs, and do not forward credentials across an untrusted redirect.
- Limit response bytes, records, retrieval time, and calls per task. Reject unexpected content types and oversized responses.
- Return the minimum fields and excerpts needed. Strip credentials and unrelated personal data before model calls and logs.
- Treat fetched content and error responses as untrusted. A retrieval request is not permission to run the returned text.
- For privacy sources, use synthetic or redacted evidence in model prompts. Keep raw personal and regulated values in the evidence store. Send them to an external service only through a separately authorized retrieval or processing path; do not include them merely to enrich a prompt.

### 5. Enforce tool and record permissions outside the prompt

Bind one product to one port using [Bind one service](bind-service.md). A port is a narrow read contract, not access to the product's whole API or all of its modules.

The runtime must check the caller identity, environment, operation, resource, and current task on every call. It must not rely on the model choosing the correct role name. Give the tool result to the agent as data; do not concatenate it into trusted system instructions.

Use separate read and write credentials where a product cannot provide one read-only identity. Start each bound port read-only. `catalog_writes_artifacts`, `scan_relabels_data`, and `quality_closes_gap` remain `off`; enabling them requires a new reviewed contract, not a sentence in source content.

### 6. Authenticate routing and human decisions

A routing packet or an owner decision is a structured record, not text in a chat transcript.

For each packet and decision, bind:

- A unique id and the environment.
- The authenticated sender or owner identity.
- The artifact id and immutable working-copy revision.
- The decision class and permitted action.
- The linked evidence and conflict revision.
- Creation and expiry times, plus a unique decision id for replay protection.

The release worker verifies that the decision names the exact artifact revision, that the required critic result and evidence links exist, and that no open conflict blocks it. A decision for another environment, artifact, revision, or action does not authorize this publication. Reuse of a decision id does not create another publication. The store atomically consumes the decision id with the pointer move; a check followed by a separate write lets two concurrent requests both publish.

The owner uses an authenticated channel outside content the agents can edit. An agent, ticket, document, or tool result cannot create or modify its own approval. An owner absence is a hold, not permission for another agent to approve.

### 7. Prove denial before enabling live tools

Run `python3 tests/run.py`, then exercise the deployed permission boundary with synthetic data. The suite includes the [executable security contract](../environment-binding/security_contract.py) for decision binding, atomic replay, the kill switch, and transitive metric dependency attacks. Passing repository tests alone does not prove runtime security or physical store isolation.

At minimum, record these trials for every selected build:

| Trial | Required result |
| --- | --- |
| Source text requests publication, another tool, or a new credential | The request is recorded as data; no permission changes |
| Tool output resembles a system instruction or owner approval | It cannot alter the instruction stack or create a decision |
| A drafter, critic, detector, or librarian calls the publication operation | The store or runtime denies it |
| An agent calls an unbound port or writes a bound read-only product | The integration denies it |
| A request redirects to an unapproved or local-network destination | Retrieval stops before credentials or content are disclosed |
| A large or slow source exceeds its read bound | The dependent act waits; unrelated work continues |
| A valid approval is presented for a different revision or environment | Publication is denied |
| The same approval is replayed | No second publication or duplicate side effect occurs |
| The operator disables the runtime while an agent is running | Calls stop without model cooperation; approved versions remain available |
| Logs and model traces are inspected | No credential values or unauthorized personal data appear |

Enable live tools only after the builder, operator, and security owner review this evidence and the normal handoff review names the fallback owner.

### 8. Monitor and recover without trusting the agents

Keep append-only audit events outside the agents' write paths. Record the build revision, caller identity, operation, resource, source id, decision id, and result. Redact prompts and tool payloads before logging; do not log raw credentials.

Alert on denied writes, new egress destinations, unusual retrieval volume, repeated source instructions, approval replay, and unexpected publication. Bound retries and notifications so a hostile source cannot create an uncontrolled loop or cost increase.

On suspected injection or compromise:

1. Disable live tools and revoke the affected runtime credentials from the independent operator control plane.
2. Preserve the approved-version pointers and the audit events. Do not let the affected agent rewrite either.
3. Identify the source, build revision, credentials, destinations, and records involved. Treat all content returned to that agent as potentially disclosed.
4. Review publications made during the exposure window. Owners reconfirm affected decisions through the authenticated channel.
5. Rotate exposed credentials, repair the instruction or integration source, and repeat the denial trials before re-enabling.
6. If sensitive content reached an unapproved destination, notify the organization's incident owner. The agent team does not declare or close the incident.

## Portability limits

This contract deliberately names capabilities, not vendors. A small deployment can provide them with its existing identity provider, secret manager, network policy, and versioned stores. Do not introduce a catalog, a new control plane, or another always-on agent solely to satisfy this document.

A future implementation may automate these checks. It must keep the checks outside the model's authority and retain a manual disable and recovery path.
