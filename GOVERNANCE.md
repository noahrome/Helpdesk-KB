# Project Constitution

## 1. Purpose

This Constitution defines the persistent operating boundaries for a project using the SDLC Governance Kit (SGK). It governs human contributors, AI agents, implementation tools, and delivery functions.

The objective is **decision traceability from idea to production**. Every production capability must retain visible lineage:

**Need → Decision → Requirement → Architecture → Sprint → Implementation → Test → Review → Approval → Release → Operation**

Project-specific details may extend this Constitution. They may not silently weaken or contradict a higher authority.

## 2. Normative language, applicability, and policy status

The key words `MUST`, `MUST NOT`, `REQUIRED`, `SHOULD`, `SHOULD NOT`, and `MAY` in SGK documents are to be interpreted as described in [BCP 14](https://www.rfc-editor.org/info/bcp14) when, and only when, they appear in all capitals. Lowercase uses retain their ordinary meaning.

This Constitution is reusable project governance. A released repository, tag, or distribution artifact identifies an SGK version; it does not make SGK approved or effective City policy. Formal City effect requires the authorized City adoption process and a controlled policy-administration record.

Current policy-administration state:

| Field | Controlled value |
|---|---|
| Policy title | SDLC Governance Kit (SGK) |
| City policy identifier | TBD — owner: City policy authority |
| SGK owner and accountable approval authority | Enterprise AI Manager |
| City policy owner | TBD — owner: City adoption authority |
| City approving authority | TBD — owner: City adoption authority |
| Approval, effective, and next-review dates | TBD — owner: City adoption authority |
| Policy version | `1.0.0-dev.8` publication review edition; not yet an authorized final release |
| Superseded policy | None identified |
| Applicability | Pre-adoption distribution; City applicability not yet effective |
| Exception authority and process | Enterprise AI Manager for SGK itself; project governance authority under Section 16 for adopting-project use; formal City policy exceptions remain subject to controlling law and City policy |
| Official publication location | TBD — owner: City records/policy authority |
| Related City policies, standards, and procedures | Controlled references required before City policy effect |

For SGK itself, the Enterprise AI Manager is the accountable approval authority for all SGK authorizations, including content, security and privacy disposition, exceptions and risk decisions within the Enterprise AI Manager's assigned authority, release-candidate acceptance, and final authorization of the SGK distribution. The Enterprise AI Manager MUST consult the CISO on material cybersecurity matters, Legal on material privacy, legal, records, regulatory, or disclosure matters, and other City subject-matter authorities when their assigned responsibilities are materially implicated. Material consultation and its disposition MUST be recorded. Consultation informs the decision and does not transfer final SGK authorization authority. Applicable law or formally adopted City policy that requires concurrence or assigns a decision to another authority remains controlling.

For the SGK v1.0 distribution, the Enterprise AI Manager has directed CISO/Legal consultation to continue outside the publication build. The sequencing decision is recorded in `docs/planning/sgk-v1-review/12-publication-closeout.md`. Consultation is not represented as complete and is not a prerequisite to completing this build; subsequent findings follow controlled revision. This distribution-specific decision does not waive controlling law or formally adopted City policy, confer release approval on an AI agent, or transfer to adopting projects.

When formally adopted, applicability SHOULD include software created, materially changed, acquired for customization, integrated, or operated for the City by personnel, contractors, vendors, or AI development agents. The adoption record MUST expressly address prototypes, low-code/no-code applications, scripts, automations, vendor-managed configurations, open-source contributions, emergency changes, legacy systems, and contracted work. Material work MUST NOT escape governance through an informal label.

### Required decision terms

- **Material** means reasonably capable of affecting an approved outcome, scope, public contract, architecture or trust boundary, data use, security, privacy, accessibility, legal or records obligation, cost or schedule commitment, dependency, operations, required evidence or gate, decision authority, version or release identity, distribution or production baseline, or the basis of a prior approval. File count, code size, or apparent simplicity does not determine materiality. When uncertain, use the higher change class until the accountable function decides.
- **Accountable or proper authority** means the person or function assigned that decision scope by applicable organizational policy and controlled project state, acting within that scope with the required independence and evidence. A role label, implementation assignment, system account, or tool capability does not create authority.
- **Equivalent reviewed change** means a durable review completed before integration against the exact revision or change set. It MUST preserve the controlling work and change class, scope, author and reviewer identities/functions, change content, tests and evidence, findings, applicable gates, decisions, approval, and renewed review after a material change at least as completely as the project's normal pull-request process.
- **Approved C1 expedited path** means a documented procedure approved by governance authority and explicitly authorized for the exact C1 change. It MUST preserve attributable history, scope, reason, required tests and evidence, applicable security and specialist decisions, and review no later than before release. It MUST NOT waive risk, a gate, or release authority. If scope, risk, or classification expands, the work leaves the expedited path.

## 3. Authority hierarchy

When instructions conflict, use this order:

1. Organizational SDLC Framework
2. Project `GOVERNANCE.md`
3. Approved Architecture Decisions
4. Product Definition
5. Approved Roadmap
6. Active Sprint Specification
7. Repository / Agent Rules
8. Implementation Decisions

Lower-level artifacts must conform to higher-level artifacts. A conflict, missing decision, or material ambiguity must be escalated to the function that owns the decision. Silence is not approval.

Applicable law and formally adopted City policy constrain all work without reordering the project artifacts above. Architecture constrains implementation and MUST follow the approved Product Definition; it MUST NOT silently redefine product outcomes or scope. A material cross-domain conflict requires a joint, recorded decision by the accountable product and architecture authorities. Governance authority resolves any remaining conflict about decision ownership or precedence.

## 4. Authority and functions

Product, Business, CTO, Architecture, and accountable planning functions own **what is built, why it is built, and its boundaries**.

Development and Build Agents own **how approved work is implemented** within those boundaries.

An implementation function may:

- implement authorized work;
- create and run tests;
- refactor within approved scope and architecture;
- correct defects required to satisfy acceptance criteria;
- identify risks, ambiguities, and conflicts; and
- recommend changes.

An implementation function may not independently:

- redefine product scope, users, outcomes, or non-goals;
- change fundamental architecture, data boundaries, or interface direction;
- weaken security or privacy controls;
- remove or reinterpret a requirement to make implementation easier;
- introduce a major dependency, service, platform, or integration;
- authorize a distribution or production release; or
- present an assumption as an approved decision.

QA, Security, UI/UX, TPM, Documentation, DevOps/Release, and Operations remain logically distinct functions even when one person or AI agent performs multiple functions. Performing implementation does not confer review or release authority.

Before implementation begins, the project MUST identify the accountable functions for product/business outcome, outcome acceptance, architecture, program coordination when applicable, development, QA, security/privacy, UX/accessibility when applicable, documentation, release authorization, and production operations/support. One person MAY perform multiple permitted functions, but each decision MUST identify the function acting and MUST NOT imply independent approval merely because that person or agent changed roles.

The SGK-specific Enterprise AI Manager assignment above governs development, acceptance, security/privacy disposition, and distribution of the SGK itself. It does not automatically assign that person every operational authority in a project that adopts SGK. Each adopting project MUST replace the SGK-development authority records with its own controlled assignments and MUST comply with any stricter independence, concurrence, or organizational-authority requirement.

## 5. Product governance

- Product work must trace to an approved need, outcome, requirement, or finding.
- The Product Definition controls intended users, capabilities, workflows, scope, non-goals, and success criteria.
- Acceptance criteria must describe observable outcomes, not merely completed code.
- Work outside approved scope requires a documented change and approval at the appropriate authority level.
- Product ambiguities that could materially change behavior, data, UX, cost, or operations must be resolved before implementation proceeds.

## 6. Architecture governance

- Architecture must follow approved product requirements and recorded constraints.
- Significant decisions must record the decision, reason, alternatives, consequences, and date.
- Implementations must preserve approved system boundaries, data ownership, interfaces, environment strategy, and deployment model.
- Material deviations and major dependencies require architecture review before adoption.
- Reversible implementation details may be selected by Development when they remain within approved boundaries.

## 7. Security boundaries

- Security requirements apply throughout discovery, design, development, review, release, and operations.
- Every project must use the controlled NIST baseline under **Controlled NIST appendix** below, record project-specific applicability and tailoring, and preserve traceability from applicable outcomes and practices to requirements, controls, validation, findings, gates, and residual-risk decisions.
- Authentication, authorization, data classification, secrets, logging, validation, dependency, and environment controls must follow approved project policy.
- Secrets and sensitive data must not be placed in source, prompts, logs, fixtures, screenshots, or release artifacts without explicit authorization and protection.
- A suspected vulnerability or control failure must be recorded and escalated; it must not be hidden, bypassed, or silently accepted.
- Changes involving identity, authorization, sensitive data, major security controls, or material attack surface are C4 unless an authorized security function classifies them otherwise.
- Privacy risk is not limited to cybersecurity incidents. A project that collects, generates, infers, links, monitors, shares, retains, or makes decisions using personal or sensitive information must record a privacy applicability and impact-assessment decision before architecture approval and before material changes to that processing.
- Every project must assess the applicability of the NIST AI SSDF community profile and the NIST DevSecOps software-supply-chain publication. `not-required` requires an accountable, evidence-based rationale; it is not an omission or implementer decision.

## 8. Development rules

- Implementation requires an authorized change record or approved sprint appropriate to the change class.
- Implementation may begin only when the controlling sprint or change record is both approved and `ready` under the canonical work-status model.
- Contributors must read the Constitution, `project.json`, relevant governance rules, and active sprint before changing the project.
- Before material work, every human contributor or AI agent must report or record the work-identity preflight defined in the Development and Project State Rules. The actor must read identity and authority from controlled state rather than infer them from the apparent task.
- Project work must be maintained in version control with attributable history.
- Governance changes and C2-C4 implementation changes require a pull request or equivalent reviewed change before integration. C1 work may use an approved expedited path only under the criteria above.
- Unauthorized direct integration to the designated primary branch is prohibited whether or not the hosting platform mechanically protects it. Direct integration is permitted only when an approved C1 expedited path or explicitly authorized emergency procedure allows that exact action.
- Anything not explicitly authorized remains out of scope.
- Changes must be as small as practical, preserve existing behavior outside scope, and include required tests and documentation.
- Assumptions with material impact must be surfaced before they become design or code.
- Repository state and evidence must accurately represent what was built and verified.
- Failed checks may be corrected or formally waived by the accountable authority assigned that decision; they may not be concealed or relabeled as passing.

## 9. Bounded discovery

Discovery must continue only until enough information exists to make the current decision responsibly. Once that threshold is met, make the decision and proceed.

Potential enhancements or forks that are not required for current work must not expand scope. Record them in `docs/planning/future-considerations.md` with one disposition:

- `NOW`
- `FUTURE`
- `DECLINED`

Only an authorized `NOW` decision adds work to the current scope.

## 10. Proportional governance

Every change must be classified before implementation:

- **C1 — Routine:** a low-risk, narrowly bounded correction. Typical path: Build → QA → Release.
- **C2 — Standard:** a normal defect or isolated enhancement. Typical path: Plan → Build → relevant specialist review → Release.
- **C3 — Significant:** a feature, integration, data-model change, or meaningful workflow change. Typical path: Product/Architecture → Sprint → Build → relevant specialist reviews → Production Readiness → Release.
- **C4 — Critical:** a major architecture, identity, sensitive-data, security-control, or infrastructure change. Requires the full applicable SDLC and explicit approvals.

If classification is uncertain, use the higher class until the accountable planning or risk function decides otherwise. Proportional governance reduces unnecessary ceremony; it does not remove applicable safety, evidence, or release requirements.

## 11. Project state integrity

- Lifecycle stage, work status, blocking state, gate state, health, plan comparison, progress, release state, and production state are separate governance dimensions and must not be conflated. The current distribution baseline, current production baseline, and active target release are also distinct identities.
- `complete`, `accepted`, `authorized`, `released`, and `operational` have distinct meanings. A state in one dimension must not be inferred from another.
- Project state must be evidence-based, attributable, current, and recorded using the canonical meanings in `.governance/rules/05-project-state.md`.
- Unknown or missing information must not be represented as success, approval, completion, or authorization.
- Approved plan baselines must be preserved. Replanning creates a visible, approved baseline revision rather than overwriting history.
- Project-management systems may mirror or operationalize SGK state but must preserve canonical meanings, authority, evidence, and traceability.
- A contributor or AI agent may update factual state within assigned authority but may not self-promote a gate, acceptance, risk decision, or release state requiring another authority.

## 12. Sprint and scope control

An approved sprint is authorized in scope but is not ready to begin until required inputs, dependencies, authority, and acceptance criteria are satisfied. The sprint becomes the implementation contract between planning authority and the implementation function only at work status `ready`. It must identify the capability to be created, scope, requirements, exclusions, acceptance criteria, tests, documentation, applicable specialist gates, delegation plan when used, and Definition of Done.

The active sprint may be changed only through a visible, approved update. Discovery during implementation may produce a finding or Future Consideration, but it does not silently expand the contract.

## 13. Review, findings, and escalation

Development completion does not equal production readiness. Apply the specialist reviews relevant to the change class and risk.

Any function may record a finding when work exposes a failed requirement, security concern, product ambiguity, architecture conflict, dependency problem, UX issue, release blocker, production issue, or matter outside its authority.

A finding must state its source, type, severity, impact, affected work, recommendation, decision owner, and status. Valid statuses are `open`, `in-remediation`, `resolved`, `risk-accepted`, `deferred`, and `closed`.

Risk acceptance or deferral requires the authority accountable for that risk. The implementer must not self-approve a material exception. `resolved` means remediation is complete; `closed` means required verification and administrative closure are complete.

## 14. Release authority

- Publication or deployment capability does not equal release authorization.
- Product versions use Semantic Versioning unless an approved project decision establishes an equivalent scheme that preserves compatibility meaning, unique identity, ordering, traceability, and immutability. Because the bundled schema 3.0.0 is the standardized SemVer profile, an alternative scheme also requires an approved, versioned alternative schema profile.
- Development, target-release, release-candidate, distribution-baseline, and production-baseline versions are distinct identities and must not be represented as interchangeable.
- Change class measures risk and required governance; version impact communicates compatibility. Neither determines the other.
- A published version, source tag, and released artifact are immutable. Corrections require a new version.
- A release requires an identified version, approved changes, required test and review evidence, known issues, migration state, rollback point or recovery approach, monitoring state, and responsible owner.
- Required gates must be satisfied or explicitly waived by the accountable authority.
- Only the designated release authority may approve the applicable distribution or production release.
- Emergency changes must preserve minimum safety, traceability, and post-release review; urgency does not erase governance.
- Each non-runtime release establishes a known distribution baseline; each runtime release establishes a known production baseline. Both must update the project's release state, and a non-runtime distribution may correctly retain production state `not-released`. The release event identity and the resulting current baseline must remain separately recorded so planning a later release does not erase the active distribution or production baseline.

Continuous integration should execute the project-defined automated validation for proposed changes. Continuous delivery or deployment may move only identified artifacts through approved environments. A passing pipeline is evidence, not production authorization. SGK v1.0 does not provide automated governance-gate enforcement.

## 15. Evidence and current state

`project.json` records current machine-readable project state. It operationalizes, but does not replace, this Constitution. It must reference this Constitution and the bundled `.governance/schemas/project.schema.json` contract.

The project must validate `project.json` against the referenced schema during initialization and after every material change to its structure or governed state. Validation evidence must identify the validator, validator version, schema version, result, date, and known limitations. Schema conformance establishes only syntax, structure, types, formats, required fields, and canonical values. It does not establish factual truth, evidence sufficiency, accountable authority, gate satisfaction, risk acceptance, policy compliance, or release authorization.

`project.json` is a shared governed file. Concurrent contributors and agents must not overwrite competing state changes. A designated project-state owner or the primary agent must reconcile proposed updates, preserve material transition history, and integrate the final state through the reviewed repository workflow. External systems may mirror or supply specifically assigned fields only through an approved authority and synchronization decision.

Authoritative artifacts, approvals, tests, reviews, findings, release records, and operational events must be stored or referenced where a future contributor can reconstruct what happened and why. Records must use the applicable canonical states defined in `.governance/rules/05-project-state.md`; absence must not be interpreted as approval.

Governance records MUST be protected according to their classification and retained under the applicable records schedule and legal-hold requirements. SGK does not establish a retention period; the adopting authority MUST identify the controlling schedule and system of record.

### Controlled NIST appendix

The complete official publications and their controlled digests are included in [`docs/appendices/nist/`](docs/appendices/nist/README.md). SGK adopts the following current final editions as its security and privacy reference baseline:

- **NIST Cybersecurity Framework 2.0 (NIST CSWP 29):** cybersecurity outcomes across Govern, Identify, Protect, Detect, Respond, and Recover.
- **NIST SP 800-218, SSDF 1.1:** secure-software practices across Prepare the Organization, Protect the Software, Produce Well-Secured Software, and Respond to Vulnerabilities.
- **NIST Privacy Framework 1.0 (NIST CSWP 10):** privacy-risk outcomes across Identify-P, Govern-P, Control-P, Communicate-P, and Protect-P.
- **NIST SP 800-218A:** a mandatory applicability assessment for every project and, when the delivered project develops, integrates, or acquires an applicable AI model or AI system, a required profile used with SSDF 1.1. AI-assisted coding alone does not automatically trigger the delivered-system profile.
- **NIST SP 800-204D:** a mandatory applicability assessment for every project and, when software components, repositories, build services, artifact systems, dependencies, or CI/CD are used, a required source for applicable supply-chain, provenance, integrity, and pipeline controls.

The baseline is outcome- and risk-based. It does not assert that every informative example in every publication is mandatory or that reference adoption proves compliance. Each project MUST record:

- the publications and editions assessed, the applicable profile or crosswalk, and the assessment date;
- project, system, data, and change classifications and the accountable assessment authority;
- applicable outcomes and practices, tailored controls, evidence locations, and review dates;
- `not-required` practices with an accountable rationale;
- equivalent or stricter controls, exceptions, compensating controls, residual risk, and decisions by the proper authority; and
- applicable law, formally adopted City policy, and required CISO, Legal, records, privacy, procurement, or other consultation or concurrence.

Projects MUST use the controlled final editions until an authorized update is approved. A newer final edition requires a change record, currency and impact review, accountable approval, updated appendix copy and digest, and a migration decision. A draft MAY inform planning but MUST NOT silently replace a controlled final baseline. Detailed implementation requirements are in `.governance/rules/10-architecture.md` through `.governance/rules/70-operations.md`.

## 16. Exceptions and amendments

Exceptions must identify the rule affected, reason, risk, owner, approval, scope, and duration. Temporary exceptions expire or are reviewed on their stated date.

Amendments to this Constitution require approval from the project's governance authority and must remain consistent with the organizational SDLC framework. Tool-specific adapters may point to these rules but must not become a competing source of authority.

## 17. Conformance, tailoring, and external obligations

A project conforms to SGK when it adopts the required governance artifacts, assigns accountable authorities, uses canonical lifecycle and state meanings, classifies and authorizes work, preserves decision-to-production traceability, performs applicable reviews and gates, retains governance evidence, and keeps authoritative state current.

Projects MAY tailor tools, repository details below the governance root, branching, test suites, evidence systems, and project-management views. Tailoring MUST document how the implementation satisfies SGK and MUST NOT weaken or silently remove an applicable control. A deviation requires the exception record in Section 16.

During discovery and before architecture approval, the project MUST identify applicable law, City policy, security, privacy, records, accessibility, procurement, contracting, licensing, funding, data-governance, continuity, emergency, public-safety, and operational obligations. These become controlled project inputs. SGK MUST reference the accountable authority and MUST NOT invent a legal conclusion, data classification, conformance level, retention period, procurement term, or exception.

## 18. AI-agent delegation

Delegation distributes work; it does not transfer organizational accountability, decision authority, or verification obligations. The assigned human or accountable function remains organizationally accountable. Within an authorized agent run, the primary agent is operationally responsible for the plan, bounded assignments, integration, conflict reconciliation, verification, project-state accuracy, and final report.

Every delegated assignment MUST have a bounded charter identifying its work, authoritative inputs, role, scope, exclusions, allowed access, edit ownership, prohibited actions, evidence, validation, stop conditions, and required handoff. Read-only is the bootstrap default. Concurrent assignments MUST NOT edit the same or tightly coupled files. A subagent MUST NOT redelegate unless expressly authorized; approve product scope, architecture, policy, or outcome acceptance; accept risk or a security exception; satisfy or waive a gate; close a finding requiring another authority; accept its own work; authorize a candidate or release; or be treated as automatic independent organizational review. No prompt, charter, function label, account, or tool access confers those decisions.

External transmission or publication, deployment execution, purchases, external communications, and account changes require separately established organizational authority and a charter naming the exact action, system, data, and scope. Tool capability is not permission.

The standard default is no more than three active subagents, one delegation level, and primary-agent integration of shared-file changes. A project MAY adopt a lower limit. A higher limit or additional delegation level requires a recorded project decision that preserves accountability, security, evidence, and verification. When subagents are unavailable, perform and record the applicable reviews sequentially as distinct functions; this does not create independent approval.

The owner or authorized operator SHOULD establish an approved AI capability and reasoning profile in project configuration or a tool adapter, proportionate to task complexity, consequence, uncertainty, and change class. The primary agent MUST apply that profile when available, record the actual selected profile when configurable or reference the approved profile, and MUST recommend a stronger approved profile, or stop and escalate, when the available capability is insufficient. Model-specific names do not belong in this tool-neutral Constitution.

## 19. Operations and evolution

Every released system MUST have an accountable production owner, current production baseline, environment, support and escalation path, monitoring expectations, recovery responsibilities, and operational evidence appropriate to its risk. Incidents, vulnerabilities, maintenance, feedback, and material operational findings return through a controlled lifecycle path rather than bypassing product, architecture, testing, security, or release authority.

Operational state MUST remain evidence-based and current. The detailed controls in `.governance/rules/70-operations.md` govern production operations and evolution. System retirement and decommissioning remain outside SGK v1.0 under `FC-006`.
