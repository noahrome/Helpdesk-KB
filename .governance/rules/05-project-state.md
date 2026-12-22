# Project State Rules

## Purpose and applicability

These rules define the canonical, tool-neutral state model for projects governed by SGK. They ensure that executives, managers, PMs, TPMs, product owners, developers, reviewers, release authorities, operations staff, end users, and AI agents interpret project state consistently.

The model applies as relevant to projects, capabilities, roadmap items, releases, sprints, work items, findings, decisions, changes, pull requests, artifacts, deployments, distribution baselines, and production baselines.

A project-management system MAY mirror and operationalize this state. It MUST preserve the canonical meanings and MUST NOT become a competing governance authority.

## Policy layers

SGK distinguishes three levels of state-model control:

1. **Policy requirements:** Required state dimensions, meanings, evidence, authority, transition integrity, baseline preservation, and truthful reporting are mandatory.
2. **Standard defaults:** Canonical values, identifiers, transitions, and summary fields apply unless an approved exception provides an equivalent mapping without weakening meaning or evidence.
3. **Implementation guidance:** Tools, boards, dashboards, colors, labels, layouts, and additional local workflow detail MAY vary.

Projects MAY add detail. They MUST NOT silently redefine, merge, omit, or weaken canonical state meanings. Every local or tool-specific status MUST map to exactly one applicable canonical SGK state.

## State dimensions

The following dimensions answer different questions and MUST remain distinct:

- **Lifecycle stage:** Where is the capability or release in the authoritative SDLC?
- **Work status:** What is happening with this specific managed item?
- **Blocking state:** Is progress prevented, by what, and who owns the action?
- **Gate state:** Has an accountable function supplied the required decision and evidence?
- **Health:** How likely is the item to meet its approved commitments?
- **Plan comparison:** How does the current forecast compare with the approved baseline?
- **Progress:** How much accepted outcome has been completed using a stated measurement basis?
- **Release state:** What authorization or disposition applies to an identified release?
- **Production state:** What is the current user-facing operational condition?

`complete`, `accepted`, `authorized`, `released`, and `operational` are not interchangeable. A value in one dimension MUST NOT be used to infer a value in another.

## Required managed-record fields

Every managed record MUST include or reference, as applicable:

- stable identifier;
- entity type;
- title or intended outcome;
- parent and related identifiers;
- accountable owner;
- lifecycle stage;
- work status;
- blocking state;
- health;
- plan comparison;
- change class;
- target version, current distribution baseline, or production baseline;
- required gates;
- evidence references; and
- last-updated timestamp.

If a field does not apply, use the defined `not-required` or `null` representation. Absence MUST NOT be interpreted as success, approval, completion, or authorization.

The repository's `project.json` MUST conform to `.governance/schemas/project.schema.json`. Standard objects reject undeclared fields so misspellings and silent structural drift are visible. Project-specific values that do not redefine or weaken SGK fields belong under the explicit `extensions` object.

## Work-identity preflight

Before work changes the project, the responsible human or AI agent MUST derive and report a concise work-identity preflight from authoritative state. It includes actor/tool identity, accountable function, controlling sprint or authorized-work ID and readiness, development version, target release, candidate identity when present, current distribution and production baselines when present, source branch or revision, permitted and prohibited actions, allowed state transitions, and the next required gate or decision owner.

This preflight is a read model, not a new state dimension, approval, or replacement for `project.json`. It MUST NOT be inferred solely from the wording of a task. A missing or conflicting identity, authority, scope, readiness, or version value stops the affected work until the accountable function reconciles it.

## Lifecycle stage

Lifecycle stage records the position of a capability or release in the authoritative SDLC.

For every managed lifecycle stage, record as applicable the entry decision or prerequisite, accountable function, intended outcome, required artifact or evidence, applicable gates, completion or acceptance decision, next permitted stage, and controlled return path. Lifecycle stage, work status, and gate state remain separate; completing an artifact does not satisfy a gate or advance the lifecycle by itself.

