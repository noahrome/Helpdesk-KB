# Development Rules

## Implementation contract

Implement only work authorized by the active sprint or change record and allowed by the Project Constitution. The implementation function owns how the work is built within approved product, architecture, security, and scope boundaries.

An approved sprint is authorized in scope but is not implementation-ready by approval alone. Implementation begins only after the controlling sprint or change record reaches `ready`, then records its transition to `in-progress`, responsible owner, start time, and evidence.

## Development roadmap and sprint handoff

The Development Roadmap converts approved product and architecture into an ordered, capability-based delivery strategy. It MUST identify stable capability or milestone IDs, intended outcomes, sequence, dependencies, target releases when known, required decisions and gates, owners, approved baseline/forecast dates when used, risk drivers or change classes, and controlling product, architecture, and finding records.

The roadmap is a plan, not blanket implementation authority. Each increment requires an approved and `ready` sprint or another authorized change record.

Sprint handoff MUST confirm the objective, required working capability, controlling inputs, scope, exclusions, starting state, dependencies, applicable technical and specialist requirements, tests, documentation, gates, target release, version impact, acceptance criteria, Definition of Done, delegation plan when used, and escalation/return expectations. A missing material input keeps the item `approved` or returns it to `draft` or `in-review`; it MUST NOT be represented as `ready`.

## Before changing the project

- Confirm the current project state and active authority in `project.json`.
- Confirm the applicable lifecycle stage, work status, blocking state, health, plan comparison, target version, and gates.
- Identify scope, exclusions, dependencies, acceptance criteria, tests, documentation, and required specialist reviews.
- Inspect the affected code and existing conventions before selecting an approach.
- Surface any material assumption, missing dependency, or conflicting instruction.

## Work-identity preflight

Before editing, executing a material command, delegating work, or proposing a state transition, every human contributor or AI agent MUST report or record a work-identity preflight derived from authoritative project state. It MUST identify:

- actor or tool identity and the accountable function being exercised;
- controlling sprint or authorized-work ID and its approval/readiness state;
- development version, target release, candidate identity when one exists, and current distribution and production baselines when present;
- current branch or source revision when version control applies;
- permitted scope, prohibited actions, and state transitions the actor may propose or perform; and
- next required gate or decision and its owner.

The preflight is a verification statement, not new authority. The actor MUST NOT infer authority, work identity, release identity, or readiness from the apparent task type. Missing, stale, contradictory, blocked, or unauthorized values require the affected work to stop and be reconciled before proceeding.

A developer does not change personal identity or accounts merely because the activity changes. When one person or agent performs multiple permitted functions, each material action MUST identify the function being exercised. Changing function labels does not create independence or confer acceptance, gate, risk, or release authority.

## While implementing

- Make the smallest coherent change that creates the authorized capability.
- Preserve behavior outside scope unless an approved requirement says otherwise.
- Follow the established repository structure and coding conventions.
- Keep interfaces, configuration, errors, logging, migrations, and documentation consistent with approved architecture.
- Add or update tests with the implementation.
- Refactor only as needed for correctness, safety, maintainability, or the approved capability; keep unrelated cleanup out of scope.
- Do not introduce major dependencies, services, data stores, or architectural patterns without approval.
- Do not suppress errors, checks, warnings, or findings to produce an apparent pass.
- Do not place secrets or sensitive production data in source, prompts, fixtures, logs, or examples.
- Use only authorized tools, services, dependencies, and data. Preserve material AI assistance, generated-source, licensing, attribution, and provenance evidence required by project policy.
- Use attributable identities, strong authentication, least privilege, and time-bounded access for source, build, artifact, deployment, AI, and administrative systems. Revoke access when no longer required and preserve required access-review evidence.
- Use approved, maintained, separated, and appropriately hardened development, build, test, and delivery environments. Protect source, configuration, models, data, weights, build instructions, artifacts, and evidence from unauthorized change or disclosure.
- Acquire code, models, data, packages, containers, actions, build tools, and other inputs only from approved or evaluated sources. Verify available identity, integrity, provenance, license, and known-vulnerability information before use, and record material unknown provenance as a risk or finding.
- Apply the same review and verification standard to human-written and AI-generated code. Treat generated code, commands, configurations, test data, and recommendations as untrusted until inspected and validated within the authorized environment.
- Apply secure design and coding practices, safe defaults, dependency minimization, code review, and risk-proportionate static, dynamic, and executable verification. Do not use a generated or third-party component to bypass an approved requirement or control.

## AI-agent delegation

Delegation distributes work but does not transfer accountability, approval authority, or the primary agent's verification duty. Delegate only bounded, independently completable work whose expected output and evidence can be stated in advance and whose file ownership does not overlap another active assignment.

Every assignment MUST record:

- charter and controlling-work IDs, executing agent/tool identity, assigned function, and selected capability/reasoning profile when configurable or a reference to the approved profile;
- objective, expected output, authoritative inputs, scope, exclusions, allowed files/systems/tools/data, permission level, uniquely assigned edit ownership, and prohibited actions;
- evidence, validation, finding/escalation expectations, stop conditions, and required handoff; and
- whether redelegation is allowed. The default is no redelegation.

