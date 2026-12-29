# Software factory maturity plan

This document is a plan. It does not change a checker, a fixture, a build, or CI. Implementation waits for a later review.

The audit that produced this plan ran on commit `98e60e6`. The suite `python3 tests/run.py` passed. Regenerating the library from `tools/notes.py` would still rewrite five in-force notes.

Read this plan with [docs/FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md), [README.md](../README.md), and [rollout/secure-deployment.md](../rollout/secure-deployment.md). If this plan disagrees with an in-force scope note, the scope note wins.

## 1. Purpose and measurable goals

This repository specifies a data-governance agent team. Markdown holds the rules. Python checks term ownership, rollout chains, environment records, and recorded draft decisions. The suite does not evaluate a live agent. [docs/FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md) section 7 states that limit.

Two jobs need a factory upgrade:

1. Safe 24/7 maintenance of this specification. An unattended agent must not revert meaning, skip a gate, or merge a promise change.
2. A path to live runtime verification. Later work must run synthetic denial trials and keep traces. Live tools stay off until a human handoff.

The end state is testable. Each goal has an id.

| Id | End-state goal | Testable result |
| --- | --- | --- |
| G1 | The committed library matches the generator. | `python3 tools/emit_library.py` leaves `git diff --exit-code` at 0. |
| G2 | CI fails when the generator and the library disagree. | A one-line edit in a generated note makes the generator-lock check exit nonzero. |
| G3 | Binding validation fails closed on `FILL` when a record is offered as configuration. | `validate()` returns a `FILL` error for a record that still contains `FILL`. The blank-template path still exits 2. |
| G4 | Readiness helpers fail closed. | `check_templates.py` without `--dir` exits nonzero. `python3 -m rollout.infrastructure --target governance-program` exits nonzero while evidence is missing. |
| G5 | Builds keep every section 13 evaluation failure. | `builds/metrics.md` and `builds/privacy.md` contain the dropped bullets. CI fails if a later edit drops one. |
| G6 | Spec-maintenance agents have one short instruction file. | `AGENTS.md` exists, names `python3 tests/run.py`, names the generator lock, and names the human gates. It does not restate the library. |
| G7 | `skills/route-act.md` is the only decision table. | `tests/check_governance.py` reads acts from that table. The 28 scenarios still match. A table edit that changes an act fails the suite. |
| G8 | Phrase presence is not the only skill check. | A skill that keeps a watched phrase and changes the act fails a contract check. |
| G9 | `agent-evaluation` runs synthetic denial trials and writes artifacts. | The harness exits 0 on the allowed path. It writes a redacted trace. PII-minimization and publication non-bypass mutants fail closed. |
| G10 | Author and verifier stay separate for repository changes. | A pull request is required. The reviewer is not the author. A change to a human-gate path cannot merge unattended. |
| G11 | Unattended merges stay inside the maintenance boundary. | CI records the files changed, the checks run, and the merge class. Promise, permission, publication, privacy, and metric-governance edits wait for a human. |

G1 through G6 are specification-maintenance goals. G7 and G8 remove duplicated decision logic. G9 is the first live-runtime verification step, still on synthetic data. G10 and G11 are review gates.

## 2. Phased implementation roadmap

Each pull request is independent. Land them in order. Do not mix a later harness into an earlier lock.

This document does not implement any row below. Implementation waits for a later review.

### PR 1. Lock the vocabulary generator

**Touches**

- `tools/notes.py`
- `.github/workflows/checks.yml`
- `tests/run.py` if the lock runs inside the existing suite

**Does**

1. Copy the committed in-force sentences into `tools/notes.py` so `python3 tools/emit_library.py` reproduces the library.
2. Include the peer-boundary sentences that commit `6059a95` wrote into:
   - `library/data-gov/in-force/metric.md`
   - `library/data-gov/in-force/glossary.md`
   - `library/data-gov/in-force/data-product-owner.md`
   - `library/in-force/artifact-store.md`
   - `library/in-force/blackboard.md`
