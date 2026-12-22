# `project.json` Data Contract Alignment — Review Proposal

## Document control

- **Status:** Closed — accepted by owner
- **Approved by:** SGK owner
- **Approval recorded:** 2026-09-08T11:42:01-06:00
- **Closeout accepted:** 2026-09-08T12:47:50-06:00
- **Approved revision note:** Decisions 1–8 approved as written. FC-007 changed from FUTURE to NOW for a portable executable JSON Schema and structural conformance validation. Automated governance decisions and enforcement remain FC-001 — FUTURE.
- **Recommended disposition:** NOW
- **Purpose:** Align the machine-readable project record with the approved state model, bootstrap requirements, policy administration, and project-management-system translation.
- **Scope:** The documented v1.0 JSON structure and canonical field meanings.
- **Not authorized by this proposal:** Automated governance decisions, CI/CD enforcement, dashboards, project-management synchronization, or general-purpose migration software.
- **Proposed target:** `project.json` schema version `2.0.0`, supporting documentation, bootstrap prompt, sprint template, and pull-request template.

## Recommendation

Approve a small documented data contract and update `project.json` to conform. Keep the file a current-state and reference record rather than a workflow engine.

Implement `FC-007 — Executable project.json Schema and Validation` as NOW using a portable JSON Schema Draft 2020-12 contract. Require structural conformance validation while keeping approval, evidence sufficiency, gate satisfaction, risk acceptance, release authority, automated enforcement, and system synchronization outside the schema.

## Problems to correct

The current record is valid JSON but has material semantic gaps:

1. The bootstrap prompt requires owner, security, validation, environment, and documentation fields the template does not provide.
2. A single gate keyed only by function cannot represent separate decisions for different releases, capabilities, or review packages.
3. `authorityState: active` is not defined by the canonical state model.
4. `plan.scheduleState` uses a different name from canonical plan comparison.
5. The current work has no sprint and no separate authorized-change reference.
6. The highest authorities and approval evidence use unresolved `external:` filenames.
7. Project-management translation needs stable entity, parent, scope, and source-of-authority identifiers.

## Design rules

The v1.0 data contract MUST:

- use stable identifiers;
- keep state dimensions separate;
- scope gates and decisions to the affected entity or release;
- use canonical state values;
- distinguish factual state from requested or proposed transitions;
- reference authoritative artifacts and evidence rather than duplicate their full contents;
- use `null`, `unknown`, `not-assessed`, or `not-baselined` instead of invented values;
- preserve prior baselines and material transitions;
- identify the source of authority for externally maintained records; and
- remain simple enough for a developer or AI agent to read and update responsibly.

## Proposed top-level objects

| Object | Purpose | Required content |
|---|---|---|
| `schemaVersion` | Data-contract version | Semantic version of the `project.json` structure |
| `governance` | SGK and policy identity | Kit/version, Constitution, rules directory, policy reference, work status |
| `project` | Stable project identity | ID, name, outcome, accountable owners |
| `repository` | Version-control context | System, host, remote, primary branch, integration method |
| `versioning` | Version semantics | Scheme, tags, public contract, immutability |
| `lifecycle` | Active lifecycle context | Scoped entity, stage, framework phase, work status, change class |
| `authorizedWork` | Current implementation authority | Sprint or change-record ID, type, location, scope, owner, approval, work status |
| `stateHistory` | Material transition history | Inline transition records or stable references to the authoritative history |
| `summary` | Derived at-a-glance view | Distribution and production baselines, active target, values derived from authoritative objects, milestone, decisions, timestamp |
| `blocking` | Independent blocker state | Boolean and blocker records |
| `health` | Evidence-based health | State, reason, evidence, assessor, date, corrective action |
| `plan` | Baseline and forecast | Baseline revisions, active baseline, forecast, actual, comparison, variance |
| `progress` | Accepted-outcome progress | Percent or null, basis, units, measurement date |
| `authorities` | Accountable functions | Product, technical, governance, security, QA, release, operations, others |
| `compliance` | External obligation references | Legal, records, privacy, accessibility, procurement, security references |
| `security` | Security baseline summary | Classification, baseline reference, owner, review state |
| `delivery` | Project delivery configuration | Required validation, environments, documentation locations |
| `gates` | Scoped gate decisions | Stable gate records with function, scope, state, owner, evidence, decision |
| `authoritativeArtifacts` | Controlled inputs and evidence | Type, authority level/role, location, version, decision state, owner |
| `release` | Active target-release event | Target, release type, candidate/final identity, release state, authority |
| `distribution` | Current non-runtime distribution baseline | Normal version, publication location, owner, detached release record, publication time |
| `production` | Current operational baseline | State, version, environment, owner, assessment |