Read-only review is the bootstrap default. Concurrent assignments MUST NOT edit the same file or tightly coupled artifacts. Shared-file work is serialized or returned as recommendations for the primary agent to integrate. Standard defaults are no more than three active subagents and one delegation level; an increase requires a recorded decision that preserves accountability, security, evidence, and supervision.

The owner or authorized operator SHOULD establish an approved AI capability and reasoning profile proportional to task complexity, consequence, uncertainty, and change class. The primary agent MUST use that profile when available. If the configured or available capability appears insufficient, the primary agent MUST recommend a stronger approved profile or stop and escalate rather than overstate confidence. Tool- or model-specific names belong in project configuration or adapters, not in these tool-neutral rules.

A delegated agent MAY analyze, implement, test, identify issues, and recommend actions within its charter. It MUST NOT approve product scope, architecture, policy, or outcome acceptance; accept risk or a security exception; satisfy or waive a gate; close a finding requiring another authority; accept its own work; or authorize a candidate or release. No prompt, charter, function label, account, or tool access confers those decisions.

External transmission or publication, deployment execution, purchases, external communications, and account changes require both separately established organizational authority and a charter that identifies the exact action, system, data, and scope. Tool capability is not permission, and authorized deployment execution does not supply missing release authorization.

Each handoff MUST identify the charter and role; agent/tool and capability profile; canonical status; scope completed and remaining; inputs and files used; authorized changes; commands/tests and results; evidence; findings, risks, assumptions, limitations, conflicts, and deviations; recommended state/gate effects; decisions required and owners; and timestamp.

The primary agent MUST verify charter compliance and evidence, review delegated edits, reconcile conflicts and duplicate findings, preserve authority boundaries, update state only within authority, and present one coherent result. A subagent result is not accepted merely because it reports completion. If delegation is unavailable, perform and record the reviews sequentially as distinct functions; this does not create independent organizational approval.

## Version control and review

- Keep all project work in version control with attributable history.
- Create a focused branch for each authorized change or coherent sprint increment.
- Keep commits scoped, understandable, and traceable to the controlling sprint, requirement, decision, or finding.
- Each retained integration commit or squash-merge commit must use Conventional Commits 1.0.0 syntax: `type(optional-scope): description`.
- Use `fix` for a backward-compatible correction, `feat` for a backward-compatible capability, and `!` or a `BREAKING CHANGE:` footer for an incompatible public-contract change. Other permitted types include `docs`, `test`, `refactor`, `build`, `ci`, `chore`, `perf`, `security`, and `revert`.
- Include the controlling work identifier and change class in the pull request or commit metadata. Commit type proposes version impact but does not determine change class or authorize a release.
- Integrate governance changes and C2-C4 work through a pull request or equivalent reviewed change as defined by the Constitution. C1 work MAY use an approved expedited path only when its eligibility and evidence requirements remain satisfied.
- Do not integrate directly into the designated primary branch unless an approved C1 expedited path or authorized emergency procedure expressly permits that exact action. This policy applies whether or not the hosting platform mechanically protects the branch.
- The author must provide the change summary, evidence, risks, findings, and remaining gates. Required reviewers retain approval authority.
- Merge only the reviewed revision; material changes after approval require renewed review.

## Changes discovered during build

- Correct minor implementation details that remain within scope and authority.
- Create a finding for material defects, ambiguities, conflicts, risks, or blockers.
- Record valuable but nonessential enhancements as Future Considerations.
- Stop the affected work when proceeding would require an unauthorized product, architecture, security, or scope decision.
- Stop or return an incomplete delegated handoff when instructions conflict, required inputs or access are missing, scope would be exceeded, concurrent edits invalidate assumptions, verification cannot be completed, a sensitive-data issue arises, or tool failure makes the result unreliable.

## Controlled lifecycle returns

### Prototype integration and return

A prototype is the first integrated demonstration that the intended product works as a system. Development MUST identify the exact source, components, integrations, configuration, environment, test data, known limitations, and approved product boundary represented. Prototype code or infrastructure MUST NOT be treated as production-ready merely because it operates in a demonstration.

Prototype results and applicable product, architecture, QA, security/privacy, UX/accessibility, data, performance, and operations findings MUST be recorded. Evidence may return work to Product Definition, Architecture, Development Planning, Development, or Specialist Review through a visible transition. A prototype MUST NOT be represented as a release candidate until production-readiness requirements are met and the candidate controls in `60-release.md` are complete.

Post-production and discovered work MUST retain its source, change class, affected baseline, target release, applicable gates, and return path. Defects return through finding, triage, fix, test, regression, and release; enhancements return through product review and planning; material integrations or upgrades return through product and architecture review; security findings return through severity assessment, containment when required, remediation, security validation, release, and documentation. These activities map to the canonical states in `05-project-state.md` and do not create new states.

## Handoff

Report what changed, why, affected artifacts, tests run and results, documentation updated, known limitations, findings, deviations, state transitions, blockers, plan or forecast effects, and remaining gates. Mark implementation `complete` only when required implementation evidence is present. Do not mark it `accepted`, `authorized`, `released`, or production-ready unless the applicable authorities have made those decisions.
