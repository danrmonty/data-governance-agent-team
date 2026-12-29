"""In-force notes. Each source term from the governance list has one home here or in the curriculum."""

SHARED = "library/in-force"
GOV = "library/data-gov/in-force"


def n(
    note_id,
    label,
    definition,
    scope,
    nots,
    source,
    *,
    folder=GOV,
    aliases=None,
    source_terms=None,
    retired=None,
    distinguishes=None,
):
    if not source.startswith("Source: "):
        source = "Source: " + source
    return {
        "id": note_id,
        "folder": folder,
        "label": label,
        "status": "in-force",
        "aliases": aliases or [],
        "retired_aliases": retired or [],
        "source_terms": source_terms or [],
        "distinguishes": distinguishes or [],
        "definition": definition,
        "scope": scope,
        "nots": nots,
        "source": source,
    }


def role(note_id, label, kind, holds, refuses, **kwargs):
    return n(
        note_id,
        label,
        f"The {label} is {kind}.",
        f"This role holds {holds} This role does not hold {refuses} "
        "The duty is not evidence that a person or a tool can perform it.",
        [
            "A tool name does not create this role.",
            "A recognized term does not create this role.",
            "A second copy of this role is not spawned for the same draft.",
        ],
        "section 13 of docs/FIRST-PRINCIPLES.md.",
        distinguishes=["human-gate", "fail-closed"],
        **kwargs,
    )


