# SDLC Governance Kit (SGK) v1.0

SGK is a small, tool-neutral operating system for governing software delivery from idea through production and continued evolution. It turns an SDLC framework into repository-level rules that humans and AI agents can follow without creating a workflow platform or approval bureaucracy.

Its governing objective is **decision traceability from idea to production**.

This repository is the controlled SGK distribution under development. Approval or release of this distribution does not, by itself, make SGK effective City policy. Formal City adoption requires a separate, recorded decision by the authorized City authority and completion of the policy-administration fields in `GOVERNANCE.md`.

## Read and review the handbook

The complete web, Word, and PDF publication is assembled from these controlled sources. See the [publication guide](publication/README.md) for the editions, revision-suggestion process, and rebuild instructions. The [Project Bootstrap Prompt](docs/bootstrap/project-bootstrap-prompt.md) remains the starting prompt for every adopting project.

Current publication progress and the owner-directed separate CISO/Legal consultation are recorded in the [publication closeout](docs/planning/sgk-v1-review/12-publication-closeout.md). Feedback proposes a governed revision; it does not change the Constitution or approve a release.

## What is included

- [`GOVERNANCE.md`](GOVERNANCE.md) — the reusable Project Constitution and authority model.
- [`project.json`](project.json) — a machine-readable snapshot of current project state that references the Constitution and governing schema.
- [`.governance/schemas/project.schema.json`](.governance/schemas/project.schema.json) — the portable JSON Schema 3.0.0 contract for `project.json` structure and canonical values.
- `.governance/rules/` — operational governance, project-state, product, architecture, development, testing, security, release, and operations rules.
- `.governance/rules/05-project-state.md` — the canonical lifecycle, work, gate, health, plan, progress, release, distribution-baseline, and production state model.
- `.governance/rules/70-operations.md` — production operations, incident, maintenance, feedback, and evolution controls.
- `docs/bootstrap/project-bootstrap-prompt.md` — the standard prompt for initializing every adopting project, including structure, project state, versioning, security, and bounded specialist-agent reviews.
- `docs/planning/sprints/sprint-template.md` — the standard planning-to-build implementation contract.
- `docs/planning/future-considerations.md` — a bounded place for useful forks that are not current scope.
- [`docs/appendices/nist/README.md`](docs/appendices/nist/README.md) — the controlled NIST security, privacy, AI, and software-supply-chain appendix, including five complete official publications and their SHA-256 digests.
- [`docs/reference/framework-source-provenance.md`](docs/reference/framework-source-provenance.md) — identifies the controlled organizational framework and labels the repository Word file as a non-authoritative derivative.

The retained root-level Word derivative and its two historical formatting scripts are provenance material, not part of the governed SGK adoption baseline or supported developer toolchain. The provenance record controls their disposition.

The conceptual lifecycle is:

**Idea → Discovery → Product Definition → Architecture → Development Plan → Sprint → Build → Review → Prototype → Production Readiness → Release → Operations → Evolution**

Feedback may return work to an earlier stage, but every transition must remain visible and documented.

## City adoption and applicability

The reusable SGK core requires an adopting organization to supply its own applicable law, policy, security, privacy, records, accessibility, procurement, data-governance, and operational authorities. SGK requires those obligations to be identified and evidenced; it does not invent local legal conclusions, classifications, standards, retention periods, or approvers.

When formally adopted, the City adoption record determines which software creation, material change, customization, integration, operation, prototype, low-code/no-code solution, script, automation, vendor configuration, open-source contribution, emergency change, legacy system, and contracted work is covered. Calling work a prototype, experiment, configuration change, or maintenance task does not create an informal exception.

The Enterprise AI Manager is the SGK owner and accountable approval authority for all authorizations made under SGK for the SGK itself. The Enterprise AI Manager consults the CISO on material cybersecurity matters, Legal on material privacy, legal, records, regulatory, or disclosure matters, and other City subject-matter authorities when their assigned responsibilities are materially implicated. Consultation and its disposition are recorded, but consultation does not transfer final SGK authorization authority. Applicable law or formally adopted City policy requiring concurrence or assigning a decision elsewhere remains controlling. Formal City adoption, effective date, review cycle, applicability, official publication location, and related administrative values remain controlled pre-adoption fields until supplied through the City adoption process.