| Canonical value | Display label | Framework phase |
|---|---|---|
| `idea` | Idea | Phase 1 |
| `discovery` | Discovery | Phase 1 |
| `product-definition` | Product Definition | Phase 2 |
| `architecture` | Architecture and Governance | Phase 3 |
| `development-planning` | Development Planning | Phase 4 |
| `sprint-handoff` | Sprint Handoff | Phase 5 |
| `development` | Build / Development | Phase 6 |
| `specialist-review` | Specialist Review | Phase 7 |
| `prototype` | Prototype | Phase 8 |
| `production-readiness` | Production Readiness | Phase 9 |
| `release` | Release | Phase 10 |
| `operations` | Production Operations | Phase 11 |
| `evolution` | Evolution | Phase 11 feedback loop |

Lifecycle movement is not strictly linear. A transition MAY move backward when evidence or a decision requires it. Every backward transition MUST record:

- previous stage;
- new stage;
- reason;
- controlling finding or decision;
- decision owner;
- timestamp; and
- affected release or capability.

Code existence, work completion, or passage of time MUST NOT advance lifecycle stage without the required decision, evidence, and gate state.

System retirement and decommissioning are outside the SGK v1.0 lifecycle and are tracked under `FC-006` until an authorized framework amendment establishes them.

## Work status

Work status records the condition of a specific managed item.

| Canonical value | Meaning |
|---|---|
| `proposed` | Identified but not yet authorized for planning |
| `draft` | Being defined |
| `in-review` | Presented for review or decision |
| `approved` | Authorized but not yet ready to begin |
| `ready` | Dependencies and required inputs are satisfied |
| `in-progress` | Authorized work is actively underway |
| `complete` | Implementer reports the work and required evidence complete |
| `accepted` | Accountable owner accepted the completed outcome |
| `cancelled` | Work intentionally ended without acceptance |

The normal forward sequence is:

`proposed → draft → in-review → approved → ready → in-progress → complete → accepted`

Review or validation MAY return an item from `in-review` to `draft`, from `complete` to `in-progress`, or to another earlier state supported by recorded evidence. Cancellation requires the authority accountable for the work and MUST record the reason and effect on related commitments.

Required distinctions:

- `complete` does not mean `accepted`.
- `accepted` does not mean `released`.
- `released` does not mean operationally healthy.
- `blocked` is not a work status.

For translation into tools that require broad categories, use this default mapping:

| SGK work status | General category |
|---|---|
| `proposed`, `approved`, `ready` | To Do |
| `draft`, `in-review`, `in-progress`, `complete` | In Progress |
| `accepted`, `cancelled` | Done |

## Blocking state

Blocked is an independent condition so the underlying work status remains visible. Every active item MUST record `isBlocked` as `true` or `false`.

When `isBlocked` is `true`, record at minimum:

- blocker identifier;
- blocker description and type;
- decision or action required;
- accountable owner;
- date identified;
- required-by date when known;
- affected work;
- current mitigation; and
- escalation status.

An item MUST NOT be labeled blocked without identifying what would unblock it and who owns that action. Removing a blocker MUST record the resolution and resolution date.

## Gate state

Gate state records whether an accountable function has supplied the decision and evidence required to advance.

| Canonical value | Meaning |
|---|---|
| `not-assessed` | Applicability has not been determined |
| `not-required` | Accountable authority determined the gate does not apply |
| `pending` | Required, but evidence is not ready |
| `in-review` | Evidence is being evaluated |
| `satisfied` | Required evidence and decision are complete |
| `blocked` | An unacceptable condition prevents advancement |
| `waived` | Accountable authority formally accepted an exception |

Every `not-required`, `satisfied`, or `waived` decision MUST record:

- accountable gate owner;
- decision;
- decision date;
- evidence;
- scope;
- conditions; and
- expiration or review date when applicable.

`waived` does not mean the underlying requirement passed. A waiver MUST identify the exception, risk, authority, compensating controls, duration, and review date.

A material change after gate satisfaction MUST reset every affected gate to `pending` or `in-review` and identify the evidence requiring renewal.

## Health

Health records the evidence-based likelihood that approved commitments will be met.

| Canonical value | Meaning |
|---|---|
| `unknown` | Insufficient current evidence |
| `on-track` | Expected to meet approved scope and commitments |
| `at-risk` | A material risk may prevent meeting commitments |
| `off-track` | Current evidence shows a commitment will not be met without intervention |

