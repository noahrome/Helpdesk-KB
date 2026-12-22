# Governance Rules

Uppercase normative terms use the meanings in BCP 14 as established by `GOVERNANCE.md`.

## Before work begins

1. Read `GOVERNANCE.md`.
2. Read `project.json` and confirm it represents the current project state.
3. Read the rule files relevant to the work.
4. Locate the active controlling sprint or other authorized change record.
5. Confirm the change class, scope, exclusions, required reviews, readiness, and release authority.
6. Report the work-identity preflight required by `05-project-state.md` and `30-development.md` before changing the project.
7. Read the controlled NIST appendix and project applicability profile when the work affects security, privacy, AI models or systems, dependencies, repositories, build or artifact systems, CI/CD, release, or operations.

Do not implement from an informal request alone when the change class requires an approved plan or sprint.
Do not implement until the controlling sprint or change record is approved and has work status `ready`.

## Precedence

Apply this authority order:

1. Organizational SDLC Framework
2. Project `GOVERNANCE.md`
3. Approved Architecture Decisions
4. Product Definition
5. Approved Roadmap
6. Active Sprint Specification
7. Repository / Agent Rules
8. Implementation Decisions

Stop and escalate when two authorities conflict or a material decision is missing. Do not resolve the conflict by choosing the easier instruction.

Applicable law and formally adopted City policy constrain all work without changing this project-artifact order. Architecture constrains implementation but does not silently redefine approved product outcomes or scope. Material product/architecture conflict requires a joint recorded decision by the accountable product and architecture authorities; governance authority resolves any remaining authority conflict.

## Scope and decisions

- Anything not explicitly authorized remains out of scope.
- Distinguish facts, approved decisions, assumptions, recommendations, and open questions.
- Do not convert an assumption or recommendation into implementation without the required approval.
- Keep discovery bounded to the current decision.
- Record nonessential forks in `docs/planning/future-considerations.md` as `NOW`, `FUTURE`, or `DECLINED`.
- Only an authorized `NOW` disposition changes current scope.

## Authority

- Planning authorities own what, why, and boundaries.
- Development owns implementation method within those boundaries.
- Review and release functions retain their distinct authority.
- No contributor gains approval authority from performing the work. Only the accountable human authority identified in controlled project state may approve a material exception, failed-gate disposition, or release, subject to applicable independence requirements; an AI agent or subagent may never make those decisions.
- Before implementation, identify the accountable product/outcome, acceptance, architecture, coordination, development, QA, security/privacy, accessibility/UX, documentation, release, and operations functions applicable to the work.
- Delegated work does not transfer the accountable function's authority or make a subagent an independent approver.
- For SGK itself, the Enterprise AI Manager is the accountable approval authority for all SGK authorizations. The Enterprise AI Manager MUST record consultation with the CISO, Legal, or another City subject-matter authority when that function's assigned responsibilities are materially implicated; consultation informs but does not transfer the SGK decision. Controlling law or formally adopted City policy may require concurrence or assign a decision elsewhere.
- The SGK v1.0 distribution-specific consultation sequencing decision is recorded in `GOVERNANCE.md`; pending consultation remains visible and does not block this publication build.
- An adopting project MUST replace the SGK-specific authority assignments with its own controlled functional assignments; copying the SGK repository does not copy its approvals or confer the Enterprise AI Manager's SGK authority on project delivery decisions.

## Conformance and external obligations

- Determine SGK applicability and identify applicable law, policy, security, privacy, records, accessibility, procurement, licensing, data-governance, continuity, and operational obligations during discovery and before architecture approval.
- Adopt and tailor the controlled NIST baseline in `GOVERNANCE.md` and `docs/appendices/nist/`; record every core and mandatory applicability assessment, including accountable `not-required` decisions and evidence.
- Reference the controlling authority; do not invent City values or infer approval from a missing record.
- Tailoring may change implementation detail but must document equivalent control coverage and must not weaken a mandatory SGK requirement.
- A deviation requires a recorded, authorized exception with scope, risk, compensating controls, duration, and review date.

## Change control

- Classify every change as C1, C2, C3, or C4 before implementation.
- Use the higher class when uncertainty could materially affect risk or required review.
- Keep the active sprint or change record current when an approved change occurs.
- Do not use refactoring, cleanup, dependency updates, or “best practice” as a reason to expand scope silently.

## Project state

- Use `.governance/rules/05-project-state.md` for canonical lifecycle, work, blocking, gate, health, plan, progress, release, production, finding, and decision states.
- Keep state dimensions separate; do not use one state to imply another.
- Record the actor or function, timestamp, reason, and evidence for material state changes.
- Preserve approved baselines and prior state history.
- Do not report unknown or missing information as success, approval, completion, or authorization.
- A tool-specific status must map to exactly one applicable canonical SGK state.

## Findings

Create a finding when work exposes a failed requirement, material ambiguity, architecture conflict, security concern, dependency problem, UX issue, release blocker, production issue, or decision outside the current function's authority.

At minimum record: identifier, source, type, severity, finding, impact, affected work, recommendation, decision owner, and status (`open`, `in-remediation`, `resolved`, `risk-accepted`, `deferred`, or `closed`).

## Completion

Work is `complete` only when its authorized acceptance criteria, required tests, documentation, reviews, and state updates are complete. It becomes `accepted` only when the accountable owner accepts the outcome. Code completion alone is not lifecycle completion, acceptance, or release approval.