## Adopt SGK in a project

Use this repository as the starting point for a governed project:

1. Create a new repository from this SGK repository, or clone it when the clone itself will become the project repository.
2. Run [`docs/bootstrap/project-bootstrap-prompt.md`](docs/bootstrap/project-bootstrap-prompt.md) with the developer's approved AI development tool.
3. Review and approve the resulting initialized baseline before product implementation begins.
4. Determine and record SGK applicability, governing external obligations, the controlled NIST baseline and project applicability profile, and the accountable product, technical, governance, security/privacy, QA, accessibility/UX, documentation, release, and operations functions.
5. Tailor `GOVERNANCE.md` to the project without weakening any higher-level organizational requirement.
6. Replace the SGK identity and current-state values in `project.json` with the adopting project's values, preserving its references to `GOVERNANCE.md` and `.governance/schemas/project.schema.json`.
7. Validate `project.json` against the bundled schema and record the validator, validator version, result, and limitations as evidence.
8. Create and approve the product, architecture, roadmap, and sprint artifacts needed for the project's change class.
9. Establish the designated primary-branch policy and integrate governance and C2-C4 changes through a pull request or equivalent reviewed change. Document any approved C1 expedited path separately.
10. Require every developer and AI agent to read the Constitution, current project state, relevant rules, and active sprint before changing the project.
11. Keep tool-specific instructions as adapters that point to `.governance/`; do not create competing copies of the rules.

Every adopting project begins with NIST CSF 2.0, NIST SP 800-218 SSDF 1.1, and NIST Privacy Framework 1.0 as the core security/privacy reference baseline. It must also assess NIST SP 800-218A and NIST SP 800-204D. When the delivered project develops, integrates, or acquires an applicable AI model or AI system, the applicable SP 800-218A practices are required; AI-assisted coding alone does not trigger that profile. When the project uses software components, repositories, build services, artifact systems, dependencies, or CI/CD, the applicable SP 800-204D practices are required. See the [controlled NIST appendix](docs/appendices/nist/README.md) and `.governance/rules/50-security.md`.

`project.json` is the project's concise current-state implementation of the Constitution; it is not a second Constitution or a workflow engine. Schema conformance confirms structure, types, formats, and canonical values. It does not prove that a statement is true, evidence is sufficient, an approver has authority, a gate is satisfied, risk is accepted, or a release is authorized.

Because `project.json` is a shared governed file, concurrent contributors and agents must not overwrite one another's state changes. Proposed updates should be reconciled by the designated project-state owner or primary agent and integrated through the project's reviewed Git workflow. An external project-management system may mirror the record only under the authority and synchronization controls in `.governance/rules/05-project-state.md`.

An adopting project must reset SGK-development-specific authorized work, history, gates, authorities, evidence, release, distribution, and production values. Those records describe development of the kit and must not be inherited as approvals for a new coding project.

For this distribution, Git is the version-control system, GitHub is the collaboration host, and `main` is the primary branch. An adopting organization may use an equivalent system only when it preserves history, review evidence, approvals, and release traceability.

## Repository workflow

1. Create a branch from the current primary branch.
2. Implement only the authorized sprint or change scope.
3. Run the project-defined validation, including `project.json` schema conformance when that file changes, and retain the results.
4. Open a pull request using the repository template. Use an equivalent reviewed change or approved C1 expedited path only when it satisfies the authority, evidence, traceability, and timing criteria in `GOVERNANCE.md`.
5. Obtain the review and specialist approvals required by the change class.
6. Merge only after required findings and checks are resolved and closed, risk-accepted, or formally waived by the accountable authority assigned that decision.
7. Treat publication or deployment execution and release authorization as separate actions.

SGK defines these controls but does not ship a universal CI/CD workflow. Each adopting project must define validation and delivery appropriate to its technology and risk. The portable schema is executable by any conforming JSON Schema Draft 2020-12 validator; it does not prescribe a language, IDE, AI tool, or validation vendor. Automated governance enforcement remains a future consideration.

The designated primary-branch policy applies even when a hosting plan cannot mechanically enforce branch protection. Unauthorized direct integration remains prohibited; platform protection is a supporting control, not the source of the obligation.

## Versioning baseline