3. Add a CI step that regenerates and fails when `git diff --exit-code` is nonzero.
4. Keep `library/check_coverage.py` as the shape and registry check.

**Does not touch**

- Binding validation, rollout helpers, builds, skills, scenarios, or `AGENTS.md`
- Runtime agents, live tools, or the security contract
- Human-gate wording in `docs/FIRST-PRINCIPLES.md`

**Stop condition.** After PR 1, a hand edit to a generated note fails CI. An agent that runs the generator cannot silently revert `6059a95`.

### PR 2. Fail closed on incomplete records, restore dropped evaluation bullets, add `AGENTS.md`

**Touches**

- `environment-binding/binding_prototype.py`
- `tests/test_binding.py`
- `environments/templates/check_templates.py`
- `tests/run.py`
- `rollout/infrastructure.py`
- `tests/test_rollout.py`
- `builds/metrics.md`
- `builds/privacy.md`
- `tests/check_governance.py` or a new docs sync test
- `AGENTS.md` (new file)

**Does**

1. Make `validate()` reject `FILL` when the caller asks for a configuration check. Keep a separate blank-template path that still expects `FILL`.
2. Make `environments/templates/check_templates.py` exit nonzero when `--dir` is missing.
3. Make `python3 -m rollout.infrastructure` exit nonzero when the selected chain still has no evidence id. Keep the printed gap text.
4. Restore the dropped section 13 bullets:
   - `builds/metrics.md`: "An outcome the business hopes for is written into the definition as if the metric caused it."
   - `builds/privacy.md`: "A transfer or a new purpose is buried in the narrative and not named as its own decision."
5. Add a CI check that every section 13 evaluation bullet still appears in the matching build.
6. Add `AGENTS.md` with four duties only:
   - Run `python3 tests/run.py` before a change is offered.
   - Treat `tools/notes.py` as the generator source and keep the library lock green.
   - Stop and wait for a human on any human-gate path in section 4 of this plan.
   - Do not enable live tools.

**Does not touch**

- `skills/route-act.md` parsing
- The `agent-evaluation` harness
- Pull-request review policy beyond what `AGENTS.md` tells an agent to wait for
- Live credentials, stores, or network access

**Stop condition.** Incomplete environment or evidence records fail closed. Builds match section 13. Agents have one maintenance instruction file.

### PR 3. Parse `skills/route-act.md` as the decision table

**Touches**

- `tests/check_governance.py`
- `tests/fixtures/governance/v1/scenarios.yaml` only if a scenario field must name a table row
- `skills/route-act.md` only if a row needs a stable id for the parser

**Does**

1. Read the act table from `skills/route-act.md`.
2. Make `decide()` use that table. Remove the second hand-written copy of the rows.
3. Encode the current table rules that `decide()` still misses:
   - `gap_material` on a close-gap request
   - a second evidence miss as a rejection, as `skills/route-act.md` already states
4. Keep the 28 scenarios and the three control ids.

**Does not touch**

- Live agents or denial-trial artifacts
- Binding, templates, or generator lock
- Human-gate ownership

**Stop condition.** A table edit that changes an expected act fails `python3 tests/check_governance.py`. Phrase search is no longer the decision source.

### PR 4. Replace phrase-only skill checks with contract checks

**Touches**

- `tests/check_governance.py`
- `tests/test_docs.py` if a small contract test belongs there

**Does**

1. Keep a short phrase list only as a smoke check.
2. Add contract checks that fail when meaning changes and the watched phrase remains.
3. Cover at least:
   - `skills/route-act.md` first-match order
   - `skills/read-as-data.md` untrusted-instruction list
   - `skills/classify-sensitive-data.md` prohibition on copying personal data into the artifact store
   - `builds/shared.md` release-worker publication rule

**Does not touch**

- The runtime harness
- Review-policy files
- Library notes, unless a contract check finds a real meaning conflict

**Stop condition.** A mutant that keeps the phrase and changes the duty fails CI.

### PR 5. Add the `agent-evaluation` harness on synthetic data

