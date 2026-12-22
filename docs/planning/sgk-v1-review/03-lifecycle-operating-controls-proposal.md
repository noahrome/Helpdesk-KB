# Lifecycle Operating Controls — Review Proposal

## Document control

- **Status:** Incorporated, owner-approved, and closed
- **Approved by:** SGK owner
- **Approval recorded:** 2026-09-08T11:25:49-06:00
- **Approved revision note:** All eight owner decisions approved as written, including the v1.0 operations rule and retaining retirement and decommissioning as `FC-006 — FUTURE`.
- **Incorporation authorized by:** SGK owner (approval authority)
- **Incorporation authorization recorded:** 2026-09-08T13:25:52-06:00
- **Owner closeout recorded:** 2026-09-08T14:10:10-06:00
- **Recommended disposition:** NOW
- **Purpose:** Complete the operational rules for lifecycle stages that the authoritative framework defines but the current SGK rules only partially implement.
- **Scope:** Idea, Discovery, Product Definition, Development Planning, Sprint Handoff, Specialist Review, Prototype, Production Readiness, Operations, Evolution, and controlled lifecycle returns.
- **Not authorized by this proposal:** New workflow software, additional template families, retirement/decommissioning controls, or universal technical procedures.
- **Proposed incorporation targets:** `.governance/rules/20-product.md`, `.governance/rules/30-development.md`, `.governance/rules/40-testing.md`, `.governance/rules/60-release.md`, the sprint template, bootstrap prompt, and a proposed `.governance/rules/70-operations.md`.

## Recommendation

Approve the bounded controls below so every lifecycle stage already promised by SGK has an observable entry, output, decision, and return path. Add one operations rule file because Operations and Evolution are authoritative lifecycle stages, not optional enhancements.

Do not add a retirement stage in v1.0. Retirement and decommissioning remain `FC-006 — FUTURE` because the master framework does not yet establish that phase.

## Lifecycle control pattern

Every lifecycle stage MUST identify, as applicable:

- entry decision or prerequisite;
- accountable function;
- intended outcome;
- required artifact or evidence;
- applicable gates;
- completion or acceptance decision;
- next permitted stage; and
- controlled return path when evidence requires earlier work.

Lifecycle stage, work status, and gate state remain separate. An artifact may be `complete` while its accountable gate remains `in-review`. Code existence does not advance a lifecycle stage.

## Idea and Discovery

### Entry

An identified problem, opportunity, mandated need, finding, or service outcome enters `idea` or `discovery` under an accountable product or business owner.

### Required discovery topics

Discovery MUST address only the detail necessary to decide whether and how to proceed, including:

- problem and affected users;
- current process and pain points;
- intended outcome and public value;
- initial scope and non-goals;
- known constraints and dependencies;
- available and required data;
- integrations and operational environment;
- security, privacy, accessibility, records, procurement, and legal considerations;
- success measures; and
- material unknowns, assumptions, and decisions required.

### Required output

The Product Concept MUST identify the problem, users, proposed outcome, initial scope, value, constraints, known obligations, unresolved questions, owner, and decision requested.

Discovery becomes `complete` when the required information and evidence are assembled. It becomes `accepted` only when the accountable product or business authority accepts the concept or records another disposition.

A proposal with decision state `rejected` remains traceable and does not proceed. An idea intentionally ended uses work status `cancelled`. An idea postponed without rejection remains `proposed` and records its decision owner and review date; `deferred` MUST NOT be invented as a work or decision state. A related finding may use finding state `deferred` under the approved finding model.

## Product Definition

The Product Definition converts an accepted concept into the controlled definition of what the product must accomplish.

It MUST define, as applicable:

- intended users and user roles;
- required outcomes and capabilities;
- major workflows, error states, and recovery expectations;
- functional and nonfunctional requirements;
- data and integration needs;
- accessibility, privacy, security, records, and operational requirements;
- scope and explicit non-goals;
- initial UX direction;
- success criteria;
- prototype, MVP, and release boundaries; and
- product owner and approval evidence.

Acceptance criteria MUST be observable and testable. Product approval authorizes Architecture to proceed. Development Planning begins only after the applicable architecture and governance decisions are sufficiently approved. Neither decision authorizes implementation by itself.