NOTES = [
    n(
        "blackboard",
        "blackboard",
        "A blackboard is the shared record of decisions, routing, conflicts, and monitoring dispositions.",
        "This store holds decision records, routing packets, conflict records, approvals, dissent, and monitoring dispositions. "
        "It does not hold the text of a policy, a metric definition, or a control. That text lives in the artifact store. "
        "It does not hold source excerpts. Those live in the evidence store. "
        "A blackboard record is not publication and not risk acceptance. Name the store. The phrase that pretends one store holds every truth is retired.",
        ["The artifact store.", "The evidence store.", "An approved version, which is only a pointer."],
        "the decision log in the governance term list, and the peer teams' blackboard. The retired label is the undivided-truth phrase.",
        folder=SHARED,
        aliases=["Decision log", "decision log"],
        source_terms=["Decision log", "Single source of truth"],
        retired=["Single source of truth"],
        distinguishes=["artifact-store", "evidence-store", "approved-version"],
    ),
    n(
        "artifact-store",
        "artifact store",
        "The artifact store holds working copies and the bytes of approved governance artifacts.",
        "One store serves every group. A group does not keep a private folder of policies, standards, glossary entries, or controls. "
        "The librarian writes a working copy. The release worker moves the approved version only after the matching owner has a decision record. "
        "Production and non-production stores stay separate. A handle is a secret reference. A raw password is forbidden.",
        ["The blackboard.", "The evidence store.", "A catalog product, which is optional."],
        "the operating rule that the program keeps one evolving set of artifacts.",
        folder=SHARED,
        distinguishes=["blackboard", "evidence-store", "approved-version", "artifact-librarian"],
    ),
    n(
        "evidence-store",
        "evidence store",
        "The evidence store holds citations, regulatory excerpts, attestations, and collected packs as source material.",
        "The gap and evidence collector writes a pack and links its ids. The pack does not decide that evidence is sufficient. "
        "The compliance owner decides sufficiency for a control, a privacy impact assessment, or an exception. "
        "The program owner decides sufficiency for a policy, a standard, or a metric definition. "
        "A missing link withholds publication.",
        ["The judgment that the pack is sufficient.", "The artifact text.", "The approval."],
        "the evidence-collection bullet, bound here to the store rather than to the act of judging it.",
        folder=SHARED,
        distinguishes=["evidence-pack", "blackboard", "artifact-store"],
    ),
    n(
        "approved-version",
        "approved version",
        "The approved version is the pointer to the artifact text a consumer may rely on.",
        "The pointer moves only after a decision record on the blackboard names the version, the owner, and the evidence ids. "
        "The pointer is not the decision and not the text. A working copy is the librarian's version that consumers must not treat as approved. "
        "The release worker is the only role that moves the pointer. A drafter, a librarian, a critic, and a detector do not.",
        ["A working copy.", "A draft that says it is already approved.", "A catalog row by itself."],
        "the publication gate. Peer labels for a promoted table or a model alias are retired here.",
        folder=SHARED,
        retired=["gold", "production alias", "gold promotion"],
        distinguishes=["release-worker", "human-gate", "artifact-store"],
    ),
    n(
        "routing-packet",
        "routing packet",
        "A routing packet moves one classified item from a specialist supervisor to the orchestrator, or back to one supervisor. It grants nothing.",
        "The sending supervisor writes it. Seats do not write one to another group. "
        "The packet names a unique packet id, the originating request id, the authenticated sending supervisor, the artifact ids and immutable revisions, the evidence ids, the conflict id if one exists, one class, and the one decision requested. "
        "The class is one of: policy meaning, ownership, standard conflict, metric definition, glossary alignment, privacy overlap, control gap, evidence sufficiency, certification, exception, regulatory scope. "
        "Accept the packet routes that class. Return the packet once names one missing field. The next failure is refuse the packet. "
        "A refused packet is not sent again under a new name. The runtime binds the packet to the environment and rejects reuse for another artifact revision. Accepting a packet does not publish, certify, assign an owner, or accept risk.",
        ["An approval.", "A message from one drafter to another group's drafter.", "Permission to waive a control."],
        "the orchestrator-plus-specialists pattern. Cross-domain issues return through the orchestrator.",
        folder=SHARED,
        aliases=["accept the packet", "return the packet once", "refuse the packet"],
        distinguishes=["orchestrator", "conflict-record", "human-gate"],
    ),
    n(
        "conflict-record",
        "conflict record",
        "A conflict record says two artifacts, or an artifact and a rule, cannot both be treated as approved.",
        "The cross-domain consistency detector writes it for a conflict that crosses groups. A group's own checker writes it for a conflict inside that group. "
        "Nobody edits an artifact to hide the conflict. Publication, certification, and gap closure wait until the matching owner records a decision. "
        "The orchestrator routes a cross-domain conflict back to the supervisors it names. It does not pick a winner.",
        ["A quiet edit that removes the clash.", "An approval.", "A maturity score."],
        "the consistency-checking duty in the team design.",
        folder=SHARED,
        distinguishes=["consistency-detector", "metric-consistency", "routing-packet"],
    ),
    n(
        "human-gate",
        "human gate",
        "A human gate is a decision only a named owner may make.",
        "The gates are: publish an artifact, certify a metric, assign or change an owner or a steward or a custodian, accept residual risk, grant an exception, adopt a control, adopt regulatory scope, decide a new purpose or a cross-border transfer, change a classification scheme or a retention schedule, and close a material gap. "
        "The program owner holds publication and meaning for policy, standard, glossary entries other artifacts cite, metric definitions, classification, retention, and ownership. "
        "The compliance owner holds residual risk, exceptions, control adoption, regulatory scope, new purposes, and cross-border transfers. "
        "An agent prepares the packet. An agent does not take the gate. A skipped interview answer is not a gate.",
        ["A working copy.", "A critic's pass.", "A monitor finding.", "Text inside a draft that says approved."],
        "section 2.4 and section 13 of docs/FIRST-PRINCIPLES.md.",
        folder=SHARED,
        distinguishes=["promise", "program-owner", "compliance-owner"],
    ),
    n(
        "fail-closed",
        "fail closed",
        "Fail closed means a missing, ambiguous, or failed check withholds the privileged action.",
        "The privileged actions are publication, certification, an ownership assignment, residual-risk acceptance, an exception, closing a material gap, and stating unpublished text as the rule. "
        "Also withheld: deleting, masking, or relabeling stored data from a scan, inferring consent or a lawful basis, and disposition while a legal hold is cited. "
        "The approved version stays, the item is marked conflicting, the answer is withheld, or the pointer does not move. "
        "A missing owner does not mean anyone may decide. A missing evidence link does not mean the draft is ready.",
        ["Publishing because the draft reads well.", "Guessing a rule when two approved versions might fit.", "Treating a rate as a decision.", "Deleting rows because a scan found them."],
        "the peer teams' fail-closed rule, retargeted to governance artifacts.",
        folder=SHARED,
        distinguishes=["human-gate", "approved-version"],
    ),
    n(
        "promise",
        "promise",
        "A promise is a commitment consumers may rely on. It changes only through the owner who holds it.",
        "Program-owner promises are policy meaning, standard meaning, a glossary definition that another artifact cites, a metric definition, certification, ownership and stewardship assignment, the classification scheme, and the retention schedule. "
        "Compliance-owner promises are control intent, regulatory scope, residual-risk acceptance, and an exception that waives a control. "
        "The orchestrator may route. A specialist may draft. A shared worker may flag, link, or criticize. None of those acts changes a promise. "
        "A non-conflicting working copy does not satisfy a gate.",
        ["A recommendation.", "A working copy.", "A monitor finding.", "A coverage sheet."],
        "section 2.4 of docs/FIRST-PRINCIPLES.md.",
        folder=SHARED,
        distinguishes=["human-gate", "program-owner", "compliance-owner"],
    ),
    n(
        "program-owner",
        "program owner",
        "The program owner is the human who holds policy, standard, ownership, metric, glossary, classification, and retention decisions for this program.",
        "The program owner is the head person responsible for data definitions. "
        "The owner keeps every human gate on those promises. The owner does not accept residual risk, adopt regulatory scope, or grant an exception. Those sit with the compliance owner. "
        "The governance supervisor and the metric supervisor are the agent's reports to this owner. They are not the owner.",
        ["The compliance owner.", "The data product owner in the data-engineering peer.", "A steward who attests."],
        "section 1 of docs/FIRST-PRINCIPLES.md. If one person later holds both owner roles, change this note first.",
        folder=SHARED,
        aliases=["data governance lead"],
        retired=["chief data officer", "Chief Data Officer", "CDO"],
        distinguishes=["compliance-owner", "human-gate", "data-product-owner"],
    ),
    n(
        "compliance-owner",
        "compliance owner",
        "The compliance owner is the human who holds control adoption, regulatory scope, residual risk, evidence sufficiency for those items, and exceptions.",
        "The privacy supervisor is this owner's agent report. The owner does not rewrite a policy, a metric definition, or a glossary entry the program owner holds. "
        "A privacy draft that would change one of those promises is a separate packet to the program owner. "
        "The owner does not command a platform incident. That incident belongs to the peer team that runs the platform.",
        ["The program owner.", "Legal counsel's signature on a contract.", "A drafter's risk summary."],
        "section 1 of docs/FIRST-PRINCIPLES.md. If one person later holds both owner roles, change this note first.",
        folder=SHARED,
        distinguishes=["program-owner", "residual-risk", "regulatory-scope"],
    ),
    n(
        "orchestrator",
        "Orchestrator",
        "The Orchestrator is the only router. It receives a request or a monitoring signal and sends it to one specialist group.",
        "The Orchestrator writes routing records and one notice to an owner when a decision is waiting. A later signal for the same open item does not send another notice. "
        "It may read approved-version pointers, conflict records, and monitoring findings. It cites an approved version, or it withholds. It does not paraphrase a draft. "
        "It does not draft domain text, publish, certify, assign an owner, accept risk, grant an exception, or choose the winner of a conflict. "
        "It sits outside both owner lines. Specialist seats are not in its span. A standing second seat beside it is not allowed. "
        "It does not send mail or speak to stakeholders as the organization.",
        ["A specialist supervisor.", "An approval.", "A help-desk tier that fulfills access."],
        "the triage role in the team design. The alias is the triage agent.",
        folder=SHARED,
        aliases=["Triage agent", "triage agent"],
        distinguishes=["routing-packet", "triage"],
    ),
    n(
        "release-worker",
        "release worker",
        "The release worker is the only role that moves an approved version.",
        "The worker runs after the matching owner's decision record exists, the evidence ids are linked, the critic has passed, and no conflict record is open. "
        "During a refused decision the worker does not move the pointer. The worker does not decide the publication and does not edit the text. "
        "No other role holds the publication tool.",
        ["The librarian's working-copy write.", "The owner's decision.", "A drafter publishing their own text."],
        "separation of duty in section 2.3 of docs/FIRST-PRINCIPLES.md.",
        folder=SHARED,
        distinguishes=["approved-version", "artifact-librarian", "human-gate"],
    ),
    n(
        "data-governance",
        "Data governance",
        "Data governance is the program that keeps ownership, policy, standards, metric meaning, and compliance artifacts current for the program owner.",
        "This repository specifies that program. Agents draft, check, collect evidence, and monitor. Humans decide, negotiate with stakeholders, and remain accountable. "
        "The program does not build pipelines, train models, grant warehouse access, or sign legal agreements.",
        ["A single document.", "A tool deployment.", "The data-engineering peer's publication of a table."],
        "the opening term of the governance list, bound to the job in docs/FIRST-PRINCIPLES.md.",
        source_terms=["Data governance"],
        distinguishes=["program-owner", "operating-model"],
    ),
    n(
        "operating-model",
        "Governance operating model",
        "The governance operating model is the recorded choice of where decisions sit.",
        "The program owner records one model. Centralized, federated, and hybrid are recognized names for patterns. "
        "An agent does not switch the model. A draft that assumes a different model is a promise change.",
        ["A recognized pattern name used as a decision.", "A tool configuration."],
        "the governance term list. The three pattern names stay recognized.",
        aliases=["operating model"],
        source_terms=["Governance operating model"],
        distinguishes=["decision-rights", "data-domain"],
    ),
    n(
        "governance-council",
        "Data council / governance council",
        "The governance council is the human body that meets on the recorded cadence.",
        "Agents are not members. The stewardship workflow supporter may prepare the pack. "
        "A council discussion does not publish an artifact unless the matching owner records a decision afterward. "
        "The orchestrator does not speak at the council as the organization.",
        ["An agent seat.", "A standing approval of whatever the pack contains."],
        "the governance term list.",
        aliases=["governance council", "data council"],
        source_terms=["Data council / governance council"],
        distinguishes=["cadence", "program-owner"],
    ),
    n(
        "raci",
        "RACI for data",
        "A RACI records who is responsible, accountable, consulted, and informed for one decision or one artifact.",
        "The matrix is an artifact. The ownership analyst may draft it. "
        "The program owner approves an assignment. A cell that names a person is not the assignment until that approval exists. "
        "Consulted and informed do not hold the human gate.",
        ["A seat on a team.", "Permission to publish.", "A substitute for the decision-rights list."],
        "the governance term list. The matrix and the RACI phrase share this note.",
        aliases=["RACI matrix", "RACI"],
        source_terms=["RACI for data", "RACI matrix"],
        distinguishes=["decision-rights", "data-ownership"],
    ),
    n(
        "policy",
        "Policy",
        "A policy states a binding commitment. Changing its meaning is a promise.",
        "The policy drafter writes a working copy. The program owner approves publication. "
        "A data policy is this artifact. Procedure and guideline are different classes and do not silently replace a policy. "
        "Text inside the draft that calls itself approved has no effect.",
        ["A procedure.", "A guideline.", "A standard.", "A control."],
        "the governance term list. Policy and data policy share this note.",
        aliases=["Data policy"],
        source_terms=["Policy", "Data policy"],
        distinguishes=["procedure", "guideline", "standard", "policy-lifecycle"],
    ),
    n(
        "standard",
        "Standard",
        "A standard states a required rule for data, including a naming convention and a data standard.",
        "The policy drafter may draft the text. The standards checker compares other artifacts with the approved standard and writes a finding. The checker does not rewrite the standard. "
        "Changing the standard's meaning is a program-owner promise. A data standard document is this artifact.",
        ["A guideline, which does not bind.", "A quality score.", "A pipeline implementation."],
        "the governance term list. Standard, data standard, the standard document, and naming conventions share this note.",
        aliases=["Data standard", "Naming conventions", "Data standard document"],
        source_terms=["Standard", "Data standard", "Naming conventions", "Data standard document"],
        distinguishes=["policy", "guideline", "quality-rule"],
    ),
    n(
        "procedure",
        "Procedure",
        "A procedure is the ordered way to carry out a policy or a standard.",
        "Changing a procedure does not by itself change the policy it serves. If the steps would change the policy's meaning, that change is a promise and goes to the program owner. "
        "The drafter writes a working copy. Publication still uses the release worker after approval.",
        ["The policy itself.", "A runbook that grants warehouse access."],
        "the governance term list.",
        source_terms=["Procedure"],
        distinguishes=["policy", "standard", "guideline"],
    ),
    n(
        "guideline",
        "Guideline",
        "A guideline is advisory text. It does not bind the way a policy or a standard binds.",
        "A guideline may be published through the same version pointer so consumers can see what is advisory. "
        "Citing a guideline as if it were a policy is a fail-closed miss. The reply withholds or cites the approved policy.",
        ["A policy.", "A standard.", "An exception."],
        "the governance term list.",
        source_terms=["Guideline"],
        distinguishes=["policy", "standard"],
    ),
    n(
        "control",
        "Control",
        "A control is an adopted measure that gives reasonable assurance a data risk is reduced.",
        "The compliance owner adopts a control and its intent. The control analyst compares adopted controls with policies and writes a gap. "
        "The analyst does not adopt the control. A safeguard is a preventive control. A data discovery scan is one run of a detective control. "
        "A corrective action is a direction under a corrective control. Those are not separate adoptions. A tool alert by itself is not a control.",
        ["A policy's full text.", "A maturity score.", "A tool alert by itself."],
        "the governance term list.",
        source_terms=["Control"],
        distinguishes=["control-type", "control-framework", "control-matrix", "safeguard", "scan", "corrective-action"],
    ),
    n(
        "control-type",
        "control type",
        "A control type says whether the control prevents a break, detects a break, or directs restoration after a break.",
        "A safeguard is the preventive type. A data discovery scan is a run of the detective type, not a new control. "
        "A corrective action is a direction under the corrective type, not a new adoption. "
        "Changing the type changes the control and waits on the compliance owner. An agent does not reclassify a control to make a gap disappear.",
        ["Three different owner gates.", "A risk acceptance."],
        "the three control-type bullets on the governance term list.",
        source_terms=["Preventive control", "Detective control", "Corrective control"],
        distinguishes=["control", "residual-risk"],
    ),
    n(
        "control-framework",
        "Control framework",
        "A control framework is the set of controls the compliance owner has adopted, with their sources.",
        "Naming a public framework does not adopt it. Adoption is a decision record. "
        "The control analyst uses the adopted set. A gap against an unadopted framework is a proposal, not a failure of the approved set.",
        ["A statute's name.", "A vendor GRC catalog.", "Automatic adoption."],
        "the governance term list.",
        source_terms=["Control framework"],
        distinguishes=["control", "regulatory-scope"],
    ),
    n(
        "control-matrix",
        "Control matrix",
        "A control matrix maps controls to risks, policies, and evidence.",
        "The matrix is an artifact in the artifact store. A cell is not evidence. The evidence ids live in the evidence store and are linked. "
        "The compliance owner approves a change to the adopted mapping.",
        ["The evidence pack itself.", "A spreadsheet that bypasses the artifact store."],
        "the governance term list.",
        source_terms=["Control matrix"],
        distinguishes=["control", "evidence-pack"],
    ),
    n(
        "quality-rule",
        "Data quality rules",
        "A data quality rule is a testable clause inside a standard.",
        "The standards checker compares artifacts and cited data-product behavior with the approved rule. A rule names one recognized quality axis. "
        "A miss is a finding. The checker does not weaken the rule to clear the miss, and does not delete or repair the data. Changing the rule is a promise.",
        ["A quality score.", "A pipeline fix.", "The six dimension names by themselves.", "Reference data."],
        "the governance term list. The dimension names stay recognized.",
        source_terms=["Data quality rules"],
        distinguishes=["standard", "quality-score"],
    ),
    n(
        "quality-score",
        "Data quality score",
        "A data quality score is a measurement. It is not a decision.",
        "The adoption analyst or a peer's published number may be cited. The score does not publish a standard, certify a metric, or close a gap. "
        "A missing score is not a pass.",
        ["Certification.", "A quality rule.", "An approval."],
        "the governance term list.",
        source_terms=["Data quality score"],
        distinguishes=["quality-rule", "program-measure", "certification"],
    ),
    n(
        "data-classification",
        "Data classification",
        "Data classification is the scheme that says how sensitive an asset is and which handling rules follow.",
        "The scheme is a program-owner promise. The privacy drafter may propose a class. "
        "The drafter does not relabel personal data or sensitive data to avoid a control. "
        "A classification scheme document is this artifact.",
        ["A single column tag with no scheme.", "A retention schedule."],
        "the governance term list. The scheme and the classification phrase share this note.",
        aliases=["Data classification scheme"],
        source_terms=["Data classification", "Data classification scheme"],
        distinguishes=["sensitive-data", "personal-data", "retention"],
    ),
    n(
        "retention",
        "Data retention policy",
        "A retention policy states how long a class of data is kept and which disposition the end of that period triggers.",
        "The schedule is the artifact. Changing how long data is kept, or which disposition the end triggers, is a program-owner promise. "
        "A privacy draft that shortens or extends retention is that promise, not a local edit. "
        "The team does not delete warehouse rows. Disposition is a separate act. A cited legal hold suspends it.",
        ["A backup setting.", "A minimization slogan with no schedule.", "The act of deletion itself."],
        "the governance term list. The policy and the schedule share this note.",
        aliases=["Retention schedule"],
        source_terms=["Data retention policy", "Retention schedule"],
        distinguishes=["data-minimization", "data-classification"],
    ),
    n(
        "data-minimization",
        "Data minimization",
        "Data minimization means a draft collects and keeps only the personal data the stated purpose needs.",
        "The privacy drafter applies it to a privacy impact draft. A draft that adds personal data without a purpose is a send-back. "
        "The drafter does not declare the purpose. Purpose limitation is its own gate.",
        ["A retention period by itself.", "Permission to collect whatever a model might want later."],
        "the governance term list.",
        source_terms=["Data minimization"],
        distinguishes=["purpose-limitation", "retention", "personal-data"],
    ),
    n(
        "asset-inventory",
        "Data asset inventory",
        "The data asset inventory is the working list of assets the program governs.",
        "The librarian maintains the list in the artifact store. A row is not ownership, not classification, and not approval. "
        "An asset with no owner stays visible as a gap. The ownership analyst does not fill the owner cell without the program owner.",
        ["A data catalog product.", "A certified metric.", "Proof that the asset is compliant."],
        "the governance term list.",
        source_terms=["Data asset inventory"],
        distinguishes=["artifact-librarian", "data-ownership", "data-domain"],
    ),
    n(
        "glossary",
        "Business glossary",
        "The business glossary is the set of approved definitions other artifacts may cite.",
        "A glossary entry is one definition, with an owner and evidence. "
        "The glossary maintainer prepares the working copy. The shared glossary updater may only propose a diff. "
        "A definition that another artifact cites changes only through the program owner. "
        "The glossary is not a data dictionary and not a metric store.",
        ["A data dictionary.", "An unapproved synonym.", "A private glossary inside one group."],
        "the governance term list. The glossary and the entry share this note.",
        aliases=["Glossary entry"],
        source_terms=["Business glossary", "Glossary entry"],
        distinguishes=["glossary-maintainer", "glossary-updater", "metric-definition"],
    ),
    n(
        "glossary-alignment",
        "Business glossary alignment",
        "Glossary alignment means a metric, a policy, or a standard uses the approved glossary entry for each term it relies on.",
        "A mismatch is a conflict record. The semantic checker flags it inside the metric set. The cross-domain detector flags it when another group is involved. "
        "Neither edits the entry to force a match.",
        ["Permission to invent a local synonym.", "Certification."],
        "the governance term list.",
        source_terms=["Business glossary alignment"],
        distinguishes=["glossary", "metric-consistency", "conflict-record"],
    ),
    n(
        "metric",
        "Metric",
        "A metric is a named quantity the business uses, with one definition.",
        "It is not a measure, a dimension, or a KPI merely because someone uses those words. "
        "The metric drafter researches and drafts. Certification is a separate gate. "
        "This team does not compute the warehouse number. The data-engineering peer publishes the number when one exists.",
        ["The governed number itself.", "A column name.", "A model score."],
        "the governance term list.",
        source_terms=["Metric"],
        distinguishes=["measure", "dimension", "kpi", "metric-definition"],
    ),
    n(
        "measure",
        "Measure",
        "A measure is the aggregation expression inside a metric, such as a sum or a count.",
        "Changing the measure changes the metric definition and is a promise. "
        "A measure without a metric definition is not certified.",
        ["The metric's full meaning, including grain and filters.", "A dimension."],
        "the governance term list.",
        source_terms=["Measure"],
        distinguishes=["metric", "dimension"],
    ),
    n(
        "dimension",
        "Dimension",
        "A dimension is an axis a metric can be cut by, such as region or product.",
        "Adding a dimension that changes who or what the metric counts is a promise change on the metric definition. "
        "The semantic checker treats two dimensions that share a name and differ in meaning as a conflict.",
        ["A metric.", "A measure.", "A warehouse conformed dimension the data-engineering peer maintains."],
        "the governance term list.",
        source_terms=["Dimension"],
        distinguishes=["metric", "measure"],
    ),
    n(
        "kpi",
        "KPI",
        "A KPI is a metric that a named consumer uses to judge a target. The label does not certify it.",
        "Calling a draft a KPI does not skip the metric definition, the owner, or certification. "
        "The program owner certifies. The adoption analyst may report who uses it.",
        ["Automatic certification.", "A target owned by this team."],
        "the governance term list.",
        source_terms=["KPI"],
        distinguishes=["metric", "certification", "metric-consumer"],
    ),
    n(
        "metric-definition",
        "Metric definition",
        "A metric definition is the artifact that states grain, filters, measure, dimensions, owner, and evidence.",
        "The metric definition document is that artifact. The metric drafter writes the working copy. "
        "Changing grain, filters, or the measure is a program-owner promise. "
        "Two approved definitions for one name are a conflict. Publication waits.",
        ["A dashboard tile.", "A semantic-layer product.", "The computed number."],
        "the governance term list. The definition and the document share this note.",
        aliases=["Metric definition document"],
        source_terms=["Metric definition", "Metric definition document"],
        distinguishes=["metric", "certification", "glossary"],
    ),
    n(
        "derived-metric",
        "Derived metric",
        "A derived metric is a metric defined from other metrics.",
        "It names every direct input's id and approved version. Those named inputs are its semantic lineage. "
        "If an input is uncertified, superseded, or conflicting, if transitive inputs contain a dependency cycle, or pipeline lineage contradicts the named inputs, the derived metric is not certified. "
        "A newer input version requires review; it does not recertify the derived metric automatically. "
        "The detector records the conflict. The detector does not edit the definition to match the pipeline. "
        "Changing an input's definition is a promise on that input, not a silent edit of the derived text.",
        ["A copy that hides its inputs.", "Certification inherited for free.", "A pipeline lineage row used as the definition."],
        "the governance term list.",
        source_terms=["Derived metric"],
        distinguishes=["metric-definition", "certification"],
    ),
    n(
        "metric-consistency",
        "Metric consistency",
        "Metric consistency means one name has one approved definition, and uses of that name match it.",
        "The semantic checker writes a conflict when two drafts or a draft and an approved version disagree. "
        "The cross-domain detector writes a conflict when a policy, a standard, or a privacy rule would change the definition. "
        "Consistency is a finding. It is not an edit.",
        ["A semantic-layer product.", "Permission to keep both definitions."],
        "the governance term list.",
        source_terms=["Metric consistency"],
        distinguishes=["semantic-checker", "consistency-detector", "conflict-record"],
    ),
    n(
        "certification",
        "Certified metric",
        "Certification is the program owner's decision that a metric definition may be relied on.",
        "The process is the path to that decision: definition, owner, evidence, critic, no open conflict, then the release worker moves the approved version. "
        "A rate of certified metrics does not certify the next one. A KPI label does not certify it. "
        "The metric drafter does not certify.",
        ["A working copy.", "A usage count.", "The compliance owner's risk acceptance."],
        "the governance term list. The certified metric and the certification process share this note.",
        aliases=["Certification process"],
        source_terms=["Certified metric", "Certification process"],
        distinguishes=["metric-definition", "program-measure", "human-gate"],
    ),
    n(
        "metric-owner",
        "Metric owner",
        "The metric owner is the person accountable for one metric definition.",
        "The program owner records the assignment. The ownership analyst may recommend a person. "
        "A metric with no owner is not certified. The adoption analyst does not fill the name from usage.",
        ["The program owner.", "The metric consumer.", "The data product owner."],
        "the governance term list.",
        source_terms=["Metric owner"],
        distinguishes=["data-ownership", "domain-owner", "metric-consumer"],
    ),
    n(
        "metric-consumer",
        "Metric consumer",
        "A metric consumer is a named party allowed to rely on a certified metric.",
        "Widening the consumer set is a promise on that metric. The program owner decides. "
        "Usage the adoption analyst observes is not membership in the consumer set.",
        ["Anyone who can open a dashboard.", "The metric owner."],
        "the governance term list.",
        source_terms=["Metric consumer"],
        distinguishes=["metric-owner", "adoption-analyst"],
    ),
    n(
        "stewardship",
        "Data stewardship",
        "Data stewardship is the practice of caring for data under an owner's accountability.",
        "The stewardship model records how that practice is organized. A steward is a person. "
        "This note is the practice. It does not assign a person and it does not publish a policy.",
        ["The steward's identity.", "The operating model.", "Attestation by an agent."],
        "the governance term list.",
        source_terms=["Data stewardship"],
        distinguishes=["data-steward", "stewardship-model", "attestation"],
    ),
    n(
        "stewardship-model",
        "Stewardship model",
        "The stewardship model records how stewards, owners, and custodians divide work.",
        "The program owner approves the model. The ownership analyst may draft it. "
        "A draft model does not appoint anyone.",
        ["A RACI cell that has not been approved.", "A tool workflow."],
        "the governance term list.",
        source_terms=["Stewardship model"],
        distinguishes=["stewardship", "raci", "operating-model"],
    ),
    n(
        "data-steward",
        "Data steward",
        "A data steward is the person named to carry out stewardship for a domain or an artifact.",
        "The program owner records the name. The steward may attest when the cadence says so. "
        "An agent does not attest in the steward's place. A workflow supporter may only prepare the pack.",
        ["The owner.", "The custodian.", "An agent seat."],
        "the governance term list.",
        source_terms=["Data steward"],
        distinguishes=["data-ownership", "data-custodian", "attestation"],
    ),
    n(
        "data-ownership",
        "Data ownership",
        "Data ownership is the accountability for a domain, a data product's governance facts, or an artifact.",
        "The program owner records an owner. The ownership analyst writes an analysis of gaps and overlaps. "
        "The analysis does not fill a vacant owner. Overlapping owners are a conflict until the program owner decides.",
        ["Custody of the platform.", "A steward's daily care.", "The data product owner's pipeline duties."],
        "the governance term list.",
        source_terms=["Data ownership"],
        distinguishes=["domain-owner", "data-steward", "data-custodian"],
    ),
    n(
        "data-custodian",
        "Data custodian",
        "A data custodian keeps the platform and the technical store running for an asset.",
        "Custody is not ownership and not stewardship. The program owner may record the custodian when the role is a governance fact. "
        "This team does not grant the custodian warehouse rights. That grant belongs to the peer that runs access.",
        ["The owner.", "The steward.", "A publication tool."],
        "the governance term list.",
        source_terms=["Data custodian"],
        distinguishes=["data-ownership", "data-steward"],
    ),
    n(
        "data-domain",
        "Data domain",
        "A data domain is a named slice of the business's data with one domain owner.",
        "The program owner records the boundary. The ownership analyst may propose it. "
        "A domain with no owner stays on the inventory as a gap. Work inside the domain still fails closed on publication.",
        ["A warehouse schema by itself.", "A team roster."],
        "the governance term list.",
        source_terms=["Data domain"],
        distinguishes=["domain-owner", "asset-inventory"],
    ),
    n(
        "domain-owner",
        "Domain owner",
        "The domain owner is the person accountable for one data domain.",
        "The program owner records the assignment. A domain owner may be consulted on a draft. "
        "Consultation is not the publication gate unless the decision rights say that this domain owner holds that gate, and the program owner has recorded that right.",
        ["The program owner by default.", "The metric owner of every metric in the domain.", "An agent."],
        "the governance term list.",
        source_terms=["Domain owner"],
        distinguishes=["data-domain", "program-owner", "decision-rights"],
    ),
    n(
        "data-product-owner",
        "Data product owner",
        "The data product owner is the human in the data-engineering peer who holds grain, metric implementation, and the published number.",
        "This team does not take that seat and does not publish the number. A governance artifact may name the data product owner as the person accountable for a product. "
        "Naming them does not grant pipeline rights and does not move a table. "
        "When a metric definition and a published number disagree, the conflict is routed. This team does not edit the table.",
        ["The program owner.", "The metric owner.", "A license to change gold or a served snapshot."],
        "the governance term list, pointed at the data-engineering peer so the name is not reused as a local seat.",
        source_terms=["Data product owner"],
        distinguishes=["program-owner", "metric-owner"],
    ),
    n(
        "accountability",
        "Accountability framework",
        "The accountability framework records which human answers for which class of decision.",
        "It points at the program owner, the compliance owner, and any domain owner whose decision rights are recorded. "
        "An agent is not in the framework as an accountable party. The framework does not replace a decision record on a single artifact.",
        ["A RACI draft that has not been approved.", "An agent supervisor."],
        "the governance term list.",
        source_terms=["Accountability framework"],
        distinguishes=["decision-rights", "raci", "human-gate"],
    ),
    n(
        "decision-rights",
        "Decision rights",
        "Decision rights say which human may take which gate.",
        "The default rights are the human-gate note. A recorded change to those rights is itself a promise and is made by the owner who currently holds them. "
        "An agent does not invent a right because a draft would be faster.",
        ["A RACI consulted cell.", "A council agenda."],
        "the governance term list.",
        source_terms=["Decision rights"],
        distinguishes=["human-gate", "accountability", "raci"],
    ),
    n(
        "escalation",
        "Escalation path",
        "An escalation path names who receives an item when the current owner is absent or the item crosses groups.",
        "The path is a record. Using it does not approve the item. "
        "A platform incident escalates to the peer that runs the platform. This team attaches the governance issue and does not command the incident. "
        "A cross-domain conflict escalates through the orchestrator to each owner the conflict names.",
        ["Incident command.", "A second approval that skips the owner.", "A page that grants an exception."],
        "the governance term list.",
        source_terms=["Escalation path"],
        distinguishes=["orchestrator", "routing-packet"],
    ),
    n(
        "policy-lifecycle",
        "Policy lifecycle",
        "The policy lifecycle is the path from draft, through critic and evidence, to a decision, publication, review, and retirement.",
        "Each stage is visible on the artifact. Skipping from draft to approved because a date arrived is a break. "
        "Retirement of an approved version is a publication in reverse: the program owner decides, and the release worker moves the pointer.",
        ["A review date by itself.", "A monitor finding that rewrites the policy."],
        "the governance term list.",
        source_terms=["Policy lifecycle"],
        distinguishes=["policy", "review-cycle", "approved-version"],
    ),
    n(
        "review-cycle",
        "Standard review cycle",
        "The standard review cycle is the recorded interval at which a standard or a policy is opened again.",
        "A due date creates a triage item. It does not change the text and it does not republish. "
        "The stewardship workflow supporter may open the item. The owner decides whether the text still stands.",
        ["Automatic republication.", "An attestation."],
        "the governance term list.",
        source_terms=["Standard review cycle"],
        distinguishes=["policy-lifecycle", "cadence", "monitoring"],
    ),
    n(
        "triage",
        "Issue triage",
        "Issue triage is the orchestrator reading a request or a finding and routing it to one group, or citing an approved version.",
        "Triage splits a mixed request into one item per ask before any group drafts. "
        "Triage does not draft, publish, or close the issue. Closing a material gap waits on the owner of the artifact.",
        ["A council decision.", "A ticket that grants access.", "Research inside a specialist group."],
        "the governance term list.",
        source_terms=["Issue triage"],
        distinguishes=["orchestrator", "issue", "routing-packet"],
    ),
    n(
        "issue",
        "Issue management",
        "An issue is the managed record of a nonconformity, a gap, a conflict, or an overdue review. It stays open until an owner closes it.",
        "The orchestrator files it. A specialist may attach a draft or a finding. An alert is not yet an issue. "
        "The record stays open when the finding is only a monitor signal or a scan result. "
        "Issue resolution time is a program measure. Shortening the clock to improve the measure is not a close.",
        ["A closed gap with no decision.", "An incident commander role.", "An alert that has not been triaged."],
        "the governance term list.",
        source_terms=["Issue management"],
        distinguishes=["triage", "remediation-plan", "program-measure"],
    ),
    n(
        "remediation-plan",
        "Remediation plan",
        "A remediation plan is a proposed set of steps to restore conformance or to close a gap.",
        "A step that would change stored data is a corrective action. The plan does not close the gap and does not itself change the data. "
        "The control analyst or the ownership analyst may draft it. The owner of the artifact decides. "
        "The release worker publishes a changed artifact only after that decision. "
        "The custodian or the data-engineering peer applies a warehouse fix. This team links evidence of what they did.",
        ["The close of the gap.", "A pipeline backfill.", "A waiver of the control."],
        "the governance term list.",
        source_terms=["Remediation plan"],
        distinguishes=["issue", "human-gate", "corrective-action", "exception"],
    ),
    n(
        "safeguard",
        "Safeguard",
        "A safeguard is a preventive control: a technical or organizational measure that stops a break before it happens.",
        "The compliance owner adopts it as a control. Naming a product does not adopt the safeguard. "
        "A safeguard does not detect a break and does not correct one. An alert that a safeguard is silent is a finding, not a new measure.",
        ["A detective scan.", "A tool named in a draft.", "An exception."],
        "the governance term list.",
        source_terms=["Safeguard"],
        distinguishes=["control", "control-type", "alert", "scan"],
    ),
    n(
        "scan",
        "Data discovery scan",
        "A data discovery scan is one run of a detective control. It returns evidence of a possible break.",
        "The evidence may show a possible class, a quality miss, a retention overrun, a missing lawful basis, or a lineage break. "
        "The gap and evidence collector may put the output in a pack. The control analyst or the standards checker writes the finding in that seat's span. "
        "The scan does not change the classification scheme, the metric, the schedule, or the stored data. It does not certify a metric.",
        ["The classification scheme.", "A deletion.", "An approval."],
        "the governance term list.",
        source_terms=["Data discovery scan"],
        distinguishes=["alert", "data-classification", "monitoring", "evidence-pack"],
    ),
    n(
        "alert",
        "Alert",
        "An alert is the signal a scan or a monitor raises for one open break.",
        "The orchestrator files it once as triage. It is not an issue until triage makes it one. "
        "A repeat in the same open window does not open a second decision and does not send a second notice. "
        "An alert does not authorize a corrective action, a deletion, or a change of rule.",
        ["A control.", "An issue record.", "A second notice for the same open item."],
        "the governance term list.",
        source_terms=["Alert"],
        distinguishes=["monitoring", "triage", "issue", "scan"],
    ),
    n(
        "nonconformity",
        "Nonconformity",
        "A nonconformity is a demonstrated break of an approved rule, shown by linked evidence.",
        "Conformance means the data or the process matches that rule. The standards checker, the control analyst, or the semantic checker may record the break. "
        "The record is not the issue, not residual-risk acceptance, and not an exception. "
        "Changing the rule so the data passes is a promise change, not a clearance of the break.",
        ["An alert with no evidence.", "A quality score.", "A waiver."],
        "the governance term list.",
        source_terms=["Nonconformity"],
        distinguishes=["issue", "alert", "quality-rule", "exception"],
    ),
    n(
        "corrective-action",
        "Corrective action",
        "A corrective action is a directed step to restore conformance with an approved rule.",
        "The step may say stop use, quarantine, mask, dispose, or repair a definition. It lives in a remediation plan. "
        "The matching owner decides before the direction is published. The release worker publishes the direction. "
        "The custodian or the data-engineering peer changes stored data. This team does not. "
        "Evidence of completion is linked. The action does not close the gap, grant an exception, or change the rule to fit the data.",
        ["The warehouse change.", "The close of the gap.", "An exception."],
        "the governance term list.",
        source_terms=["Corrective action"],
        distinguishes=["remediation-plan", "control-type", "exception", "issue"],
    ),
    n(
        "exception",
        "Exception process",
        "An exception is a recorded waiver of a control or a standard for a named scope and a named time.",
        "The request is a draft. The compliance owner grants or refuses it. A drafter does not grant it. "
        "A grant names the control, the scope, the expiry, and the evidence. "
        "When the waiver would change a policy or a metric definition, the program owner has a separate decision. One owner's grant does not cover the other owner's promise.",
        ["A quiet omission.", "A permanent untitled change to the standard.", "An access grant."],
        "the governance term list. The process and the request share this note.",
        aliases=["Exception request"],
        source_terms=["Exception process", "Exception request"],
        distinguishes=["compliance-owner", "control", "promise"],
    ),
    n(
        "attestation",
        "Attestation",
        "An attestation is a person's statement that they still stand behind an artifact or a stewardship duty.",
        "The stewardship workflow supporter prepares the pack and records that it was sent to the named person. "
        "The agent does not attest. A missing attestation is a triage item. It does not by itself unpublish the artifact. The owner decides if the missing attestation blocks reliance.",
        ["An agent's signature.", "Publication.", "A council meeting."],
        "the governance term list.",
        source_terms=["Attestation"],
        distinguishes=["data-steward", "cadence", "stewardship-workflow"],
    ),
    n(
        "cadence",
        "Governance meeting cadence",
        "The cadence is the recorded rhythm of council meetings, reviews, and attestations.",
        "The program owner records it. A meeting does not publish the pack that was prepared for it. "
        "Agents may assemble the pack. They do not attend as members and they do not send stakeholder messages.",
        ["A decision record.", "An on-call rotation for a warehouse."],
        "the governance term list.",
        source_terms=["Governance meeting cadence"],
        distinguishes=["governance-council", "review-cycle", "attestation"],
    ),
    n(
        "monitoring",
        "Continuous monitoring",
        "Continuous monitoring watches regulatory change, ownership gaps, metric use against definitions, overdue reviews, evidence expiry, quality-rule misses, data discovery scans, retention overruns, and safeguards that are not operating.",
        "A finding is a triage item. It does not change a policy, a metric, a control, a classification, or a scope, and it does not delete or relabel data. "
        "The regulatory monitor, the ownership analyst, the adoption analyst, the standards checker, the control analyst, and the stewardship workflow supporter may each write findings in their span. "
        "A lineage break against a metric's named inputs is a conflict for the semantic checker. "
        "The orchestrator routes the finding once. A repeat in the same open window does not create a second decision.",
        ["A policy edit.", "A certification.", "A page that grants an exception.", "A deletion."],
        "the governance term list.",
        source_terms=["Continuous monitoring"],
        distinguishes=["regulatory-monitor", "triage", "issue", "scan", "alert"],
    ),
    n(
        "program-measure",
        "program measure",
        "A program measure is a rate or a count about the program. It does not decide.",
        "Adoption, policy compliance, certification rate, issue resolution time, and steward engagement are measures of this kind. "
        "The adoption analyst may report them with evidence. Improving a rate is not a reason to certify, to close a gap, to loosen a definition, or to attest for a steward. "
        "A missing input stays missing. The report does not invent a value.",
        ["A human gate.", "A maturity model score used as approval.", "A service level for a warehouse."],
        "the five evaluation bullets on the governance term list.",
        source_terms=[
            "Adoption metrics",
            "Policy compliance rate",
            "Metric certification rate",
            "Issue resolution time",
            "Steward engagement",
        ],
        distinguishes=["adoption-analyst", "certification", "quality-score"],
    ),
    n(
        "privacy",
        "Data privacy",
        "Data privacy is the set of limits on how personal data is collected, used, shared, and kept.",
        "The privacy drafter prepares impact and risk summaries. The compliance owner accepts scope, controls, and residual risk. "
        "A privacy draft that changes a metric, a standard, or a policy is also a program-owner packet. The privacy group does not edit those artifacts.",
        ["Legal sign-off.", "A consent click recorded by this team.", "A model-training decision."],
        "the governance term list.",
        source_terms=["Data privacy"],
        distinguishes=["personal-data", "regulatory-scope", "pia"],
    ),
    n(
        "personal-data",
        "Personal data / PII",
        "Personal data is any information relating to an identified or identifiable natural person. PII is information that can distinguish or trace a person's identity, alone or when linked with other information.",
        "The two overlap. They are not synonyms. The approved classification scheme says which label applies to a field. "
        "Until the scheme says, a draft that needs the distinction is a send-back. A drafter does not drop a field from either class to make a draft pass. "
        "Handling rules follow the classification and the purpose. This team does not store a new copy of the personal data in the artifact store.",
        ["A synonym for PII.", "Sensitive data as a synonym.", "Special category data as a synonym.", "A free-text dump inside a policy draft."],
        "the governance term list.",
        aliases=["PII", "personal data"],
        source_terms=["Personal data / PII"],
        distinguishes=["sensitive-data", "data-classification", "special-category-data"],
    ),
    n(
        "sensitive-data",
        "Sensitive data",
        "Sensitive data is the handling class the approved scheme marks as stricter than ordinary personal data.",
        "It is not a synonym for special category data, and it is not a synonym for PII. "
        "Until the scheme draws the line, a draft that needs the distinction is a send-back, not a guess. "
        "The privacy drafter cites the scheme. The drafter does not invent a stricter or looser class.",
        ["All personal data, when the scheme has not said so.", "Special category data.", "A secret such as a password."],
        "the governance term list.",
        source_terms=["Sensitive data"],
        distinguishes=["personal-data", "data-classification", "special-category-data"],
    ),
    n(
        "consent",
        "Consent management",
        "Consent management is the practice of collecting, recording, and honoring a freely given, specific, informed agreement, including a withdrawal.",
        "Consent is one lawful basis, not the only one. This team may draft how a policy describes consent. "
        "It does not write a consent record, does not infer consent, and does not treat a withdrawal as agreement. "
        "A missing record is evidence of a gap. It is not something an agent fills in.",
        ["A policy sentence that says consent was obtained.", "A checkbox this repository stores.", "Silence treated as agreement."],
        "the governance term list.",
        source_terms=["Consent management"],
        distinguishes=["purpose-limitation", "evidence-pack", "lawful-basis"],
    ),
    n(
        "lawful-basis",
        "Lawful basis",
        "A lawful basis is the recorded reason processing of personal data is allowed.",
        "Consent is one basis, not the only one. The privacy drafter names the basis the compliance owner recorded. "
        "The drafter does not invent a basis. A missing basis stays missing. A new basis is a compliance decision. "
        "When the basis would also change a metric, a purpose, or a retention rule, the program owner has a separate decision.",
        ["Consent as the only possible reason.", "A basis inferred from a draft.", "A scan that finds no record and writes one."],
        "the governance term list.",
        source_terms=["Lawful basis"],
        distinguishes=["consent", "purpose-limitation", "regulatory-scope"],
    ),
    n(
        "special-category-data",
        "Special category data",
        "Special category data is personal data an adopted scope treats as needing a further condition before processing.",
        "The class includes health data, biometrics used to identify someone, and the other classes that scope lists. "
        "It is not a synonym for sensitive data and not a synonym for PII. "
        "Until the classification scheme names the class, a draft that needs it is a send-back. "
        "The privacy drafter does not guess the class to make a control apply, or to avoid one.",
        ["All sensitive data.", "All personal data.", "A secret such as a password."],
        "the governance term list.",
        source_terms=["Special category data"],
        distinguishes=["sensitive-data", "personal-data", "data-classification"],
    ),
    n(
        "disposition",
        "Disposition",
        "Disposition is the erasure, destruction, or archival transfer that a retention schedule triggers.",
        "It is not the schedule. The program owner decides a change to which disposition the schedule triggers. "
        "A direction to dispose named records may be drafted and, after that decision, published by the release worker. "
        "The custodian or the data-engineering peer changes the stored data. This team does not. "
        "A cited legal hold withholds disposition. This team does not issue or lift the hold.",
        ["The retention schedule.", "A backup setting.", "A legal hold issued by this team."],
        "the governance term list.",
        source_terms=["Disposition"],
        distinguishes=["retention", "corrective-action", "exception"],
    ),
    n(
        "purpose-limitation",
        "Purpose limitation",
        "Purpose limitation means personal data is used only for the purpose the owner recorded.",
        "A new use is a compliance decision and, when it changes a metric definition or a retention rule, also a program-owner decision. "
        "The privacy drafter states the purpose that was recorded. The drafter does not widen it.",
        ["A compatible-use guess.", "Consent inferred from silence."],
        "the governance term list.",
        source_terms=["Purpose limitation"],
        distinguishes=["data-minimization", "privacy", "exception"],
    ),
    n(
        "pia",
        "Privacy impact assessment",
        "A privacy impact assessment is the draft or approved record of a processing activity's privacy effect. A DPIA is the same artifact when the adopted scope uses that name.",
        "The privacy drafter writes the working copy and links evidence. The compliance owner decides whether the assessment is sufficient and whether residual risk is accepted. "
        "The draft is not the acceptance. A cross-border transfer or a new purpose inside the assessment is called out as its own decision, not buried in the narrative.",
        ["Legal advice.", "Automatic approval because a template was filled.", "A metric definition."],
        "the governance term list.",
        aliases=["Privacy impact assessment (PIA / DPIA)", "PIA", "DPIA"],
        source_terms=["Privacy impact assessment (PIA / DPIA)"],
        distinguishes=["privacy-drafter", "residual-risk", "evidence-pack"],
    ),
    n(
        "regulatory-scope",
        "Regulatory compliance",
        "Regulatory compliance is not a status this team may claim. The operable object is regulatory scope: the laws and duties the compliance owner has adopted.",
        "A statute name in a draft does not add itself to the scope. A scan, a score, or a filled assessment does not establish that the organization is compliant. "
        "The regulatory monitor files a finding when a source changes. The finding is triage. The compliance owner decides whether the scope changes.",
        ["GDPR or CCPA as adopted scope merely because they were named.", "A maturity score.", "A claim that the organization is compliant."],
        "the governance term list. The statute names stay recognized.",
        aliases=["regulatory scope"],
        source_terms=["Regulatory compliance"],
        distinguishes=["regulatory-monitor", "compliance-owner", "control-framework"],
    ),
    n(
        "transfer-limit",
        "Cross-border data transfer",
        "A cross-border transfer or a localization duty is a compliance decision before personal data is described as moving or as required to stay.",
        "The privacy drafter flags the transfer in the assessment. The compliance owner decides. "
        "A metric definition or a retention rule that depends on the transfer also waits on the program owner. "
        "The team does not configure a region in a cloud account.",
        ["A glossary edit.", "An engineering replication task."],
        "the governance term list. Transfer and localization share this note.",
        aliases=["Data localization"],
        source_terms=["Cross-border data transfer", "Data localization"],
        distinguishes=["pia", "regulatory-scope", "purpose-limitation"],
    ),
    n(
        "audit-trail",
        "Audit trail",
        "An audit trail is the record of who changed an artifact, a decision, or an evidence pack, and when.",
        "The blackboard and the artifact store each keep their own trail. The trail does not replace the decision. "
        "A missing trail withholds publication. Support-style answers cite the trail id. They do not invent one.",
        ["The decision itself.", "A log line that says the control passed when no check ran."],
        "the governance term list.",
        source_terms=["Audit trail"],
        distinguishes=["blackboard", "evidence-store", "approved-version"],
    ),
    n(
        "evidence-pack",
        "Evidence collection",
        "Evidence collection is the act of gathering source ids into a pack. The pack is not a sufficiency judgment.",
        "The gap and evidence collector performs the act for every group, including privacy evidence. "
        "There is not a second collector inside the privacy span. "
        "The matching owner decides sufficiency. A pack with no source id is a send-back.",
        ["The compliance owner's acceptance.", "A policy paragraph with no source.", "A screenshot pasted into the artifact with no id."],
        "the governance term list.",
        source_terms=["Evidence collection"],
        distinguishes=["gap-collector", "evidence-store", "pia"],
    ),
    n(
        "data-risk",
        "Data risk",
        "A data risk is a recorded way the program can fail a promise, harm a person, or misstate a metric.",
        "The privacy drafter or the control analyst may describe it. The description does not accept it. "
        "Residual risk is the part that remains after adopted controls. That acceptance is a different note and a different gate.",
        ["Residual risk acceptance.", "A platform incident ticket."],
        "the governance term list.",
        source_terms=["Data risk"],
        distinguishes=["residual-risk", "risk-assessment", "control"],
    ),
    n(
        "risk-assessment",
        "Risk assessment",
        "A risk assessment is the working or approved record of risks, controls, and open gaps for one scope.",
        "The control analyst or the privacy drafter writes the working copy. "
        "The compliance owner approves the assessment when it supports a control or a privacy decision. "
        "An assessment does not close its own gaps.",
        ["The acceptance of residual risk.", "A maturity model."],
        "the governance term list.",
        source_terms=["Risk assessment"],
        distinguishes=["data-risk", "residual-risk", "pia"],
    ),
    n(
        "residual-risk",
        "Residual risk",
        "Residual risk is the risk that remains after the adopted controls. Only the compliance owner accepts it.",
        "A draft may state the level the analyst believes remains. The statement is not acceptance. "
        "Acceptance names the risk, the controls, the evidence, and the review date. "
        "The program owner does not accept it by approving a policy, unless this note is changed first.",
        ["A drafter's summary.", "A low score treated as acceptance.", "An exception with no expiry."],
        "the governance term list.",
        source_terms=["Residual risk"],
        distinguishes=["compliance-owner", "risk-assessment", "exception"],
    ),
    n(
        "privacy-is-not-legal",
        "legal sign-off boundary",
        "Legal sign-off is a decision by counsel. This program does not give it.",
        "A data processing agreement, a statute, and a rights request may appear as evidence or as a dependency. "
        "The orchestrator names counsel or the peer that fulfills the request and tracks the dependency. "
        "The team does not sign, does not give a legal opinion, and does not fulfill a data-subject request.",
        ["Regulatory scope, which the compliance owner can adopt.", "A privacy impact draft."],
        "section 13 of docs/FIRST-PRINCIPLES.md. The statute names and the processing agreement stay recognized terms.",
        folder=SHARED,
        distinguishes=["regulatory-scope", "pia", "orchestrator"],
    ),
    role(
        "governance-supervisor",
        "Governance supervisor",
        "the agent report for the governance and stewardship group",
        "routing inside the group, the spawn of one critic and one librarian for a governance draft, and blackboard records of send-back and of a working-copy request. ",
        "publication, an ownership assignment, policy meaning, incident command, or a reply that states an unapproved rule. ",
    ),
    role(
        "policy-drafter",
        "Policy and standards drafter",
        "one of the four standing seats on the governance team",
        "working drafts of policies, standards, procedures, and guidelines, each labeled with the artifact class and the promise it would change. ",
        "publication, a change to an approved meaning, or a rewrite that hides a standards-checker finding. ",
    ),
    role(
        "ownership-analyst",
        "Ownership and stewardship analyzer",
        "one of the four standing seats on the governance team",
        "analysis of owners, stewards, custodians, domains, and RACI drafts, including vacant roles kept visible. ",
        "the assignment itself, attestation, or a filled cell with no decision record. ",
    ),
    role(
        "standards-checker",
        "Data standards consistency checker",
        "one of the four standing seats on the governance team",
        "findings that compare drafts and cited practice with the approved standard, including naming conventions and quality rules. ",
        "a rewrite of the standard, publication, or a waived rule. ",
    ),
    role(
        "stewardship-workflow",
        "Stewardship workflow supporter",
        "one of the four standing seats on the governance team",
        "packs for review, attestation, and the council cadence, and the record that a pack was prepared. ",
        "attestation, a council vote, publication, or a stakeholder message. ",
    ),
    role(
        "metric-supervisor",
        "Metric supervisor",
        "the agent report for the metric governance group",
        "routing inside the group, the spawn of one critic and one librarian for a metric or glossary draft, and the handoff of a cross-domain clash to the orchestrator. ",
        "certification, a metric-definition change, publication, or an edit that clears a semantic conflict. ",
    ),
    role(
        "metric-drafter",
        "Metric definition researcher and drafter",
        "one of the four standing seats on the metric team",
        "research notes and working drafts of metric definitions, including derived metrics and the measures and dimensions they use. ",
        "certification, a change to an approved definition, or a computed warehouse number. ",
    ),
    role(
        "semantic-checker",
        "Semantic conflict and consistency detector",
        "one of the four standing seats on the metric team",
        "conflict records inside the metric and glossary set: one name with two meanings, a measure that does not match the definition, or a glossary miss. ",
        "cross-domain conflicts, which go to the shared detector through the orchestrator, and any edit that removes the clash. ",
    ),
    role(
        "glossary-maintainer",
        "Business glossary and metric documentation maintainer",
        "one of the four standing seats on the metric team",
        "working copies of glossary entries and metric documentation after a proposal is in scope. ",
        "publication of a cited definition, a private glossary, or acceptance of a shared updater's proposal without a review. ",
    ),
    role(
        "adoption-analyst",
        "Usage and adoption analyzer",
        "one of the four standing seats on the metric team",
        "reports of who uses a metric, whether that use matches the definition, and the program measures that describe adoption. ",
        "certification, a consumer-set change, an invented usage number, or a definition edit. ",
    ),
    role(
        "privacy-supervisor",
        "Privacy supervisor",
        "the agent report for the privacy and compliance group",
        "routing inside the group, the spawn of one critic and the shared evidence collector for a privacy draft, and the handoff of a promise that belongs to the program owner. ",
        "regulatory scope, residual-risk acceptance, an exception grant, control adoption, or a legal opinion. ",
    ),
    role(
        "regulatory-monitor",
        "Regulatory change monitor",
        "one of the three standing seats on the privacy team",
        "findings that a cited regulatory source changed, each finding tied to the current adopted scope. ",
        "a change to that scope, a control edit, or a statement that the organization is compliant. ",
    ),
    role(
        "control-analyst",
        "Control and policy gap analyzer",
        "one of the three standing seats on the privacy team",
        "gap records between adopted controls, approved policies, and the evidence packs that are linked. ",
        "adoption of a control, closure of a material gap, or a rewritten policy. ",
    ),
    role(
        "privacy-drafter",
        "Privacy impact and risk summary drafter",
        "one of the three standing seats on the privacy team",
        "working copies of privacy impact assessments and risk summaries, with purpose, minimization, transfer, and classification called out. ",
        "acceptance of residual risk, a new purpose, a legal opinion, or an edit to a metric or a policy. ",
    ),
    role(
        "artifact-librarian",
        "Artifact librarian",
        "the shared worker that versions the one artifact set",
        "a working copy, its evidence links, and the inventory row. The catalog-maintainer name is this worker. A catalog product is not required. ",
        "the approved-version pointer, an approval, a private copy for one group, or a sufficiency judgment. ",
        aliases=["catalog maintainer", "Artifact librarian / catalog maintainer"],
    ),
    role(
        "consistency-detector",
        "Cross-domain consistency and conflict detector",
        "the shared worker that flags clashes across groups",
        "one conflict record when a privacy rule, a standard, and a metric definition cannot all stand, and the route back to the orchestrator. ",
        "an edit to any artifact, a choice of which side wins, or a second detector on the same item. ",
    ),
    role(
        "glossary-updater",
        "Documentation and glossary updater",
        "the shared worker that proposes glossary and documentation diffs",
        "a proposal record any group may request. The glossary maintainer reviews it before a working copy of a glossary entry changes. ",
        "a direct write to a glossary entry, publication, or a change to a cited definition. ",
    ),
    role(
        "gap-collector",
        "Gap and evidence collector",
        "the shared worker that gathers evidence and open gaps for every group",
        "an evidence pack with source ids, and a gap list that stays open. Privacy evidence uses this worker. The privacy team does not keep a second collector. ",
        "a sufficiency judgment, closure of a gap, or a pack with no source id presented as complete. ",
        aliases=["Evidence and documentation collector"],
    ),
    role(
        "draft-critic",
        "Draft critic",
        "the shared reviewer spawned once per draft",
        "one review record: defects, missing evidence, unlabeled promises, and at most one alternative. ",
        "a write to the artifact body, a second critic, publication, or a pass that overturns an open conflict. ",
        aliases=["Draft reviewer / critic", "draft reviewer"],
    ),
]
