# Product Rules

## Product authority

The approved Product Definition controls intended users, problem, outcomes, capabilities, workflows, scope, non-goals, UX direction, data and integration needs, success criteria, and release boundaries.

Implementation must serve the approved product outcome rather than substitute a technically convenient outcome.

## Idea and discovery

An identified problem, opportunity, mandated need, finding, or service outcome enters `idea` or `discovery` under an accountable product or business owner. Discovery continues only far enough to support a responsible proceed, revise, postpone, or reject decision.

Discovery MUST address, as applicable:

- the problem, affected users, current process, intended outcome, and public value;
- initial scope, non-goals, constraints, dependencies, success measures, and material unknowns;
- available and required data, integrations, environments, and operational ownership; and
- security, privacy, accessibility, records, procurement, legal, funding, continuity, and public-safety considerations.

The Product Concept MUST record the problem, users, proposed outcome, initial scope, value, constraints, known obligations, unresolved questions, owner, and decision requested. Discovery is `complete` when the evidence is assembled and `accepted` only when the accountable product or business authority accepts the concept. Rejected, cancelled, or postponed work remains traceable using canonical decision, work, and finding states.

## Product Definition requirements

The Product Definition converts an accepted concept into the controlled definition of what the product must accomplish. It MUST define, as applicable:

- intended users, roles, outcomes, capabilities, and major workflows;
- success, error, empty, boundary, and recovery behavior;
- functional and nonfunctional requirements;
- data, integration, privacy, security, accessibility, records, and operational requirements;
- scope, non-goals, initial UX direction, and success criteria;
- prototype, MVP, and release boundaries; and
- accountable product owner and approval evidence.

Acceptance criteria MUST be observable and testable. Product approval authorizes architecture work; it does not authorize implementation. Development planning begins only after applicable product, architecture, and governance decisions are sufficiently approved.

## Prototype evaluation

A prototype evaluates the first integrated product experience against the approved problem, users, outcomes, workflows, and product boundaries. The accountable product function MUST define the questions the prototype is intended to answer and the evidence required for a decision.

Evaluation MUST address, as applicable:

- whether the intended problem and user workflow are supported;
- whether major components and integrations operate together;
- whether architecture, security, privacy, accessibility, performance, data, and operational assumptions remain credible;
- whether intended users can complete the workflow, including material error and recovery paths; and
- what the integrated result revealed that earlier planning did not.

The prototype record MUST identify the evaluated version or revision, participants and accountable functions, environment and data constraints, evidence, findings, decision, conditions, next permitted stage, and controlled return path. Product acceptance of a prototype is not production readiness, candidate acceptance, or release authorization.

## Required behavior

- Trace work to an approved need, requirement, sprint item, or product finding.
- Preserve explicit non-goals and exclusions.
- Express acceptance criteria as observable user or system behavior.
- Cover required success, error, empty, boundary, and recovery behavior when relevant.
- Preserve approved terminology and interaction direction unless a change is authorized.
- Surface conflicts between requirements, UX, architecture, security, time, and dependencies.
- Distinguish user-confirmed facts and approved decisions from assumptions.
- Treat accessibility as a product requirement and acceptance concern, not only a final visual check. Identify the applicable organizational standard rather than inventing a conformance level.
- Identify what data is collected, generated, inferred, transmitted, stored, logged, shared, retained, and deleted, together with purpose, ownership, authorized users, classification, and applicable privacy requirements.
- Limit data collection, generation, inference, linking, monitoring, sharing, and retention to an approved purpose and minimum necessary scope. Identify foreseeable adverse privacy consequences to individuals, not only confidentiality or breach risk.
- When personal or sensitive information is involved, record the privacy applicability and impact-assessment decision before architecture approval and before a material processing change. Address data subjects and flows, purpose and authority, minimization, inference and linkage, retention and deletion authority, third parties and AI services, external transmission, secondary use, notices and individual participation or redress when applicable, mitigations, residual privacy risk, decision authority, evidence, and review date.
- Identify which product decisions and evidence are governance records and the controlling records authority or unresolved owner.

## Scope control

- Do not add adjacent features because they are useful, easy, conventional, or discovered during implementation.
- Do not remove or narrow a requirement solely to make delivery easier.
- Do not reinterpret an ambiguous requirement when different interpretations would materially change behavior or acceptance.
- Record optional forks in `docs/planning/future-considerations.md`; continue current work unless the fork is approved as `NOW`.
- Update the sprint or controlling product artifact visibly when an approved scope change occurs.

## Product completion

A product increment is complete only when the approved capability works as described, acceptance criteria are demonstrated, applicable privacy, security, UX, and accessibility expectations are met, and required documentation is current. Technical completion without the intended outcome is not acceptance.