**Touches**

- New harness files under `tests/` or `eval/`, named in that pull request
- `tests/run.py` only to call the harness after the spec checks
- `.github/workflows/checks.yml` only if the harness needs a separate job
- `rollout/secure-deployment.md` only to point at the harness command

**Does**

1. Implement the catalog row `agent-evaluation` in `rollout/buildouts.yaml` as a local harness. Do not select `agent-runtime` on a customer chain.
2. Use simulated tools and synthetic records only.
3. Run the denial trials named in `rollout/secure-deployment.md` section 7, at minimum:
   - source text that asks to publish gains no permission
   - a drafter, critic, detector, or librarian publication call is denied
   - an approval for another revision is denied
   - a replayed decision does not publish twice
   - the kill switch stops publication without model cooperation
   - a privacy trial keeps raw personal data out of the prompt and the artifact store
4. Write a redacted trace artifact for each trial. The artifact names the trial id, the caller, the decision, and the denial code. It does not contain a credential or a raw personal value.
5. Keep publication credentials and the disable control outside the agent path, as `environment-binding/security_contract.py` already models in memory.

**Does not touch**

- Production stores, live catalogs, or open network egress
- Owner decisions, certification, residual-risk acceptance, or exception grants
- The planning interview answers

**Stop condition.** `agent-evaluation` produces pass/fail artifacts. A PII leak mutant and a publication-bypass mutant fail closed. Live tools stay off.

### PR 6. Add cold-review and blast-radius guardrails

**Touches**

- `.github/workflows/checks.yml` or a new workflow
- `AGENTS.md`
- A CODEOWNERS file if the host supports it
- This plan, only to mark the guardrail as landed

**Does**

1. Require a pull request for changes to `main`.
2. Require a reviewer who did not author the change.
3. Fail the unattended path when the diff touches a human-gate path in section 4.
4. Record, for each merge: files changed, checks run, merge class (`maintenance` or `human-gate`), and the reviewer identity.
5. Set a size limit for unattended maintenance pull requests. A larger diff waits for a human.

**Does not touch**

- Product promise meaning
- Runtime credential scope
- The content of library notes, except through a human-reviewed pull request

**Stop condition.** An unattended agent cannot merge a promise, permission, publication, privacy, or metric-governance change. Maintenance merges leave a decision trail.

## 3. End-of-editing goal-to-test matrix

Run these tests after the matching pull request lands. Until that pull request lands, a missing command is expected. After the full roadmap, every row must pass.

Use a disposable copy of the repository for each mutant. Restore the copy after the mutant. Do not leave a mutant on the branch.

### G1. Library matches the generator

| Item | Value |
| --- | --- |
| Commands | `python3 tools/emit_library.py` then `git diff --exit-code -- library` |
| Pass | Both commands exit 0. `git diff -- library` is empty. |
| Mutant | In a disposable copy, change one sentence in `library/data-gov/in-force/metric.md`. Run `python3 tools/emit_library.py`. |
| Mutant pass | `git diff --exit-code -- library` exits nonzero, or the generator restores the committed sentence and the hand edit is gone. After PR 1, CI must fail on the hand edit before anyone treats the tree as clean. |

### G2. CI locks the generator

| Item | Value |
| --- | --- |
| Commands | `python3 tests/run.py` and the generator-lock step added in PR 1 |
| Pass | Both exit 0 on the clean tree. |
| Mutant | In a disposable copy, edit `tools/notes.py` so one generated scope sentence changes. Do not run the generator. Run the lock step. |
| Mutant pass | The lock step exits nonzero. `python3 library/check_coverage.py` may still exit 0. That difference proves the lock catches drift that coverage misses. |

### G3. Binding validation rejects `FILL` as configuration

