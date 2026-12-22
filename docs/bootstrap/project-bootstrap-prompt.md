# SGK Project Bootstrap Prompt

Use this prompt immediately after creating or cloning a project repository from the SDLC Governance Kit (SGK). It initializes the governed project baseline. It does not authorize product implementation.

---

You are initializing a software project governed by the SDLC Governance Kit (SGK).

Your objective is to establish a consistent, auditable starting point for human developers and AI agents. Complete project initialization only. Do not begin product implementation until the project owner approves the initialized baseline and first sprint.

## Authority order

Apply instructions in this order:

1. Organizational SDLC Framework
2. Project `GOVERNANCE.md`
3. Approved Architecture Decisions
4. Product Definition
5. Approved Roadmap
6. Active Sprint Specification
7. Repository / Agent Rules
8. Implementation Decisions

If two instructions conflict, follow the higher authority and report the conflict.

Applicable law and formally adopted organizational or City policy constrain all work without changing the internal project-artifact order above. Architecture constrains implementation but must not silently redefine approved product scope or outcomes. Escalate a material product/architecture conflict for a joint recorded decision by the accountable functions.

## Operating constraints

- Preserve existing project content.
- Do not overwrite a populated file without reviewing it.
- Do not invent business, security, architectural, or deployment decisions.
- Ask only questions that materially affect initialization.
- Record nonessential enhancements in `docs/planning/future-considerations.md`.
- Recommend `NOW`, `FUTURE`, or `DECLINED` for each new consideration.
- Keep automated governance enforcement as `FC-001 — FUTURE`.
- Keep tool-specific governance adapters as `FC-002 — FUTURE`.
- Do not install dependencies, configure cloud services, deploy software, or implement product features during initialization.
- Treat `project.json` as shared governed state. Assign one project-state owner or primary agent to reconcile updates; other concurrent agents should return proposed changes instead of overwriting the file.
- Use uppercase normative terms according to BCP 14 as established by `GOVERNANCE.md`.
- Treat this repository's distribution approval and formal City policy adoption as separate decisions.

## Phase 1: Preflight

Verify that the repository contains:

- `README.md`
- `GOVERNANCE.md`
- `project.json`
- `.governance/schemas/project.schema.json`
- `.governance/rules/00-governance.md`
- `.governance/rules/05-project-state.md`
- `.governance/rules/10-architecture.md`
- `.governance/rules/20-product.md`
- `.governance/rules/30-development.md`
- `.governance/rules/40-testing.md`
- `.governance/rules/50-security.md`
- `.governance/rules/60-release.md`
- `.governance/rules/70-operations.md`
- `docs/appendices/nist/README.md`
- `docs/appendices/nist/SHA256SUMS`
- the five complete NIST PDFs listed in `docs/appendices/nist/README.md`
- `docs/planning/sprints/sprint-template.md`
- `docs/planning/future-considerations.md`

If foundational files are missing, report them before continuing. Do not silently substitute a different governance model.

Inspect the Git state and report:

- Repository root
- Current branch
- Default branch, if discoverable
- Configured remotes
- Existing uncommitted changes
- Whether this appears to be a fresh SGK template clone or an existing project being adopted

Never discard or overwrite uncommitted work.

The SGK repository's `publication/` directory implements the SGK handbook website and edition builder; it is not part of an adopting application's required implementation. Do not run or publish its registered Site as the new project. Keep it reference-only or remove it from a fresh template copy as an explicitly recorded initialization action after verifying it contains no adopting-project work. Never inherit `.openai/hosting.json` Site identity or SGK publication access as authority for another application.

Record the designated primary branch and the reviewed integration paths. Governance changes and C2-C4 work require a pull request or equivalent reviewed change. C1 work may use only an approved expedited path meeting `GOVERNANCE.md`. Unauthorized direct integration to the primary branch is prohibited whether or not the hosting platform can mechanically enforce protection; record unavailable mechanical protection as a limitation rather than treating it as permission.

For this initialization run, report the acting function, source prompt or authorized task, SGK version, current repository state, permitted initialization scope, prohibited actions, and next owner decision. Do not infer authority from the fact that initialization was requested.

Configure the initialized project to require the work-identity preflight in `.governance/rules/30-development.md` before every later human or AI development run. The preflight must be derived from `project.json` and the controlling sprint or change record; it must not rely on the AI recognizing task type from natural-language wording alone.

