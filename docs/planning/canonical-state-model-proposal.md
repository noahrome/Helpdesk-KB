# Canonical Lifecycle and Project State Model — Proposal

## Document control

- **Status:** Approved and Incorporated
- **Authority:** Historical planning and decision record; `.governance/rules/05-project-state.md` is authoritative
- **Purpose:** Define a tool-neutral state model for consistent governance, project reporting, and project-management-system translation
- **Authoritative location:** `.governance/rules/05-project-state.md`
- **Incorporated into:** `GOVERNANCE.md`, `project.json`, `README.md`, `CONTRIBUTING.md`, sprint template, pull-request template, bootstrap prompt, and applicable governance, development, testing, and release rules

## Recommendation: policy plus implementation guidance

SGK should establish a mandatory semantic standard without requiring every project to use one rigid board, screen, or detailed workflow.

The model should have three layers:

1. **Policy requirements — mandatory**
   - Required state dimensions and their meanings
   - Required minimum fields
   - Authority and evidence requirements
   - Transition integrity
   - Baseline preservation
   - Truthful reporting
2. **Standard defaults — required unless an approved exception exists**
   - Canonical values and identifiers
   - Default transition model
   - Default mappings into common project-management categories
   - Required at-a-glance project summary
3. **Implementation guidance — adaptable**
   - Dashboard layouts
   - Tool configuration
   - Role-specific views
   - Display labels and colors
   - Additional project-specific workflow states that map to the canonical model

Projects may add detail but must not redefine, merge, or weaken the canonical meanings. A project-management system may mirror or operationalize the model but must not become a competing policy authority.

## Design principles

- Lifecycle stage, work status, gate state, blocking state, health, plan comparison, release state, and production state answer different questions and must remain distinct.
- `complete`, `accepted`, and `released` are not interchangeable.
- A stronger delivery status does not imply that a missing gate is satisfied.
- Blocked is a condition, not a replacement for the item's actual work status.
- Project status is a summary; authoritative state belongs to the applicable capability, release, sprint, work item, finding, decision, artifact, or deployment.
- A project may have one version in production while another is in development.
- State changes, backward lifecycle movement, rebaselines, waivers, and risk acceptance must remain visible and attributable.
- Unknown or unavailable information must be reported as unknown rather than inferred as successful.

## 1. Lifecycle stage

Lifecycle stage answers: **Where is this capability or release in the authoritative SDLC?**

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

Lifecycle movement may go backward. Every backward transition must record:

- Previous stage
- New stage
- Reason
- Controlling finding or decision
- Decision owner
- Timestamp
- Affected release or capability

System retirement is not included because the master framework does not currently establish a retirement phase. It is tracked separately as `FC-006 — System Retirement and Decommissioning Lifecycle`.

## 2. Work status

Work status answers: **What is happening with this specific item?**

| Canonical value | Meaning |
|---|---|
| `proposed` | Identified but not yet authorized for planning |
| `draft` | Being defined |
| `in-review` | Presented for review or decision |
| `approved` | Authorized but not yet ready to begin |
| `ready` | Dependencies and required inputs are satisfied |
| `in-progress` | Authorized work is actively underway |
| `complete` | Implementer reports the work and required evidence complete |
| `accepted` | Accountable owner has accepted the completed outcome |
| `cancelled` | Work was intentionally ended without acceptance |

Required distinctions:

- `complete` does not mean `accepted`.
- `accepted` does not mean `released`.
- `released` does not mean operationally healthy.
- `blocked` is not a work status.

### Default project-management category mapping

| SGK work status | General category |
|---|---|
| `proposed`, `approved`, `ready` | To Do |
| `draft`, `in-review`, `in-progress`, `complete` | In Progress |
| `accepted`, `cancelled` | Done |

A tool may use additional display statuses, but every tool status must map to exactly one canonical SGK work status.

## 3. Blocking state

Every active item may separately record:

- `isBlocked`: `true` or `false`
- Blocker identifier
- Blocker description
- Blocker type
- Decision or action required
- Accountable owner
- Date identified
- Required-by date
- Affected work
- Current mitigation
- Escalation status

An item must not be labeled blocked without identifying what would unblock it and who owns that action.

## 4. Gate state

Gate state answers: **Has the accountable function supplied the required decision and evidence?**

| Canonical value | Meaning |
|---|---|
| `not-assessed` | Applicability has not been determined |
| `not-required` | Accountable authority determined that the gate does not apply |
| `pending` | Required, but evidence is not ready |
| `in-review` | Evidence is being evaluated |
| `satisfied` | Required evidence and decision are complete |
| `blocked` | An unacceptable condition prevents advancement |
| `waived` | Accountable authority formally accepted an exception |

Every `satisfied` or `waived` gate must record:

- Gate owner
- Decision
- Decision date
- Evidence
- Scope
- Conditions
- Expiration or review date when applicable

A material change after gate satisfaction resets affected gates to `pending` or `in-review`.

## 5. Health

Health answers: **How likely is the item to meet its approved commitments?**

| Canonical value | Meaning |
|---|---|
| `unknown` | Insufficient current evidence |
| `on-track` | Expected to meet approved scope and commitments |
| `at-risk` | A material risk may prevent meeting commitments |
| `off-track` | Current evidence shows a commitment will not be met without intervention |

Health must include:

- Reason
- Evidence
- Assessor
- Assessment date
- Required corrective action when applicable

`on-track` must not be used merely because no problem has been reported.

## 6. Plan comparison

Plan comparison answers: **How does the current forecast compare with the approved baseline?**

| Canonical value | Meaning |
|---|---|
| `not-baselined` | No approved schedule baseline exists |
| `ahead` | Forecast completion is earlier than baseline |
| `on-plan` | Forecast remains within approved tolerance |
| `forecast-late` | Baseline date has not passed, but forecast exceeds it |
| `late` | Baseline date has passed and the item is incomplete |
| `complete` | Actual completion has been recorded |

Required schedule fields:

- Baseline start
- Baseline finish
- Forecast start
- Forecast finish
- Actual start
- Actual finish
- Schedule variance in calendar days
- Approved tolerance

The approved baseline must not be overwritten. Replanning creates a new baseline revision that records:

- Previous baseline
- New baseline
- Reason
- Scope effect
- Approver
- Approval date

## 7. Progress

Progress answers: **How much accepted outcome has been completed?**

Required fields when progress is measured:

- `percentComplete`
- `progressBasis`
- Completed units
- Total units
- Measurement date

Permitted bases include:

- Accepted work items
- Weighted milestones
- Satisfied required gates
- Accepted capabilities

Progress must not be based solely on:

- Lines of code
- Number of commits
- Hours consumed without delivered evidence
- Number of AI prompts
- Unaccepted technical activity

If no defensible measurement basis exists, progress is `null`, not an estimate presented as fact.

## 8. Release state

Release state answers: **What decision state applies to this identified release?**

| Canonical value | Meaning |
|---|---|
| `not-planned` | No release target exists |
| `planned` | Target version and intended scope exist |
| `candidate` | Immutable candidate passed production-readiness requirements |
| `authorized` | Release authority approved production release |
| `released` | Authorized version was deployed and recorded |
| `failed` | Release attempt failed |
| `rolled-back` | Production was restored to a prior baseline |
| `superseded` | A newer supported release replaced it |
| `withdrawn` | Release was removed from consideration or availability |

Development and validation progress remain represented by lifecycle stage and work status. Release state must not duplicate the entire lifecycle.

## 9. Production state

Production state answers: **What is the current user-facing operational condition?**