## Architecture and Governance

The existing architecture rule remains controlling. Before development planning, the project MUST have enough approved architecture and governance to identify:

- system and trust boundaries;
- components and interfaces;
- data ownership and movement;
- identity and authorization model;
- environments, hosting, and deployment direction;
- technology and dependency constraints;
- observability, recovery, and operational ownership assumptions;
- material external-service or vendor decisions; and
- unresolved decisions that constrain planning.

Architecture MUST follow the approved product definition. An architecture constraint may limit an implementation option, but it MUST NOT silently redefine product scope. Material cross-domain conflict returns to the accountable product and architecture authorities for a recorded decision.

## Development Planning

The Development Roadmap converts approved product and architecture into an ordered, capability-based delivery strategy.

The roadmap MUST identify:

- stable capability or milestone identifiers;
- intended outcomes and sequencing;
- dependencies and prerequisites;
- target releases when known;
- required decisions and gates;
- accountable owners;
- baseline and forecast dates when approved;
- change classes or known risk drivers; and
- links to controlling product, architecture, and finding records.

The roadmap is a plan, not blanket implementation authorization. Each implementation increment still requires an approved and ready sprint or another authorized change record.

## Sprint preparation and handoff

An approved sprint is authorized in scope but is not ready to begin until its required inputs, dependencies, authority, and acceptance criteria are satisfied.

Implementation MAY begin only when the sprint or change record has work status `ready`, then transitions to `in-progress` with the responsible implementation owner and start evidence recorded.

The sprint handoff MUST confirm:

- objective and required working capability;
- controlling requirements and decisions;
- authorized scope and exclusions;
- starting state and dependencies;
- technical, UX, security, privacy, accessibility, records, and operational requirements as applicable;
- test and documentation obligations;
- required specialist reviews and gates;
- target release and version impact;
- acceptance criteria and Definition of Done;
- delegation plan, when used; and
- escalation and handoff expectations.

A missing material input keeps the sprint `approved` or returns it to `draft` or `in-review`; it MUST NOT be represented as `ready`.

## Development

The existing development rule remains controlling. Development produces the implementation, automated tests, configuration, migrations, error handling, logging, documentation, and evidence authorized by the sprint.

Implementation completion moves the work to `complete`, not `accepted`, production-ready, authorized, or released. Discovered material conflicts return through a visible finding or decision rather than a silent requirement or architecture change.

## Specialist Review

Every change, including C1 work, MUST identify which specialist functions and gates apply. Proportional governance may reduce review depth, but `not-required` is a gate decision made by the accountable function, not an omission by the implementer.

| Function | Minimum review concern | Typical evidence or decision |
|---|---|---|
| QA | Requirements, acceptance criteria, regression, workflows, edge and failure behavior | Test record, findings, QA gate decision |
| Security / Privacy | Identity, permissions, data exposure, dependencies, secrets, validation, attack surface, privacy effects | Review record, security findings, security gate decision |
| UI/UX / Accessibility | Usability, accessibility, consistency, responsive behavior, empty/error states | Evaluation evidence, findings, UX gate decision |
| TPM / Planning | Scope, dependencies, blockers, sequence, risks, milestones, cross-team effects | Plan/state update, findings, coordination decision |
| Documentation | User, developer, API, deployment, configuration, decision, support, and operations material | Documentation inventory and gate decision |
| DevOps / Release | Build, environments, infrastructure, configuration, migrations, monitoring, rollback, deployment | Readiness evidence and release recommendation |
| Operations | Ownership, support, monitoring, incident path, backup/recovery, service readiness | Operations acceptance or readiness finding |

Each applicable review MUST identify owner, scope, evidence, findings, gate state, decision, and date. A review agent or implementation author supplies evidence but does not automatically hold the accountable function's approval authority.

## Prototype

A prototype is the first integrated demonstration that the intended product works as a system. Prototype evaluation MUST address, as applicable:

- whether the intended problem and user workflow are supported;
- whether major components and integrations operate together;
- whether architecture and security assumptions remain valid;
- whether users can successfully perform the intended workflow;
- whether accessibility, performance, data, and operational assumptions are credible; and
- what development revealed that earlier planning did not.