Every health assessment MUST record:

- reason;
- evidence;
- assessor;
- assessment date; and
- required corrective action when applicable.

`on-track` MUST NOT be used merely because no problem has been reported. Missing or stale evidence requires `unknown` or the more conservative state supported by known facts.

## Validation execution state

Validation execution state records what happened when a required test, inspection, or conformance check was performed. It remains distinct from gate state, finding state, exception decisions, and risk acceptance.

| Canonical value | Meaning |
|---|---|
| `not-planned` | Applicability and required validation have not been planned; this is not a pass or waiver |
| `planned` | Validation is required and its scope, owner, and method are defined |
| `not-run` | Planned validation has not executed or produced usable evidence |
| `running` | Validation is executing and has no final result |
| `passed` | The defined validation completed successfully within its recorded scope and limitations |
| `failed` | The defined validation completed and one or more required expectations were not met |
| `blocked` | A recorded dependency, environment, access issue, or decision prevents validation |

Every required validation record MUST identify its stable ID, type, requirement or risk covered, responsible function, state, environment, evidence, result time, limitations, and controlling gate. `waived` is not a validation result. A test that did not run remains `not-run`; an accountable gate or exception record separately records any waiver.

## Plan baseline and comparison

Plan comparison records how the current forecast compares with the approved baseline.

| Canonical value | Meaning |
|---|---|
| `not-baselined` | No approved schedule baseline exists |
| `ahead` | Forecast completion is earlier than baseline |
| `on-plan` | Forecast remains within approved tolerance |
| `forecast-late` | Baseline date has not passed, but forecast exceeds it |
| `late` | Baseline date has passed and the item is incomplete |
| `complete` | Actual completion has been recorded |

Record as applicable:

- baseline identifier and revision;
- baseline start and finish;
- forecast start and finish;
- actual start and finish;
- schedule variance in calendar days; and
- approved tolerance.

An approved baseline MUST NOT be overwritten. Replanning creates a new baseline revision that preserves and links the previous baseline and records:

- new dates or scope;
- reason;
- scope and dependency effects;
- approver; and
- approval date.

When work is complete, retain the final variance so `complete` does not conceal whether delivery was early, on plan, or late.

## Progress

Progress records accepted outcome, not activity volume. When progress is reported, record:

- `percentComplete` from `0` through `100`;
- `progressBasis`;
- completed units;
- total units; and
- measurement date.

Permitted bases include accepted work items, weighted milestones, satisfied required gates, and accepted capabilities. The project MUST define the calculation and apply it consistently.

Progress MUST NOT be based solely on lines of code, commit count, hours consumed without delivered evidence, AI prompt count, or unaccepted technical activity.

If no defensible measurement basis exists, use `null`. Do not present a subjective estimate as measured fact.

## Release state

Release state records the authorization or disposition of an identified release.

| Canonical value | Meaning |
|---|---|
| `not-planned` | No release target exists |
| `planned` | Target version and intended scope exist; an exact proposed candidate tuple may be assembled and reviewed without advancing state |
| `candidate` | Exact immutable candidate tuple met production-readiness requirements, received candidate acceptance, and has a finalized detached candidate record |
| `authorized` | Release authority approved the applicable distribution or production release |
| `released` | Authorized version was published or deployed, as applicable, and recorded |
| `failed` | Release attempt failed |
| `rolled-back` | Production was restored to a prior baseline |
| `superseded` | A newer supported release replaced it |
| `withdrawn` | Release was removed from consideration or availability |

Development and validation progress remain represented by lifecycle stage and work status. Release state MUST NOT duplicate or replace those dimensions.

The release rules in `60-release.md` control version identity, release-candidate evidence, authorization, publication, deployment, rollback, and immutability.

States `released` and `superseded` MUST retain the complete accepted candidate identity, release authorization, and final release-event identity. `rolled-back` MUST retain the accepted candidate identity and authorization; it retains final release-event identity when publication or deployment completed before rollback, but MUST NOT fabricate that identity when an authorized promotion attempt was reversed before completion. `failed` and `withdrawn` may occur at different points in the sequence and therefore retain every identity and decision that existed when the disposition was recorded without fabricating later-stage evidence.