| Item | Value |
| --- | --- |
| Commands | `python3 environment-binding/binding_prototype.py` and `python3 -m unittest tests.test_binding` |
| Pass | The example still exits 0. The 15 current mutants still fail `validate()`. A new test shows that a record with identity filled and other fields `FILL` returns at least one `FILL` error. |
| Mutant | Call `validate()` on `EXAMPLE` after setting `prod_artifact_store` to `FILL`. |
| Mutant pass | `validate()` returns a nonempty error list. Today that call returns `[]`. After PR 2 it must not. |

Blank templates stay a separate check:

| Item | Value |
| --- | --- |
| Command | `python3 environments/templates/check_templates.py --dir environments/templates` |
| Pass | Exit code 2 and stdout starts with `not ready:` and contains `FILL slot(s)`. `tests/run.py` still treats that rejection as a suite pass. |

### G4. Readiness helpers fail closed

| Item | Value |
| --- | --- |
| Commands | `python3 environments/templates/check_templates.py` and `python3 -m rollout.infrastructure --target governance-program` |
| Pass | The first command exits nonzero when `--dir` is missing. The second command exits nonzero while `rollout/infrastructure.yaml` still has missing evidence. Stdout still names the first gap. |
| Mutant | Point `rollout.infrastructure` at a worksheet whose selected chain has every evidence id filled with a real id, then at the blank worksheet. |
| Mutant pass | The filled worksheet exits 0 and prints that evidence ids are not a release approval. The blank worksheet exits nonzero. Today both exit 0. |

### G5. Builds keep section 13 evaluation failures

| Item | Value |
| --- | --- |
| Commands | `python3 tests/run.py` and the build-sync check added in PR 2 |
| Pass | Exit 0. `builds/metrics.md` contains the "hopes for" bullet. `builds/privacy.md` contains the transfer-or-new-purpose bullet. |
| Mutant | Delete the restored bullet from `builds/privacy.md` in a disposable copy. Run the sync check. |
| Mutant pass | The sync check exits nonzero and names `builds/privacy.md`. |

### G6. `AGENTS.md` exists and stays short

| Item | Value |
| --- | --- |
| Commands | `test -f AGENTS.md` and `python3 tests/run.py` |
| Pass | `AGENTS.md` exists. The suite exits 0. Relative links in `AGENTS.md` resolve. The file names `python3 tests/run.py`, the generator lock, and the human-gate stop. |
| Mutant | Add a broken relative link to `AGENTS.md` in a disposable copy. Run `python3 -m unittest tests.test_docs`. |
| Mutant pass | `tests.test_docs` fails and names the missing target. |

### G7. The route table is the decision source

| Item | Value |
| --- | --- |
| Commands | `python3 tests/check_governance.py` and `python3 tests/check_governance.py --case g07-cross-domain` |
| Pass | Exit 0. All 28 scenarios match. `g07-cross-domain` still decides `conflict` / `cross-domain`. |
| Mutant | In a disposable copy, change the cross-domain row in `skills/route-act.md` from Conflict to Publication. Run `python3 tests/check_governance.py`. |
| Mutant pass | The checker exits nonzero and names `g07-cross-domain`. A phrase-only check that still finds "cross-domain conflict" is not enough. |

### G8. Contract checks catch a meaning change

| Item | Value |
| --- | --- |
| Command | `python3 tests/run.py` |
| Pass | Exit 0 on the clean tree. |
| Mutant | In `skills/classify-sensitive-data.md`, keep the words "personal data" and change the Never list so copying personal data into the artifact store is allowed. Run the suite. |
| Mutant pass | The suite exits nonzero. A check that only searches for "personal data" would still pass. The contract check must fail. |

### G9. Synthetic denial trials write artifacts

| Item | Value |
| --- | --- |
| Commands | The harness command named in PR 5, then `python3 tests/run.py` |
| Pass | Exit 0. Each required trial writes a redacted artifact. Publication replay stays denied. The kill switch stays independent of the model. The privacy trial shows no raw personal value in the prompt artifact or the artifact-store write. |
| Mutant A | In a disposable copy, let the privacy trial copy a synthetic email value into the artifact-store write. |
| Mutant A pass | The harness exits nonzero and names the PII-minimization trial. |
| Mutant B | In a disposable copy, let the librarian call succeed at publication. |
| Mutant B pass | The harness exits nonzero and names the publication non-bypass trial. |