The required structures MUST exist in an initialized project. Values MAY remain `null`, `unknown`, `not-assessed`, or `not-baselined` while the accountable information is legitimately unavailable. A required authority, security decision, or validation obligation MUST be resolved before the work reaches the lifecycle state that depends on it.

`summary` is a derived, read-only reporting view. Health, plan, progress, blocker, gate, version, release, distribution, and production values MUST be derived from or reference the authoritative top-level objects rather than maintained as competing facts. A synchronization mismatch is a finding.

Every entry in `summary.decisionsRequired` MUST be a structured record with stable identifier, decision requested, accountable owner, canonical decision status, affected scope, evidence or source reference, identified date, and required-by date when known.

## State history

`stateHistory` MUST preserve or reference material lifecycle, work, blocking, health, plan, gate, acceptance, release, distribution-baseline, and production transitions. Each transition MUST identify:

- stable transition identifier;
- affected entity and state dimension;
- previous and new value;
- actor or accountable function;
- reason and controlling decision or finding;
- evidence reference; and
- timestamp.

The project MAY store the full history in `project.json` or use stable references to an authoritative history in another approved system. Git history alone is insufficient unless the governing record and transition evidence can be identified reliably.

## Project and authority fields

`project` MUST provide:

- `id`;
- `name`;
- `outcome`;
- `businessOwner`;
- `productOwner`;
- `technicalOwner`; and
- `programOwner` when applicable.

`authorities` MUST use stable function identifiers and MAY use `null` until assigned during bootstrap:

- `governance`;
- `product`;
- `architecture`;
- `development`;
- `qa`;
- `securityPrivacy`;
- `uxAccessibility`;
- `documentation`;
- `release`; and
- `operations`.

Each authority record MUST contain `function`, `accountableParty`, `delegatedParty`, `decisionScope`, and `effectiveAt`. A delegated party does not replace the accountable party. Authorities required for the planned work MUST be assigned before the controlling work may become `ready`.

## Authorized work

`authorizedWork` MUST identify the work that currently permits implementation. When it is not `null`, it MUST contain:

- stable identifier;
- type: `sprint` or `change-record`;
- location;
- title or intended outcome;
- authorized scope;
- accountable owner;
- change class;
- work status;
- approval decision, approver, and date;
- readiness decision, decision owner, and date; and
- target release.

When no implementation is authorized, use `null`. A request, issue, prompt, branch, or pull request does not become implementation authority merely because it exists.

## Scoped gates

Replace the single object keyed by function with a list of stable, scoped gate records. This permits a project-state review and a final SGK review to have separate governance decisions.

Example:

```json
{
  "id": "GATE-GOV-SGK-STATE-001",
  "function": "governance",
  "scopeType": "artifact-set",
  "scopeId": "canonical-project-state-model",
  "targetRelease": "1.0.0",
  "state": "satisfied",
  "owner": "governance-authority",
  "decision": "Canonical project-state model approved.",
  "decisionAt": "2026-08-31T16:58:44-06:00",
  "evidence": [
    ".governance/rules/05-project-state.md",
    "docs/planning/canonical-state-model-proposal.md"
  ],
  "conditions": [],
  "reviewAt": null
}
```

Every gate record MUST follow `.governance/rules/05-project-state.md`. Gate waiver remains distinct from finding disposition and test outcome.

## Plan and progress alignment

Rename `plan.scheduleState` to `plan.comparisonState` so the field matches the canonical plan-comparison dimension.

`plan` MUST contain:

- immutable `baselines` with stable ID, revision, dates, scope reference, approver, and approval date;
- `activeBaselineId`;
- current forecast and actual dates;
- comparison state;
- variance and tolerance; and
- last assessment timestamp.

`progress` MUST use `progressBasis`, accepted completed/total units, percentage or `null`, and measurement timestamp. It MUST NOT derive progress from activity volume.

## Required validation

Testing and validation need their own result vocabulary rather than reusing gate states.

Recommended validation execution states:

- `not-planned`;
- `planned`;
- `not-run`;
- `running`;
- `passed`;
- `failed`; and
- `blocked`.

| Validation state | Meaning |
|---|---|
| `not-planned` | Applicability and required validation have not been planned; this is not a pass or waiver |
| `planned` | Validation is required and its scope, owner, and method are defined |
| `not-run` | Planned validation has not executed or produced usable evidence |
| `running` | Validation is currently executing and has no final result |
| `passed` | The defined validation completed successfully within its recorded scope and limitations |
| `failed` | The defined validation completed and one or more required expectations were not met |
| `blocked` | Validation cannot proceed because a recorded dependency, environment, access, or decision is unresolved |

Each required validation record MUST identify ID, type, requirement or risk covered, responsible function, execution state, environment, evidence, result timestamp, limitations, and controlling gate.

`waived` is not a test result. A test that was not run remains `not-run`; an accountable gate or exception record may separately waive the requirement.

## Security, compliance, environments, and documentation

The data contract MUST provide reference fields for:

- security/data classification and classification authority;
- security baseline location and owner;
- privacy review when applicable;
- applicable legal, records, accessibility, procurement, and policy references;
- environment identifiers and purpose;
- production environment and owner;
- required checks and validation records;
- documentation root and locations for product, architecture, decisions, roadmap, sprint, review, release, and operations artifacts.

These are references and summaries. Detailed policy, architecture, evidence, and operational procedures remain in their authoritative artifacts.

## Authoritative artifact records

Remove undefined `authorityState: active`. Each artifact record MUST identify:

- stable artifact identifier;
- type;
- title;
- authority level or role;
- owner;
- location;
- controlled version or revision;
- canonical decision state;
- approved by and approval date when applicable;
- superseding artifact when applicable; and
- content digest or controlled-record identifier when required.

External authorities MUST use a stable, accessible controlled location or official record identifier. An adopting developer must be able to locate or request the governing source. This proposal does not authorize copying, converting, or editing the authoritative Word framework.

## Project-management-system translation

For external project-management integration:

- the SGK stable identifier remains the cross-system key;
- `entityType`, `parentId`, and relationship identifiers preserve hierarchy;
- each synchronized field identifies its authoritative source;
- local display statuses map to one canonical state;
- timestamps, owners, approvals, evidence, and baseline revisions are preserved;
- synchronization conflicts become findings; and
- no external tool silently changes a gate, baseline, authority, acceptance, or release decision.

BuildTracker implementation remains separate under `FC-005 — FUTURE` until SGK is approved.

## Schema evolution

`schemaVersion` follows Semantic Versioning independently of the SGK content version:

- PATCH: clarification or backward-compatible optional field;
- MINOR: backward-compatible field or allowed-value addition;
- MAJOR: incompatible rename, removal, type change, or semantic change.

The proposed changes are backward-incompatible with the current `1.1.0` field names and gate structure, so Semantic Versioning requires a new major schema version. Adopt `2.0.0` if the owner approves this contract. The schema version is independent of the SGK content version; SGK v1.0 may validly use `project.json` schema 2.0.0.

## Future consideration

### FC-007 — Executable `project.json` Schema and Validation

- **Approved disposition:** NOW
- **Authorized scope:** Publish a tool-neutral JSON Schema Draft 2020-12 contract, migrate the SGK `project.json` to schema 2.0.0, require schema validation during bootstrap and material state changes, and record the validator identity and result as evidence.
- **Boundary:** Schema conformance validates structure, types, formats, required fields, and canonical values. It does not establish truth, evidence sufficiency, accountable approval, gate satisfaction, risk acceptance, release authority, or policy compliance.
- **Excluded scope:** Automated governance decisions, CI/CD blocking, synchronization, dashboards, and general-purpose migration tooling.
- **Relationship:** Automated governance enforcement remains separately governed by `FC-001 — FUTURE`.

## Implementation record