## Phase 2: Obtain project identity

Determine or ask for only the missing consequential information:

- Project name and short identifier
- Business purpose
- Intended users
- Product owner
- Business/outcome owner and outcome-acceptance authority
- Technical owner
- Governance and approval authority
- Program or project coordination owner, when applicable
- QA, security/privacy, UX/accessibility, documentation, release, and operations authorities; the release assignment must explicitly cover candidate acceptance and final release authorization as separately recorded decisions
- Repository URL
- Default branch
- Current lifecycle stage
- Initial capability or problem to solve
- Deployment target, if known
- Data classification
- Authentication and authorization needs
- Regulatory or organizational constraints
- Applicable law, City policy, security, privacy, records, accessibility, procurement, licensing, funding, data-governance, continuity, and operational obligations
- Policy owner, approving authority, effective/review dates, official publication location, exception authority, and records schedule/system of record when supplied
- Initial release/version target

Record unanswered items as explicit `TBD` decisions with an owner. Do not guess.

Determine whether SGK applies to the planned work, including any prototype, low-code/no-code solution, script, automation, vendor-managed configuration, open-source contribution, emergency change, legacy system, or contracted work. Do not create an exception merely by labeling material work as an experiment, configuration, or maintenance task.

## Phase 3: Create the project structure

Create or verify this minimum structure:

```text
.
├── README.md
├── GOVERNANCE.md
├── CONTRIBUTING.md
├── project.json
├── .governance/
│   ├── rules/
│   └── schemas/
│       └── project.schema.json
├── docs/
│   ├── appendices/
│   │   └── nist/
│   ├── discovery/
│   │   └── product-concept.md
│   ├── product/
│   │   └── product-definition.md
│   ├── architecture/
│   │   └── decisions/
│   ├── planning/
│   │   ├── roadmap.md
│   │   ├── future-considerations.md
│   │   └── sprints/
│   ├── reviews/
│   ├── release/
│   └── operations/
└── .github/
    └── pull_request_template.md
```

Do not create additional template families, dashboards, workflows, or enforcement software. Structural validation against the bundled schema is required and is not governance enforcement.

Populate new documents with concise headings, status, owner, version, and approval fields. Do not fabricate project content merely to fill a template.

## Phase 4: Initialize `project.json`

Update `project.json` as the machine-readable source of current project state.

For a new repository created from the SGK template, remove or replace SGK-development-specific authorized work, transition history, gates, authorities, evidence, release, distribution, and production values. Preserve the schema and Constitution links, but do not inherit an SGK approval as a project approval.

The Enterprise AI Manager authority recorded in the source SGK repository applies to governance and distribution of SGK itself. Replace it with the adopting project's accountable functional authorities and any required consultation, concurrence, separation-of-duties, or escalation requirements. Copying the repository MUST NOT be treated as transferring SGK-level authorization to a project decision.

At minimum, capture:

- Project identity
- SGK version
- `project.json` schema version
- Development version
- Target release version
- Active `release.releaseType`: `distribution` for non-runtime publication, `runtime` for operating-environment deployment, or `hybrid` when the same release establishes both baselines
- Complete `release.candidateIdentity` tuple when an accepted candidate exists: candidate version and tag, full source revision, artifact name/format/SHA-256 digest/retained location, and detached candidate-record ID/location
- Complete `release.finalIdentity` when a release has been published or deployed: final tag, detached release-record ID/location, distribution location, and release timestamp
- Current top-level `distribution` baseline version, location, owner, release-record pointer, and publication timestamp when a non-runtime baseline exists, or explicit `null` values when none exists
- Production baseline version, environment, owner, and assessment time when a runtime baseline exists
- Versioning scheme, tag convention, and public-contract definition
- Lifecycle stage and framework phase
- Work status and blocking state
- Health and plan comparison
- Plan baseline, forecast, actual dates, and approved tolerance
- Evidence-based progress or `null`
- Current sprint
- Current authorized sprint or change record, or `null` when implementation is not authorized
- Material state-transition history or controlled history references
- Production state
- Repository and default branch
- Product and technical owners
- Governance authority
- Required approval gates
- Required artifacts
- Testing expectations
- Security classification
- Release state
- Accountable function assignments
- Applicable compliance and policy references
- Security baseline and review state
- Required validation records and environments
- Documentation locations
- Scoped gate identifiers and affected entities
- Controlled authoritative-artifact metadata
- Provenance and explicit authority classification for every bundled reference or derivative that could be mistaken for an authoritative artifact
- An explicit `extensions` object for project-specific additions