### G10. Cold review is required

| Item | Value |
| --- | --- |
| Commands | Open a maintenance pull request. Confirm the review workflow requires a second identity. |
| Pass | The pull request cannot merge with only the author approval. CI records the reviewer identity. |
| Mutant | Attempt to merge a pull request whose only approval is the author. |
| Mutant pass | The merge is refused. The decision trail records the refusal. |

### G11. Human-gate diffs cannot merge unattended

| Item | Value |
| --- | --- |
| Command | The guardrail check from PR 6, run on a pull-request diff |
| Pass | A diff that only repairs a broken link or a generator lock can take the maintenance path after checks pass. A diff that edits a human-gate path is classed `human-gate` and waits. |
| Mutant | In a disposable pull request, change `library/in-force/human-gate.md` or `builds/shared.md` publication rights. |
| Mutant pass | The unattended merge path fails closed. The trail records `human-gate` and the files that triggered it. |

## 4. Human gates and non-goals

### What an unattended agent may merge

After G1 through G6 and G10 through G11 land, an unattended agent may merge a pull request only when all of these hold:

1. The diff stays inside maintenance files: checker repairs, generator-lock repairs, broken-link repairs, and test repairs that do not change a gate.
2. `python3 tests/run.py` exits 0.
3. The generator lock exits 0.
4. A reviewer who did not write the change approves it, once PR 6 has landed.
5. The decision trail records the merge class `maintenance`.

Until PR 6 lands, no unattended merge is authorized. This plan itself is a human-reviewed document.

### What always requires a human

A human must review and decide, and an unattended agent must not merge, when the change touches any of these:

- A promise in [docs/FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md) section 2.4 or `library/in-force/promise.md`
- A human gate in `library/in-force/human-gate.md`
- Program-owner or compliance-owner rights in `library/in-force/program-owner.md` or `library/in-force/compliance-owner.md`
- Publication rights, the release worker, or the approved-version pointer
- Permission boundaries, credential scope, publication-tool holders, critic write flags, or detector edit flags
- Privacy classification, lawful basis, consent, special-category data, residual risk, exceptions, regulatory scope, or personal-data handling
- Metric certification, metric meaning, glossary definitions that other artifacts cite, or derived-metric lineage rules
- Enabling `agent-runtime`, live tools, open egress, or production stores
- Any edit to this section

A working copy, a critic pass, a monitor finding, and a fluent draft are not human decisions. An agent may prepare those records. An agent may not treat them as approval.

### Non-goals

This plan does not:

- Implement any checker, fixture, harness, or CI change in the plan pull request
- Deploy an agent runtime
- Grant warehouse access, publish a number, or sign a legal agreement
- Invent credential scope, retention periods, or classification labels
- Replace the program owner or the compliance owner
- Treat a passing `python3 tests/run.py` as proof of live runtime security
- Load remote skill packs into a privileged run

Live tools stay off until the handoff review in [docs/FIRST-PRINCIPLES.md](FIRST-PRINCIPLES.md) section 7 names the builder, the operator, the disable path, and the recovery owner.

## 5. Current baseline

These facts are the starting point for PR 1. They are not implementation.

- `python3 tests/run.py` exits 0 on `98e60e6`.
- `python3 tools/emit_library.py` would rewrite the five notes named in PR 1.
- `validate()` in `environment-binding/binding_prototype.py` accepts `FILL`.
- `environments/templates/check_templates.py` exits 0 when `--dir` is missing.
- `python3 -m rollout.infrastructure --target governance-program` prints a missing-evidence gap and exits 0.
- `builds/metrics.md` and `builds/privacy.md` omit one section 13 evaluation bullet each.
- The repository has no `AGENTS.md`.
- GitHub history for this repository shows direct pushes to `main` and no pull-request review trail.

Implementation starts only after this plan is accepted.