### Detached release identity records

Candidate and final release identity is bound by the candidate identifier/tag, full source revision, artifact identity and SHA-256 digest, and controlled release record. The candidate and final tags MUST resolve to the same source revision, and the released artifact digest MUST equal the approved candidate digest.

A source revision cannot contain its own final commit identifier, and an artifact cannot contain its own complete digest without changing the value being recorded. Therefore, the exact revision/digest binding MUST be stored in a detached, repository-resolvable candidate or release record and then reflected in a separate mutable `project.json` state commit.

Allocating an `-rc.N` identifier, creating an immutable candidate tag, freezing a source revision, or building an artifact does not by itself establish canonical release state `candidate`. The release remains `planned` while the exact proposed tuple is validated, each readiness gate is recorded as `satisfied`, `not-required`, or properly `waived` by its accountable owner, candidate acceptance is recorded, and the authoritative detached candidate record is finalized. A blocked gate, unresolved unacceptable finding, reserved record identifier, or mutable review package cannot establish candidate state.

The detached candidate record becomes immutable only after candidate acceptance. Because the standard sequence creates the candidate tag before the artifact digest and acceptance decision exist, the tag and the decision-bearing candidate record MUST be separate immutable objects. Only after the detached decision record exists may a separate mutable `project.json` commit transition `planned → candidate`. The frozen candidate revision MAY truthfully retain `planned`; the later state-only commit is not part of the immutable candidate or release.

## Current distribution baseline

The top-level `distribution` object records the current authorized non-runtime distribution independently of the active release event. It contains the normal baseline version, publication location, accountable owner, detached release-record pointer, and publication timestamp. When no distribution baseline exists, those values are `null`.

`release.releaseType` identifies the active release as `distribution`, `runtime`, or `hybrid`. `release.finalIdentity` records the completed release event; `distribution` and `production` record the current resulting baselines. These records MUST trace to the same authorized release when they describe the same promotion, but they MUST NOT be conflated. Planning the next target release resets its candidate and final event identities as applicable; it does not erase a current distribution or production baseline.

A released `distribution` or `hybrid` event MUST establish the current distribution baseline. A released `runtime` or `hybrid` event MUST establish a production baseline. Failed or withdrawn attempts do not promote a baseline. Rolled-back or superseded releases retain or restore the actual current baseline and preserve the transition evidence.

## Production state

Production state records the current user-facing operational condition.

| Canonical value | Meaning |
|---|---|
| `not-released` | No production baseline exists |
| `operational` | Production operates within accepted expectations |
| `degraded` | Service remains available with material impairment |
| `incident` | Active incident management is underway |
| `suspended` | Production use was intentionally stopped |

Production state MUST identify the applicable production baseline, environment, owner, and last assessment when a production baseline exists.

A non-runtime document, policy, library, or other distribution MAY reach release state `released` through controlled publication while production state remains `not-released`. Its release record MUST identify the distribution baseline, immutable source and artifact identity, publication location, owner, authorization, and timestamp. Runtime software still requires the production baseline and operational evidence applicable to its release.

## Finding state

Finding state uses:

- `open`;
- `in-remediation`;
- `resolved`;
- `risk-accepted`;
- `deferred`; and
- `closed`.

`risk-accepted` means the authority accountable for the risk explicitly accepted it. It MUST record the accepting authority, scope, reason, conditions, compensating controls, decision date, and review or expiration date.

`resolved` means remediation is complete and awaiting any required verification or closure. `closed` means required verification and administrative closure are complete. `deferred` MUST identify the decision owner, reason, target disposition, and review date.

## Decision state

Decision records use:

- `draft`;
- `proposed`;
- `approved`;
- `rejected`; and
- `superseded`.

An approved decision remains authoritative until amended or superseded by the proper authority. A superseded decision MUST link to its replacement and remain in history.

## Project-level summary

A project may have one version in production, another release in development, multiple capabilities in different lifecycle stages, and multiple findings under remediation. Project-level state is therefore a summary, not a replacement for entity-level records.