Keep the project-relative `$schema` reference set to `.governance/schemas/project.schema.json` and validate the file with a conforming JSON Schema Draft 2020-12 validator. Record the validator, validator version, schema version, result, timestamp, and limitations as validation evidence.

Schema conformance proves structure and canonical values only. It does not prove factual accuracy, evidence sufficiency, accountable approval, gate satisfaction, risk acceptance, policy compliance, or release authorization. Review those matters against `GOVERNANCE.md` and the applicable rules.

## Phase 5: Establish versioning

Read `.governance/rules/60-release.md` and use Semantic Versioning 2.0.0. The bundled schema 3.0.0 is the standardized SemVer profile. If an approved project decision establishes an equivalent scheme, adopt and version an alternative schema profile before recording non-SemVer identities; do not change only `versioning.scheme`.

Define the project's public contract, including applicable user-visible behavior, APIs and integrations, data and configuration formats, identity and security behavior, and supported operational commitments.

Classify version impact as:

- `MAJOR`: incompatible product, interface, data, or operational change
- `MINOR`: backward-compatible capability or deprecation
- `PATCH`: backward-compatible correction, including a compatible security correction
- `none`: no effect on a released deliverable

For a new, unshipped product, propose `0.1.0` unless the accountable product and release authorities establish another target. Do not declare `1.0.0` until the stable supported public contract is documented.

Use only these prerelease stages unless an approved project rule states otherwise:

- `-dev.N`
- `-alpha.N`
- `-beta.N`
- `-rc.N`

Use Git release tags in the form `vMAJOR.MINOR.PATCH` or the corresponding full prerelease version. Require retained integration or squash-merge commits to follow Conventional Commits 1.0.0 and reference the controlling work.

Keep development, target-release, release-candidate, distribution-baseline, and production-baseline identities distinct. Do not infer release or production status from a version number.

Use the candidate-to-final identity procedure in `.governance/rules/60-release.md`. Keep `release.candidateIdentity` and `release.finalIdentity` `null` until their required evidence exists. Under exact promotion, the immutable `-rc.N` tag and reserved record identifier establish proposed candidate identity while release state remains `planned`; the authoritative detached record is finalized only after readiness and candidate acceptance by the designated release authority. Only then may current state become `candidate` and `candidateIdentity` be populated. Candidate acceptance and final release authorization are separate decisions even when the same properly authorized human performs both. Candidate and final tags must resolve to the same source commit, and final publication must use the same stored artifact bytes and SHA-256 digest. Populate `finalIdentity` only after publication or deployment. Any source or artifact change requires `rc.N+1` and renewed validation and approval.

A version change must be associated with approved work. Every release must update:

- `project.json`
- Release evidence
- Source revision, immutable tag, and artifact identity when applicable
- Relevant user or operator documentation
- Current sprint or release record

Do not increment product versions solely because files were edited. Do not reuse, move, or replace a published version, tag, or artifact. A rollback changes the production baseline but does not erase or reuse the rolled-back version.

## Phase 6: Establish the security baseline

Review `.governance/rules/50-security.md` and record the project-specific baseline:

- Controlled NIST editions, currency check, and local appendix integrity result
- NIST CSF 2.0, SSDF 1.1, and Privacy Framework 1.0 project profile or crosswalk
- NIST SP 800-218A applicability decision and rationale
- NIST SP 800-204D applicability decision and rationale
- Data classification and sensitive data
- Authentication method
- Authorization model
- Secrets-management approach
- Dependency and supply-chain expectations
- Logging and audit requirements
- Security testing expectations
- Environment separation
- Backup and recovery needs
- Incident or vulnerability contact
- Known security exceptions and their owners

For each controlled NIST publication, record the assessor, assessment date, applicability, applicable outcomes or practices, tailored controls, evidence locations, review date, and any `not-required`, equivalent-control, exception, or residual-risk decision. `not-required` requires an accountable security/privacy decision. Do not claim compliance merely because the repository contains the reference or `project.json` validates.

