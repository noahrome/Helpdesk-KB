# Sprint [SPRINT-ID] — [Capability Name]

## Control

- **Managed-record ID:** [stable sprint or change-record identifier]
- **Parent / related IDs:** [roadmap item, capability, release, finding, or none]
- **Status:** Proposed | Draft | In Review | Approved | Ready | In Progress | Complete | Accepted | Cancelled
- **Lifecycle stage:** Idea | Discovery | Product Definition | Architecture | Development Planning | Sprint Handoff | Development | Specialist Review | Prototype | Production Readiness | Release | Operations | Evolution
- **Blocking state:** Not Blocked | Blocked
- **Health:** Unknown | On Track | At Risk | Off Track
- **Plan comparison:** Not Baselined | Ahead | On Plan | Forecast Late | Late | Complete
- **Change class:** C1 | C2 | C3 | C4
- **Owner:** [accountable planning owner]
- **Implementation owner:** [team or agent]
- **Approval decision / owner / timestamp:** [decision, accountable function, ISO 8601 timestamp]
- **Readiness decision / owner / timestamp:** [decision, accountable function, ISO 8601 timestamp]
- **Starting development version:** [semantic version]
- **Target version / release:** [version or not assigned]
- **Proposed version impact:** None | Patch | Minor | Major
- **Public-contract effect:** [none, backward-compatible correction, backward-compatible capability, or incompatible change]
- **Authoritative inputs:** [Product Definition, decisions, roadmap items, findings]

Implementation may begin only when this sprint has the approval required for its change class and its work status is `Ready`.

## Objective

[State the single outcome this sprint must achieve.]

## Why this sprint exists

[Describe the need, value, problem, or risk that justifies the sprint.]

## Starting state

[Describe the relevant current behavior, architecture, completed prerequisites, and known constraints.]

## Plan and state

- **Baseline identifier / revision:** [identifier and revision or not baselined]
- **Baseline start / finish:** [dates or not baselined]
- **Forecast start / finish:** [dates]
- **Actual start / finish:** [dates or not started/completed]
- **Schedule variance:** [calendar days or not assessed]
- **Approved schedule tolerance:** [calendar days or not defined]
- **Progress basis:** [accepted items, weighted milestones, satisfied gates, accepted capabilities, or not measured]
- **Accepted units / total units / percent:** [values and calculation, or null]
- **Progress measured at:** [ISO 8601 timestamp or null]
- **Current blockers:** [identifier, owner, required action, required-by date, or none]
- **Next required gate or decision:** [gate / decision and owner]
- **State last updated:** [ISO 8601 timestamp]

## Required validation records

| Validation ID | Requirement or risk | Responsible function | State | Environment | Evidence | Controlling gate | Limitations |
|---|---|---|---|---|---|---|---|
| [stable ID] | [requirement or risk] | [function] | Not Planned / Planned / Not Run / Running / Passed / Failed / Blocked | [environment or none] | [reference] | [gate ID or none] | [limitations or none] |

A waived requirement remains `Not Run` unless the validation actually executed. Record the waiver separately in the accountable gate or exception record.

## Required gates and specialist applicability

| Gate ID | Function | Scope | Applicability | State | Owner | Evidence / decision | Decision timestamp / review date |
|---|---|---|---|---|---|---|---|
| [stable ID] | Product / Architecture / QA / Security-Privacy / UX-Accessibility / Documentation / DevOps-Release / Operations / Records / Governance | [entity, capability, or release] | Required / Not Required | Not Assessed / Pending / In Review / Satisfied / Blocked / Waived / Not Required | [accountable function] | [reference or pending] | [timestamps or null] |

Use `Not Required` only when the accountable function records that decision. An implementer or delegated reviewer does not decide its own gate applicability or satisfaction.

## Required capability

When this sprint is complete, [user/system] can [observable working capability].

## Scope

- [Authorized deliverable or behavior]
- [Authorized deliverable or behavior]

## Explicit exclusions

- [Work that must not be performed]
- [Adjacent capability reserved for later]

Anything not explicitly authorized above remains out of scope unless this sprint is formally changed.

## Dependencies

- **Required inputs:** [artifacts, services, decisions, data]
- **Prerequisite work:** [completed work or gate]
- **External dependencies:** [owner and required state]
- **Blocking decisions:** [none or list]

## Requirements

### Technical

- [Architecture, interface, data, configuration, observability, migration, or compatibility requirement]

### UX and accessibility

- [Workflow, interaction, responsive, accessibility, empty/error-state, or not-required decision]

### Security and privacy