Every active project summary MUST show or reference:

- project outcome;
- accountable owner;
- current distribution baseline;
- current production baseline;
- active target release;
- current lifecycle stage for the active target release or capability;
- work status;
- health and reason;
- plan comparison;
- accepted progress or `null` with basis;
- next milestone;
- next required gate or decision;
- active blockers;
- decisions required; and
- last-updated timestamp.

Role-specific views MUST derive from the same canonical state:

- **Executive:** outcome, health, plan variance, current distribution or production baseline, target release, and top blockers or decisions.
- **Manager / PM:** baseline, forecast, scope, milestones, dependencies, and ownership.
- **TPM:** lifecycle stage, cross-team dependencies, gates, risks, unresolved decisions, and release coordination.
- **Developer:** authorized work, acceptance criteria, status, blockers, tests, change record, and remaining gates.
- **End user:** applicable release and production state, current distribution or production baseline, current version, availability, known issues, and release notes.

Presentation MAY vary by audience. It MUST NOT create conflicting source records or hide material state.

## Tool translation and synchronization

When state is represented in more than one system:

- identify the authoritative record for each field;
- maintain stable identifiers across systems;
- document mappings between local and canonical values;
- preserve timestamps, owners, approvals, evidence links, and baseline revisions;
- resolve conflicts explicitly rather than using last-write-wins silently; and
- report synchronization failures as findings when they could misstate governance or delivery status.

Automated synchronization or enforcement is not part of SGK v1.0. `project.json` remains the repository's machine-readable current-state record. A connected project-management system may become an authorized operational source only through an explicit governance decision that defines field ownership, synchronization, auditability, and failure handling.

## Executable schema and conformance

`.governance/schemas/project.schema.json` is the portable, executable structural contract for `project.json`. It uses JSON Schema Draft 2020-12 and is versioned independently from the SGK content version. The schema version follows Semantic Versioning: PATCH for a backward-compatible clarification, MINOR for a backward-compatible optional field or allowed value, and MAJOR for an incompatible structural or semantic change.

Conformance has three distinct levels:

1. **JSON syntax:** the document parses as JSON.
2. **Schema conformance:** the document satisfies the referenced schema's required structure, data types, formats, conditions, and canonical values.
3. **Governance conformance:** the record is truthful, current, evidenced, and changed by an authorized function.

Machine validation establishes the first two levels only. A passing validator MUST NOT promote a gate, accept risk, approve a decision, or authorize release.

Every initialized project MUST retain the schema beside the rules, keep the `$schema` and `schemaVersion` references current, validate after material `project.json` changes, and record the validator identity, validator version, schema version, result, timestamp, and limitations as evidence. Any conforming Draft 2020-12 implementation MAY be used; SGK does not require a language, vendor, IDE, or AI platform.

Because `project.json` is shared state, concurrent editing MUST be serialized or reconciled by the designated project-state owner or primary agent. Delegated agents SHOULD return proposed state changes when another assignment may touch the file. The integrator MUST preserve authoritative values and material transition history rather than resolve conflicts by unreviewed last-write-wins behavior.

## State integrity and completion

- State MUST reflect evidence available at the time of update.
- Unknown, not assessed, not required, pending, satisfied, waived, and blocked MUST remain distinguishable.
- A missing value MUST NOT be treated as approval or success.
- State changes MUST identify the actor or function, timestamp, reason, and affected record.
- A contributor or AI agent MUST NOT promote state beyond its assigned authority.
- Work is not lifecycle-complete until required state, evidence, findings, gates, versions, and authoritative artifacts agree.

## References

- `AI-Assisted Software Development Lifecycle Framework v1.0`
- `GOVERNANCE.md`
- `.governance/rules/00-governance.md`
- `.governance/rules/60-release.md`
- `.governance/schemas/project.schema.json`
- `project.json`
- [The 2020 Scrum Guide](https://scrumguides.org/scrum-guide.html)
- [Jira workflow status](https://support.atlassian.com/jira-cloud-administration/docs/what-is-a-workflow-status/)
- [GitHub Projects fields](https://docs.github.com/en/issues/planning-and-tracking-with-projects/understanding-fields)
