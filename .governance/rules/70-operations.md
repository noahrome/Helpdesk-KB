# Operations and Evolution Rules

## Purpose and boundary

These rules govern production operations and evolution after release. They preserve service ownership, current production state, operational evidence, and controlled return into the SDLC. They do not add retirement or decommissioning to SGK v1.0; that work remains `FC-006 — FUTURE`.

## Required operational baseline

Every production capability MUST identify:

- accountable production owner and support responsibilities;
- current production version, source/artifact identity, environment, and configuration baseline;
- service objectives or accepted operational expectations;
- monitoring, logging, alerting, escalation, and user-communication ownership;
- incident, vulnerability, maintenance, dependency, certificate, infrastructure, backup, and recovery responsibilities;
- backup and recovery validation evidence appropriate to risk;
- known issues, operational findings, accepted risks, and review dates;
- release, deployment, rollback, and configuration history locations; and
- current operations documentation and knowledge owner.

Operational state uses `not-released`, `operational`, `degraded`, `incident`, or `suspended` as defined by `05-project-state.md`. A production state other than `not-released` MUST identify the production baseline, environment, owner, evidence, and assessment time.

## Monitoring, support, and evidence

Monitoring and alerting MUST cover the service expectations and material failure modes identified by product, architecture, security, release, and operations decisions. Logs and evidence MUST preserve necessary auditability without exposing secrets or unnecessary sensitive data.

Operational monitoring MUST address the applicable Detect outcomes in the controlled NIST baseline, including material identity, data, dependency, repository, pipeline, artifact, configuration, service, privacy, and security events. When an AI model or system is in scope, monitor the production risks, misuse indicators, supplier/model changes, and behavior or drift identified by the approved assessment.

Operational events, support trends, service performance, user feedback, dependency status, and unresolved risks MUST be reviewed at a frequency proportionate to impact and risk. Missing or stale evidence MUST NOT be represented as healthy operation.

## Incidents and vulnerabilities

Incident work follows: Detect → Assess → Contain → Restore → Investigate → Correct → Document → Prevent. The project MUST record severity, affected baseline and users, owner, timeline, containment/restoration decisions, evidence, communications, root or contributing causes when known, corrective work, and prevention actions.

Security findings follow severity assessment, containment when required, remediation, security validation, release, and documentation. Emergency work may use an authorized expedited path but retains minimum security, testing, release identity, rollback, approval, and retrospective-review controls.

Each project MUST maintain a vulnerability intake and reporting channel, severity and prioritization method, remediation or mitigation expectations, recurring component and dependency monitoring, coordinated-disclosure responsibilities, and notification authority appropriate to its risk and obligations. Material incidents and vulnerabilities require root or contributing-cause analysis, a search for related weaknesses when reasonable, and recorded improvement actions.

## Maintenance and recovery

Maintenance, dependency updates, certificates, infrastructure changes, data corrections, and recovery work MUST trace to an authorized change, affected baseline, change class, target release, validation, applicable specialist gates, release decision, and resulting operational state.

Backup existence is not recovery evidence. Projects MUST validate recovery at a frequency and depth set by the accountable operations and risk functions and retain the result and limitations.

Recovery evidence MUST address restoration of required service, data, configuration, identities, and trusted artifact or model baselines; integrity validation; required stakeholder communications; and lessons incorporated into requirements, architecture, tests, monitoring, or operating procedures.

## Feedback and evolution

User feedback, service measures, incidents, findings, technology changes, and policy changes may initiate evolution. They do not silently authorize implementation.

Use these controlled return patterns:

- defect: Finding → Triage → Fix → Test → Regression Test → Release;
- maintenance: Plan or authorized change → Build → Applicable Review → Release;
- enhancement: Request → Product Review → Scope → Sprint → Build → Review → Release;
- new feature: Product Definition → Planning → Sprint → Build → Review → Release;
- material integration or upgrade: Product and Architecture review before implementation;
- security finding: Finding → Severity Assessment → Containment when required → Remediation → Security Validation → Release → Documentation; and
- spin-off product: Idea → Discovery under its own Constitution and lifecycle.

Capitalized activities above are not new canonical stages or statuses. Each managed record maps to `05-project-state.md` and retains its source, owner, change class, affected baseline, target release, gates, evidence, and transition history. Backward lifecycle movement requires a recorded reason, controlling finding or decision, decision owner, timestamp, and affected release or capability.

## Operations completion and handoff

An operational change is `complete` only when its authorized work, validation, documentation, state updates, and handoff evidence are complete. It is `accepted` only by the accountable owner. Release authorization and evidence-based operational health remain separate decisions.