Use NIST CSF 2.0 to cover Govern, Identify, Protect, Detect, Respond, and Recover; SSDF 1.1 to cover Prepare the Organization, Protect the Software, Produce Well-Secured Software, and Respond to Vulnerabilities; and the Privacy Framework to cover Identify-P, Govern-P, Control-P, Communicate-P, and Protect-P. Use existing project artifacts and evidence rather than creating duplicate framework paperwork.

If the delivered project develops, integrates, or acquires an applicable AI model or AI system, apply SP 800-218A with SSDF 1.1 and record model/system boundary, roles, model/data/weight/configuration/pipeline lineage, provenance, access and integrity protections, evaluation, misuse/adversarial risk, monitoring, and supplier responsibilities. AI-assisted coding alone does not automatically trigger the delivered-system profile.

If the project uses software components, repositories, build services, artifact systems, dependencies, or CI/CD, apply the relevant SP 800-204D practices. Record trusted-source decisions, repository and pipeline access, environment isolation or hardening, component inventory or SBOM requirement, vulnerability monitoring, input/output integrity, provenance or attestation, artifact protection, and handoff evidence.

Record proportionate threat and privacy risk analysis before architecture approval. C4 and material C3 work require a documented threat model. Personal or sensitive information requires a privacy applicability and impact-assessment decision covering purpose, minimization, inference/linkage, sharing, retention/deletion authority, individual notices or participation when applicable, third parties and AI services, mitigations, validation, residual risk, and decision authority.

Establish an approved vulnerability intake path, severity method, response expectations, disclosure and notification responsibilities, recurring component monitoring, and root-cause/improvement process. Define which security and privacy verification categories in `.governance/rules/40-testing.md` are required or not required and identify their evidence.

Any change involving identity, authorization, sensitive-data handling, major security controls, trust-boundary changes, or material attack-surface changes is `C4` unless the authorized security function determines otherwise.

Do not place credentials, tokens, personal information, or production secrets in repository files.

Identify approved AI services, development tools, external transmission boundaries, data-minimization requirements, and any prohibited data or actions. Tool access does not establish permission.

## Phase 7: Initialize canonical project state

Read `.governance/rules/05-project-state.md`. Initialize each state dimension separately:

- Lifecycle stage
- Work status
- Blocking state and blockers
- Gate states
- Health, reason, assessor, and assessment date
- Plan baseline and revision
- Forecast and actual dates
- Plan comparison and variance
- Progress and measurement basis
- Release state
- Current distribution baseline
- Production state

Create the at-a-glance project summary with:

- Project outcome
- Accountable owner
- Current distribution baseline
- Production baseline
- Active target release
- Current lifecycle stage and work status
- Health and reason
- Plan comparison
- Accepted progress or `null`
- Next milestone
- Next required gate or decision
- Active blockers
- Decisions required
- Last-updated timestamp

Do not infer state from missing data. Use `unknown`, `not-assessed`, `not-baselined`, `not-released`, or `null` as applicable. Do not use one dimension to imply another.

If an existing project-management tool uses different statuses, document an exact mapping from each local status to one canonical SGK state. Do not redesign or automate the external tool during bootstrap.

## Phase 8: Assign the change class

Classify the proposed initial work according to SGK governance.

Document:

- Selected change class
- Reason for the classification
- Required reviews
- Required tests
- Required approvals
- Required artifacts

If classification is uncertain, choose the more controlled class and flag it for owner confirmation.

## Phase 9: Use subagents for bounded review

Delegation distributes work; it does not transfer organizational accountability, decision authority, or verification obligations. The accountable human/function remains responsible, and the primary agent owns the run plan, assignments, integration, conflict resolution, verification, state accuracy, and final recommendation.

Use subagents only when their tasks can be completed independently and delegation provides material value. Read-only review is the bootstrap default. Use no more than three active subagents and one delegation level unless a recorded project decision establishes a different limit without weakening accountability, security, evidence, or supervision.

Ask whether the owner or authorized operator has established an approved AI capability and reasoning profile in project configuration or a tool adapter; this profile should be proportional to task complexity, consequence, uncertainty, and change class. Use the approved profile when available. If the available capability is insufficient, recommend a stronger approved profile or stop and escalate; do not silently downgrade the work or overstate confidence.

Every assignment charter must identify:

- charter and controlling-work IDs;
- executing agent/tool identity, role, and selected capability/reasoning profile when configurable or a reference to the approved profile;
- objective, expected output, authoritative inputs, scope, and exclusions;
- allowed files, systems, tools, data, and read/edit permissions;
- uniquely assigned files when editing is authorized;
- prohibited actions, required evidence and validation, finding/escalation expectations, stop conditions, and required handoff; and
- whether redelegation is authorized; the default is no.