- [Identity, authorization, data, validation, logging, dependency, or not-required decision]
- **Controlled NIST baseline/profile:** [editions and applicable profile/crosswalk]
- **Threat model:** [required / not required, rationale, owner, evidence]
- **Privacy impact assessment:** [required / not required, rationale, owner, evidence]
- **NIST SP 800-218A:** [applicable / not required, rationale, controls and evidence]
- **NIST SP 800-204D:** [applicable / not required, rationale, controls and evidence]
- **Supply-chain evidence:** [trusted sources, dependency/component inventory or SBOM, provenance/attestation, vulnerability status]

## Required tests

- [Test tied to a requirement, acceptance criterion, regression risk, or failure mode]
- [Required specialist or environment validation]
- [Required security/privacy verification categories from `40-testing.md`, with every category marked required or not required by the accountable function]

## Required documentation

- [User, developer, architecture, API, configuration, operations, support, or release documentation]

## Delegation plan

- **Primary agent / accountable function:** [identity and function, or not used]
- **Concurrency / delegation depth:** [maximum active subagents and levels]
- **Charter references:** [IDs and locations, or none]
- **Assigned roles and unique edit ownership:** [role, scope, files, read/edit permission]
- **Allowed systems, tools, and data:** [minimum authorized access]
- **Required handoff and reconciliation evidence:** [location and owner]

Every delegated assignment must use the charter and handoff controls in `30-development.md`. A delegated reviewer supplies evidence but does not automatically satisfy an independent gate.

## Version and compatibility

- **Version rationale:** [Explain why the proposed impact is none, patch, minor, or major.]
- **Compatibility obligations:** [Supported behavior, interfaces, data, configuration, migration, or not applicable.]
- **Deprecations:** [Notice, replacement, removal target, or none.]
- **Release-note effect:** [User or operator information required.]

## Acceptance criteria

- [ ] [Observable criterion]
- [ ] [Observable criterion]
- [ ] Required tests pass and evidence is recorded.
- [ ] Required documentation is current.
- [ ] Findings are resolved and closed, risk-accepted, or deferred by the proper authority.

## Definition of Done

- [ ] Authorized scope is implemented; exclusions remain excluded.
- [ ] Acceptance criteria are demonstrated.
- [ ] Required tests and reviews are complete for the change class.
- [ ] Applicable specialist functions and scoped gates are recorded; every `not-required`, `satisfied`, or `waived` decision has accountable evidence.
- [ ] Controlled NIST applicability, tailoring, threat-model, privacy-impact, AI-profile, and software-supply-chain decisions are current and traced to required evidence.
- [ ] Required vulnerability, component/SBOM, provenance/attestation, security/privacy test, and operational response/recovery evidence is complete or accurately recorded as not required by the proper authority.
- [ ] Delegated work remained within charter and the primary agent verified and reconciled its evidence and edits.
- [ ] Architecture, product, security, and repository rules are satisfied or deviations are approved.
- [ ] `project.json` and affected authoritative artifacts reflect the actual state.
- [ ] Blocking, health, plan comparison, progress, and gate states reflect current evidence.
- [ ] Approved plan baselines were preserved; approved replanning created a new baseline revision.
- [ ] Final version impact has been reconciled against the complete approved change set.
- [ ] Handoff identifies changes, evidence, limitations, findings, and remaining release gates.

## Handoff instructions

Development / the Build Agent owns implementation method within the approved boundaries. It may test and refactor within scope, identify problems, and recommend changes. It must not silently change product scope, fundamental architecture, security controls, requirements, major dependencies, interface direction, or approved decisions.

If implementation exposes a material conflict, ambiguity, risk, or out-of-scope need:

1. stop the affected work;
2. record a finding or Future Consideration;
3. identify the decision owner and recommendation; and
4. continue unaffected in-scope work when safe.

## Completion record

- **Implementation summary:** [what changed]
- **Evidence:** [tests, reviews, demonstrations]
- **Delegated-work handoffs / reconciliation:** [charter IDs, handoff locations, primary-agent verification, or none]
- **Documentation updated:** [paths]
- **Final version impact / target:** [none, patch, minor, major / version]
- **Final lifecycle stage / work status:** [canonical values]
- **Blocking / health / plan comparison:** [canonical values and evidence]
- **State transitions:** [from, to, authority, timestamp, evidence]
- **`project.json` schema validation:** [schema version, validator, validator version, result, timestamp, limitations]
- **Findings / deviations:** [identifiers or none]
- **Remaining gates:** [pending approvals or none]
- **Accepted by:** [name / function]
- **Acceptance date:** [YYYY-MM-DD]