SGK uses Semantic Versioning 2.0.0 for governed deliverables unless an approved project decision establishes an equivalent scheme. The bundled schema 3.0.0 is the standardized SemVer profile; an alternative scheme requires an approved, versioned alternative schema profile rather than only a different scheme label. Development, target-release, release-candidate, distribution-baseline, and production-baseline identities are distinct. A non-runtime distribution may be released while production state remains `not-released`. Published versions, tags, and artifacts are immutable; corrections require a new version.

Integration or squash-merge commits use Conventional Commits 1.0.0 and reference the controlling work. Commit type proposes version impact, change class determines governance risk, and release authority remains a separate decision. See `.governance/rules/60-release.md` and `CONTRIBUTING.md` for the complete rules.

## Create a governed project from GitHub

The canonical private template is `https://github.com/dpiersol/sdlc-governance-kit`.

Preferred approach:

1. In GitHub, open the SGK repository and select **Use this template**.
2. Create a new repository for the software project.
3. Clone that new project repository locally.
4. Run the [SGK Project Bootstrap Prompt](docs/bootstrap/project-bootstrap-prompt.md).
5. Complete and approve the adoption baseline before implementation begins.

Using the template creates a clean project repository without carrying SGK's development history into the product's history. Developers should not build an unrelated product directly in the canonical SGK repository.

## Authority model

The order of authority is:

1. Organizational SDLC Framework
2. Project `GOVERNANCE.md`
3. Approved Architecture Decisions
4. Product Definition
5. Approved Roadmap
6. Active Sprint Specification
7. Repository / Agent Rules
8. Implementation Decisions

Applicable law and formally adopted City policy constrain all work without changing the internal project-artifact order above. A lower-level artifact must not silently override a higher-level artifact. Architecture constrains implementation but may not silently redefine approved product outcomes or scope. A material product/architecture conflict requires a joint, recorded decision by the accountable product and architecture authorities, with governance authority resolving any remaining authority conflict.

Product, Architecture, and the accountable planning functions own **what, why, and boundaries**. Development owns **how** within those approved boundaries. QA, Security, UI/UX, TPM, Documentation, DevOps/Release, and Operations remain logically distinct functions even when one person or agent performs several of them.

## Proportional governance

Classify work before implementation:

- **C1 — Routine:** Build → QA → Release
- **C2 — Standard:** Plan → Build → relevant reviews → Release
- **C3 — Significant:** Product/Architecture → Sprint → Build → specialist reviews → Production Readiness → Release
- **C4 — Critical:** Full SDLC with explicit approvals

Apply only the reviews and gates relevant to the change. Governance should be proportional, but required evidence and release authority must never be implied.

## Canonical project state

SGK separates lifecycle stage, work status, blocking state, gate state, health, plan comparison, progress, release state, the current distribution baseline, and production state. These values answer different questions and must not be merged into one ambiguous status.

At a glance, a governed project must show its outcome, owner, current distribution baseline, current production baseline, active target release, lifecycle stage, work status, health, plan comparison, accepted progress, next milestone or gate, blockers, required decisions, and last update.

Projects and project-management tools may add local detail, labels, views, or workflow steps. Every local value must map to the canonical meanings in `.governance/rules/05-project-state.md`, and role-specific views must derive from the same authoritative state.

## Where to start

For any work item, read in this order:

1. `GOVERNANCE.md`
2. `project.json`
3. `.governance/rules/00-governance.md`
4. `.governance/rules/05-project-state.md`
5. the other rule files relevant to the work
6. the active controlling sprint or authorized change record

This operational reading sequence does not change the authority hierarchy above. It ensures contributors first understand the Constitution and current state before locating the higher-authority artifacts that control the specific work.

Before changing the project, the developer or AI agent reports the work-identity preflight required by `.governance/rules/30-development.md`: actor/function, authorized work and readiness, development and release identities, source branch/revision, permitted and prohibited actions, and the next required decision. The preflight is read from controlled state; it is not inferred from the wording of the task.

For a newly created project, begin with the [SGK Project Bootstrap Prompt](docs/bootstrap/project-bootstrap-prompt.md) before using the normal work-item sequence.

If the requested work is not authorized, stop implementation, record the issue or proposal, and escalate it. Optional improvements belong in `docs/planning/future-considerations.md` unless they are explicitly approved as current work.

See `CONTRIBUTING.md` for the Git and pull-request workflow.
