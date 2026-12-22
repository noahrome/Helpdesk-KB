# Contributing Under SGK

This repository is both the SGK distribution and a starting point for governed software projects. The repository root is the governance root.

## Starting a governed project

1. Create a new repository from this repository, or clone it when the clone will become the project repository.
2. Preserve `README.md`, `GOVERNANCE.md`, `project.json`, `.governance/`, and `docs/planning/`.
3. Update project identity, lifecycle, authorities, gates, artifacts, release event, distribution baseline, and production state in `project.json` while preserving its Constitution and schema references.
4. Validate `project.json` against `.governance/schemas/project.schema.json` and record the validator, validator version, schema version, result, timestamp, and limitations.
5. Add the approved product, architecture, roadmap, and sprint artifacts required for the work.
6. Establish the designated primary-branch and reviewed-integration policy. Configure mechanical branch protection and project-appropriate CI checks when supported and approved; otherwise record the platform limitation without treating it as permission to bypass review.
7. Reset inherited SGK release, distribution, and production state, and do not treat SGK state or schema conformance as authorization for the adopting project's release.

Reset inherited SGK-development-specific authorized work, history, gates, authorities, evidence, release, distribution, and production values. Retain only records that are factually applicable and authorized for the adopting project.

## Change workflow

1. Read the governing artifacts and active sprint or change record.
2. Confirm lifecycle stage, work status, blocking state, health, plan comparison, current gates, and target release in `project.json`.
3. Report the work-identity preflight: actor/function, authorized work and readiness, version/release identities, source branch or revision, permitted/prohibited actions, and next decision owner.
4. Classify the change as C1, C2, C3, or C4.
5. Create a focused branch from the current primary branch.
6. Identify the target release and proposed version impact: `none`, `patch`, `minor`, or `major`.
7. Implement only authorized scope and add required tests and documentation.
8. Use only approved tools, services, dependencies, and data; retain required AI-use, generated-source, licensing, attribution, and provenance evidence.
9. Run applicable validation and record the results, including schema conformance whenever `project.json` changes.
10. Update factual project state and identify proposed transitions requiring another authority.
11. Open a pull request using the repository template, or use an equivalent reviewed change or approved C1 expedited path only when it meets the criteria in `GOVERNANCE.md`.
12. Resolve findings and obtain the approvals required by the change class.
13. Merge the reviewed revision only after required checks pass or are formally waived.

## Delegated and AI-assisted work

- Delegation does not transfer accountability or approval authority.
- Use a bounded charter for every delegated assignment; read-only is the bootstrap default.
- Do not allow concurrent agents to edit the same file or tightly coupled artifacts. The primary agent integrates shared-file changes.
- Use the standard limit of three active subagents and one delegation level unless an approved project decision establishes otherwise.
- Preserve the agent/tool identity, authorized scope/access, commands and tests, handoff, findings, provenance, limitations, and primary-agent verification.
- A delegated reviewer supplies evidence but never automatically satisfies an independent gate.
- External transmission or publication, deployment execution, purchases, communications, and account changes require separately established organizational authority and a charter identifying the exact action, system, data, and scope.
- If subagents are unavailable, perform and record the applicable functions sequentially; do not represent self-review as independent approval.

## Commit and version policy

- Each integration commit retained on the primary branch, including a squash-merge commit, must follow Conventional Commits 1.0.0: `type(optional-scope): description`.
- Use `fix:` for backward-compatible corrections, `feat:` for backward-compatible capabilities, and `!` or a `BREAKING CHANGE:` footer for incompatible public-contract changes.
- Other permitted types are `docs`, `test`, `refactor`, `build`, `ci`, `chore`, `perf`, `security`, and `revert`.
- Reference the controlling work identifier in the pull request and commit body or footer, for example `Refs: SGK-123`.
- Record change class separately, for example `Change-Class: C3`; a commit type is not a risk classification.
- Use Semantic Versioning 2.0.0 for deliverables unless an approved decision records an equivalent scheme. The bundled schema 3.0.0 is the SemVer profile; an equivalent scheme requires an approved, versioned alternative schema profile before non-SemVer identities are recorded.
- Use Git tags in the form `vMAJOR.MINOR.PATCH` or the corresponding full prerelease version.
- Never move, reuse, or silently replace a published version tag or released artifact.
- See `.governance/rules/60-release.md` for the authoritative version-selection and release rules.

## Branch and pull-request policy

- `main` is the primary branch for this distribution.
- Governance changes and C2-C4 implementation changes require a pull request or equivalent reviewed change meeting the evidence and pre-integration review criteria in `GOVERNANCE.md`.
- C1 changes may use an approved expedited path only when the path and exact use are authorized, remain C1, preserve required evidence and attributable history, and receive review no later than before release.
- Unauthorized direct integration to the designated primary branch is prohibited whether or not mechanical branch protection is enabled. Direct integration requires an approved C1 expedited path or explicitly authorized emergency procedure covering that exact action.
- Material changes after approval require renewed review.
- Merge strategy is project-specific, but history must preserve the approved change and its evidence.

## CI/CD expectations

SGK does not provide a universal CI/CD workflow. Adopting projects must define checks and delivery controls appropriate to their stack and risk. A passing pipeline does not authorize a distribution or production release, and automated governance-gate enforcement remains outside SGK v1.0.

## Shared project-state updates

`project.json` is shared governed state. Concurrent contributors and agents must not overwrite one another's updates or use unreviewed last-write-wins resolution. The designated project-state owner or primary agent must reconcile proposed changes, preserve material transition history, validate the result against the referenced schema, and integrate it through the reviewed repository workflow.

Project-specific extensions belong under `extensions`. They must not redefine canonical SGK fields or create a competing source of authority.

## Pull-request evidence

A pull request must identify:

- the controlling sprint, requirement, decision, or finding;
- change class and authorized scope;
- target release and proposed version impact;
- lifecycle, work, blocking, health, plan, gate, release, or production state affected by the change;
- baseline, forecast, milestone, blocker, or dependency effects;
- summary of changes;
- tests and other validation performed;
- `project.json` schema version and validator evidence when that file changed;
- security, architecture, UX, documentation, release, and operational effects;
- findings, deviations, and accepted risk; and
- remaining gates or approvals.
