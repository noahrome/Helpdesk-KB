# Architecture Rules

## Governing boundary

Approved architecture decisions control system structure, technology constraints, data boundaries, interfaces, identity, environments, hosting, observability, repository structure, and deployment strategy.

Development may choose reversible implementation details within those boundaries. Development may not silently change the boundary itself.

Architecture MUST follow the approved Product Definition. An architecture constraint may limit implementation options, but it MUST NOT silently redefine product outcomes, scope, users, or acceptance criteria. A material cross-domain conflict returns to the accountable product and architecture authorities for a joint recorded decision.

## Required behavior

- Read applicable architecture definitions and decision records before design or implementation.
- Trace architectural work to an approved product requirement, sprint, finding, or decision.
- Preserve established component responsibilities, data ownership, interface direction, trust boundaries, and environment separation.
- Prefer the smallest design that satisfies approved requirements and known constraints.
- Treat a new framework, platform, external service, database, integration, or major library as an architectural decision unless already authorized.
- Keep dependency direction explicit and avoid hidden coupling across approved boundaries.
- Design migrations, compatibility, rollback, and operational effects when data or interfaces change.
- Record material decisions as: Decision → Reason → Alternatives → Consequences → Date.

## External obligations and supply chain

Before architecture approval, identify the applicable legal, City policy, security, privacy, records, accessibility, procurement, licensing, data-governance, continuity, and operational constraints as controlled inputs. Reference the accountable source; do not invent a local requirement or approval.

Evaluate material external services, acquired software, AI tools, libraries, build systems, hosting, and integrations for:

- business and technical ownership;
- data handling, access, residency, sharing, retention, and return;
- security, privacy, licensing, intellectual-property, and procurement obligations;
- support, vulnerability, dependency, update, continuity, and recovery responsibilities;
- audit and evidence access; and
- portability, exit, replacement, and vendor-lock-in effects.

Public availability of a package, service, model, or tool does not constitute organizational approval.

## Security, privacy, and provenance design

Before architecture approval, the accountable architecture and security/privacy functions MUST complete or reference a proportionate risk analysis covering system boundaries, assets, identities, data flows and processing purposes, trust boundaries, threat and misuse scenarios, privacy problems for individuals, external parties, dependencies, build and delivery paths, operational detection, response, and recovery. C4 work and material C3 work MUST use a documented threat model; lower classes MUST still record the risk decisions material to their scope.

The architecture record MUST identify the project's applicability and tailoring of the controlled NIST baseline in `GOVERNANCE.md`. It MUST map applicable outcomes or practices to project requirements, controls, evidence, owners, and review dates, and record any `not-required`, equivalent-control, exception, or residual-risk decision with its authority.

When NIST SP 800-218A applies, architecture MUST identify the AI model or system boundary and preserve traceability for relevant model, version, data, weights, configuration, evaluation, pipeline, supplier, and deployment lineage. When NIST SP 800-204D applies, architecture MUST address trusted sources, repository and pipeline trust, isolated or hardened execution, attributable and least-privilege access, dependency and component inventory, input/output integrity, build provenance or attestations, artifact protection, monitoring, and handoffs between systems. Controls are scaled to risk, but omission requires an accountable applicability decision.

## Escalate before implementation

Escalate when work would:

- change fundamental architecture or deployment topology;
- create or move a data boundary;
- change an external or cross-component contract materially;
- introduce a major dependency or vendor commitment;
- create an unapproved data use, external transmission, procurement obligation, or material portability constraint;
- weaken isolation, resilience, observability, or recovery assumptions;
- contradict an approved decision; or
- require an assumption with material cost, security, product, or operational impact.

Do not hide an architectural change inside refactoring or implementation detail.

## Evidence

Architecture-sensitive work must identify the controlling decision, risk analysis or threat model, privacy assessment when applicable, NIST applicability and tailoring, tests or validation performed, known consequences, and any approved deviation. Unresolved deviations block completion until the accountable architecture authority decides them.