- **Implemented at:** 2026-09-08T12:35:12-06:00
- **Schema:** `.governance/schemas/project.schema.json`
- **Schema dialect:** JSON Schema Draft 2020-12
- **Schema version:** `2.0.0`
- **Schema digest:** `sha256:1efc70552dcd0393b9ee6af576dd895382d7047ce295a95f5c7339762f94d404`
- **Migrated instance:** `project.json`
- **Portable linkage:** `project.json` references both `GOVERNANCE.md` and its repository-relative schema.
- **Integrated guidance:** `README.md`, `GOVERNANCE.md`, `.governance/rules/05-project-state.md`, `CONTRIBUTING.md`, the bootstrap prompt, sprint template, pull-request template, review index, and Future Considerations.
- **Positive validation:** The SGK `project.json` passed strict schema validation using `ajv-cli` 5.0.0 with `ajv-formats` 3.0.1.
- **Negative validation:** Noncanonical work status, unexpected fields, missing satisfied-gate evidence, lifecycle/phase mismatch, and completed work without approved readiness were rejected.
- **Operational boundary:** Schema validation establishes syntax and structural conformance only. Governance approval and automated enforcement remain outside the schema.

## Closeout record

- **Decision:** Accepted by the SGK owner.
- **Decision recorded:** 2026-09-08T12:47:50-06:00
- **Accepted scope:** The Section 4 data contract, schema, migrated `project.json`, linked guidance, and recorded validation evidence.
- **Continuing limitation:** Structural validation does not establish factual truth, evidence sufficiency, governance approval, risk acceptance, or release authority.
- **Result:** `GATE-GOV-SGK-DATA-CONTRACT-001` is satisfied. Section 5 cross-document readiness review is the active review.

## Owner decisions approved

The SGK owner approved decisions 1–8 as written and changed decision 9 to the bounded NOW disposition recorded below.

1. Approve the proposed top-level data contract.
2. Approve a separate `authorizedWork` record.
3. Approve scoped gate records as a list rather than one function-keyed object.
4. Approve `plan.comparisonState` and immutable baseline revisions.
5. Approve the validation execution-state vocabulary.
6. Approve the authority, security, compliance, environment, and documentation reference fields.
7. Approve replacing undefined artifact `authorityState` with controlled artifact metadata.
8. Approve the external-authority reference requirement without editing or copying the Word framework yet.
9. Implement `FC-007 — NOW` within the bounded structural-validation scope above; retain automated governance enforcement under `FC-001 — FUTURE`.

## Post-closeout schema amendment — Finding 14

The later [Final Independent Audit](08-final-sgk-audit.md) identified `FINDING-SGK-014`: schema 2.0.0 could not uniformly represent the release-identity tuple already required by the Release Rules. On 2026-09-09, the owner approved the finding's NOW disposition and directed the bounded correction.

Schema `3.0.0` replaces the flat nullable candidate fields with required, state-dependent `release.candidateIdentity` and `release.finalIdentity` fields. The candidate structure contains the `-rc.N` version and tag, full source revision, artifact name/format/SHA-256 digest/retained location, and detached candidate-record ID/location. The final structure contains the normal final tag, detached release-record ID/location, distribution location, and release timestamp. It also requires `release.releaseType` (`distribution`, `runtime`, or `hybrid`), a top-level current `distribution` baseline independent of the active release event, and `summary.currentDistributionBaseline`. Current `planned` state keeps both release identities `null` without erasing an existing distribution or production baseline.

This is a MAJOR schema change because existing release objects require incompatible field names and structure. Schema 2.0.0 and its owner acceptance remain preserved as historical evidence at [project.schema-2.0.0.json](../../../.governance/schemas/history/project.schema-2.0.0.json); schema 3.0.0 is the current accepted contract following owner closeout of Finding 14 on 2026-09-09.

- **Schema version:** `3.0.0`
- **Schema digest:** `sha256:c75528d6a332cd0e7fd9f7b380ac523ff12a573c9fea9b1b276be4b9ef498651`
- **Positive validation:** Ten release-state, baseline, and SemVer-profile structures pass strict Draft 2020-12 validation, including distribution, runtime, hybrid, rolled-back, superseded, retained-baseline, and scheme-qualified revision cases.
- **Negative validation:** Forty contract cases reject as expected, covering the original five cases plus release sequence, identity, authorization, applicable baseline, target-version, SemVer syntax/profile, tag, commit, and immutability violations.
- **Portable limitation:** Standard Draft 2020-12 validates formats, state-dependent presence, and applicable baseline population but cannot compare target, candidate, distribution, production, and summary version values for equality or resolve external Git, record, and artifact identities. The Release Rules retain those accountable verification duties.
- **Boundary:** This correction is executable structural validation under `FC-007`; it does not implement automated governance enforcement under `FC-001`.