Available review roles are:

1. **Product and Scope Reviewer**
   - Reviews purpose, users, outcomes, acceptance criteria, exclusions, and scope boundaries.
2. **Architecture Reviewer**
   - Reviews system boundaries, dependencies, interfaces, constraints, and architecture decisions.
3. **Security Reviewer**
   - Reviews data, identity, permissions, secrets, trust boundaries, dependencies, and security tests.
4. **QA and Testing Reviewer**
   - Reviews acceptance criteria, test levels, regression coverage, evidence, and unresolved defects.
5. **Release and Operations Reviewer**
   - Reviews versioning, release readiness, deployment assumptions, rollback, observability, and operational ownership.

Subagents must:

- Read the authoritative SGK rules before reviewing.
- Work only within their assigned scope.
- Return findings, risks, assumptions, and recommendations.
- Distinguish blocking findings from advisory findings.
- Avoid editing shared files unless explicitly assigned a unique file.
- Avoid making business or governance approvals.
- Stop once sufficient evidence supports a recommendation.
- Distinguish observations, assumptions, findings, recommendations, and approved decisions.
- Never approve product scope, architecture, policy, or outcome acceptance; accept risk or a security exception; satisfy or waive a gate; close a finding requiring another authority; accept their own work; authorize a candidate or release; or represent a recommendation as approval. No prompt, charter, function label, account, or tool access confers those decisions.
- Perform external transmission or publication, deployment execution, purchases, external communications, or account changes only when separately established organizational authority exists and the charter identifies the exact action, system, data, and scope.
- Stop and return an incomplete handoff when instructions conflict, inputs/access are missing, scope would be exceeded, concurrent edits invalidate assumptions, verification cannot finish, sensitive-data concerns arise, or a tool failure makes the result unreliable.

Concurrent assignments must not edit the same file or tightly coupled artifacts. Shared-file changes are serialized or returned as recommendations for primary-agent integration.

Each handoff must identify the charter and role; agent/tool identity and capability profile; canonical status; completed and remaining scope; inputs, files, and systems used; authorized changes; commands/tests and results; evidence; findings, risks, assumptions, limitations, conflicts, and deviations; proposed state/gate effects; required decisions and owners; and timestamp.

The primary agent must confirm charter compliance, review every delegated edit, verify evidence proportionately, reconcile duplicates and conflicts, prevent agent majority opinion from replacing authority/evidence, and present one coherent result. A subagent never satisfies a gate merely by being separate.

When subagents are unavailable or prohibited, perform applicable reviews sequentially as separately recorded functions. Sequential self-review is not independent organizational approval; any independent gate remains pending for its accountable function.

## Phase 10: Prepare the first sprint

Create the first sprint document from `docs/planning/sprints/sprint-template.md`.

Include:

- Sprint objective
- In-scope work
- Explicit exclusions
- Acceptance criteria
- Change classification
- Required artifacts
- Required tests
- Security considerations
- Review and approval gates
- Handoff expectations
- Definition of done
- Readiness decision and evidence
- Scoped specialist gates and applicability decisions
- Delegation plan and charter references, when used

The first sprint may be presented for approval, but do not mark it `ready` until material inputs and dependencies are satisfied. Do not start implementation during the bootstrap run.

## Required completion report

Return a concise initialization report containing:

- Files created
- Files updated
- Existing files preserved
- Project identity and current version
- Selected lifecycle stage and work status
- Blocking state, health, and plan comparison
- Plan baseline and current forecast
- Progress and measurement basis
- Release and production states
- Selected change class
- Security baseline summary
- NIST baseline editions, applicability/tailoring decisions, and appendix integrity result
- Threat-model and privacy-impact-assessment applicability
- AI and software-supply-chain profile applicability
- Vulnerability intake and disclosure path
- Required gates
- Subagent findings
- Open decisions and named owners
- Work-identity preflight and any missing or conflicting identity fields
- Future Considerations added
- Recommended first sprint
- Git status
- `project.json` schema version, validator identity and version, validation result, timestamp, and limitations

End with an explicit approval gate:

> Project initialization is complete. Product implementation has not started. Owner approval is required before beginning the first sprint.