Prototype results MUST be recorded with evidence, findings, and decisions. A prototype MAY return work to Product Definition, Architecture, Development Planning, or Development. It MUST NOT be represented as a release candidate until production-readiness requirements are satisfied.

## Production Readiness

Before a release can become `candidate`, the readiness review MUST verify applicable product, QA, security/privacy, UX/accessibility, architecture, documentation, DevOps, operations, records, and governance requirements.

For each applicable function, the release record MUST show a scoped gate state, owner, evidence, decision, decision date, conditions, and any later review or expiration date. Required gates must be `satisfied` or properly `waived`. An unresolved unacceptable finding sets the affected gate to `blocked`.

The current release rule remains authoritative for version identity, candidate immutability, release authorization, deployment, rollback, and production-baseline recording.

## Operations and Evolution

Add `.governance/rules/70-operations.md` to operationalize the authoritative framework's final stages.

The proposed rule MUST cover:

- named production owner and support responsibilities;
- current production baseline and environment;
- service objectives or accepted operational expectations;
- monitoring, logging, alerting, and escalation ownership;
- incident detection, assessment, containment, restoration, investigation, correction, documentation, and prevention;
- backup and recovery requirements and validation evidence;
- vulnerability, dependency, certificate, infrastructure, and maintenance work;
- user feedback and service-performance review;
- operational findings and known issues;
- release and configuration history;
- continuity of documentation and knowledge; and
- controlled return of work into the lifecycle.

Operational state MUST remain current. `operational`, `degraded`, `incident`, and `suspended` require evidence and an accountable owner.

## Post-production work and controlled returns

Post-production work MUST retain its source, change class, affected production baseline, target release, required gates, and return path.

Default return patterns are:

- defect: Finding → Triage → Fix → Test → Regression Test → Release;
- security finding: Finding → Severity Assessment → Containment when required → Remediation → Security Validation → Release → Documentation;
- maintenance: Plan or authorized change → Build → Applicable Review → Release;
- enhancement: Request → Product Review → Scope → Sprint → Build → Review → Release;
- new feature: Product Definition → Planning → Sprint → Build → Review → Release;
- integration or major upgrade: Product and Architecture review before implementation;
- incident: Detect → Assess → Contain → Restore → Investigate → Correct → Document → Prevent; and
- spin-off product: Idea → Discovery under its own Constitution and lifecycle.

Capitalized terms in these return patterns describe activities, not additional canonical lifecycle stages or work statuses. Every resulting managed record MUST map to the exact states defined by `.governance/rules/05-project-state.md`.

Backward movement MUST use the transition record required by `.governance/rules/05-project-state.md`.

## Proposed incorporation map

- `20-product.md`: Idea, Discovery, Product Concept, Product Definition, and product approval controls.
- `30-development.md`: Development Roadmap, sprint readiness, handoff, specialist applicability, and controlled returns.
- `40-testing.md`: QA decision evidence and test-result vocabulary.
- `60-release.md`: scoped production-readiness gates and operations handoff.
- `70-operations.md`: production operations, incidents, maintenance, feedback, and evolution.
- Sprint template: readiness decision, required-gate table, lifecycle evidence, and specialist applicability.
- Bootstrap prompt: initialize the lifecycle artifacts and operations owner applicable to the project's current stage.

## Owner decisions requested

1. Approve the common entry-output-decision-return control pattern.
2. Approve the Idea, Discovery, and Product Definition controls.
3. Approve a capability-based roadmap and separate sprint-readiness decision.
4. Approve the specialist applicability and evidence model.
5. Approve the prototype evaluation controls.
6. Approve the scoped production-readiness gate model.
7. Approve `.governance/rules/70-operations.md` as a necessary v1.0 addition.
8. Keep retirement and decommissioning as `FC-006 — FUTURE`.

## Incorporation record

- **Implemented in:** `GOVERNANCE.md`, product, development, testing, release, and operations rules, the bootstrap prompt, and sprint template.
- **New rule:** `.governance/rules/70-operations.md`
- **Implemented version:** `1.0.0-dev.4`
- **Boundary retained:** Retirement and decommissioning remain `FC-006 — FUTURE`; no additional template family or workflow software was added.
- **Closeout state:** The owner accepted the implementation and validation evidence and closed Findings 4 and 10.