| Canonical value | Meaning |
|---|---|
| `not-released` | No production baseline exists |
| `operational` | Production is operating within accepted expectations |
| `degraded` | Service remains available with material impairment |
| `incident` | Active incident management is underway |
| `suspended` | Production use has been intentionally stopped |

System retirement remains outside this proposal under FC-006.

## 10. Finding and decision states

### Finding states

- `open`
- `in-remediation`
- `resolved`
- `risk-accepted`
- `deferred`
- `closed`

`risk-accepted` replaces the ambiguous finding status `accepted`. Risk acceptance must identify the accepting authority, scope, reason, conditions, and review or expiration date.

### Decision states

- `draft`
- `proposed`
- `approved`
- `rejected`
- `superseded`

## 11. Managed entities and relationships

The canonical model applies as relevant to:

- Project
- Capability or roadmap item
- Release
- Sprint
- Work item
- Finding
- Decision
- Change or pull request
- Artifact
- Deployment

A project may simultaneously have one version in production, another release in development, multiple capabilities in different lifecycle stages, and multiple findings undergoing remediation. Project-level state is therefore a derived summary. Authoritative detailed state belongs to the applicable managed entity.

Every managed entity must have, as applicable:

- Stable identifier
- Entity type
- Title or outcome
- Parent and related identifiers
- Accountable owner
- Lifecycle stage
- Work status
- Blocking state
- Health
- Plan comparison
- Change class
- Target version or production baseline
- Required gates
- Evidence references
- Last-updated timestamp

## 12. At-a-glance project summary

Every project summary should display:

- Project outcome
- Accountable owner
- Current production baseline
- Active target release
- Current lifecycle stage
- Work status
- Health and reason
- Plan comparison
- Accepted progress
- Next milestone
- Next required gate or decision
- Active blockers
- Decisions required
- Last-updated timestamp

### Role-specific views

- **Executive:** outcome, health, plan variance, target release, and top blockers or decisions
- **Manager / PM:** baseline, forecast, scope, milestones, dependencies, and ownership
- **TPM:** lifecycle stage, cross-team dependencies, gates, risks, unresolved decisions, and release coordination
- **Developer:** authorized work, acceptance criteria, status, blockers, tests, change record, and remaining gates
- **End user:** production state, current version, availability, known issues, and release notes

Each view must derive from the same canonical project state. Role-specific presentation must not create conflicting status records.

## 13. Incorporation record

The approved model was incorporated by:

1. Convert this proposal into `.governance/rules/05-project-state.md` using normative policy language.
2. Add the constitutional state-integrity principles to `GOVERNANCE.md`.
3. Implement the canonical fields and values in `project.json`.
4. Update the sprint and pull-request templates to capture required state transitions and evidence.
5. Update the bootstrap prompt to initialize the state model.
6. Update README and contributing guidance.
7. Reconcile affected governance, testing, and release rules.
8. Reserving any change to the authoritative Word framework for final policy consolidation and explicit authorization.

## 14. Approved owner decisions

The owner approved these material decisions:

1. Use the lifecycle values defined in this proposal.
2. Treat blocked as a separate condition rather than a work status.
3. Keep `complete`, `accepted`, and `released` distinct.
4. Preserve original and revised plan baselines instead of overwriting dates.
5. Permit progress percentages only when supported by a defined evidence-based calculation.
6. Replace finding `accepted` with `risk-accepted`.
7. Keep system retirement outside SGK v1.0 as FC-006.

## References

- `AI-Assisted Software Development Lifecycle Framework v1.0` — authoritative conceptual lifecycle
- [The 2020 Scrum Guide](https://scrumguides.org/scrum-guide.html) — artifact transparency and Definition of Done
- [Jira workflow status](https://support.atlassian.com/jira-cloud-administration/docs/what-is-a-workflow-status/) — configurable statuses mapped to common status categories
- [GitHub Projects fields](https://docs.github.com/en/issues/planning-and-tracking-with-projects/understanding-fields) — configurable fields, dates, iterations, and relationships
