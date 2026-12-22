# Release and Versioning Rules

## Purpose and applicability

These rules establish a consistent identity, history, and authorization model for software versions, release candidates, production releases, hotfixes, rollbacks, and SGK policy versions. They apply to human contributors, AI agents, build systems, deployment systems, and project-management integrations.

A version communicates compatibility and identity. A release is a controlled decision that establishes a known distribution or production baseline, as applicable. A successful build, passing pipeline, deployable artifact, publication package, or version number does not authorize release.

## Standards basis

- Semantic versions MUST conform to [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html) unless an approved project decision establishes another scheme.
- Integration commits or squash-merge commits MUST conform to [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/) as defined by the Development Rules.
- Released source tags and artifacts MUST be immutable. When GitHub is used, immutable releases SHOULD be enabled when supported by the repository and account.

An alternative versioning scheme requires a recorded architecture and release decision. It MUST preserve unique release identity, ordering, compatibility meaning, traceability, immutability, and applicable distribution- or production-baseline reporting. The bundled schema 3.0.0 is the standardized Semantic Versioning 2.0.0 profile and therefore requires `versioning.scheme = semver`. A project using an approved alternative MUST adopt and version an alternative schema profile before recording non-SemVer identities; changing only the scheme label is not valid.

## Public contract

Semantic version impact is determined against the project's documented public contract, not only its source-code API. The public contract includes every supported element on which a user, operator, integrated system, or dependent team may reasonably rely, including as applicable:

- user-visible workflows, behavior, terminology, and accessibility behavior;
- APIs, events, files, integrations, and command-line interfaces;
- data schemas, migration expectations, and compatibility guarantees;
- configuration formats and supported environment requirements;
- authentication, authorization, and security-relevant behavior; and
- documented operational, deployment, and support commitments.

Each project MUST identify its public contract in product, architecture, interface, or operations documentation before declaring a stable `1.0.0` release.

## Semantic version format

Normal versions use `MAJOR.MINOR.PATCH`:

- `MAJOR` MUST increase when a released public contract changes incompatibly.
- `MINOR` MUST increase when backward-compatible capability is added or a supported capability is deprecated.
- `PATCH` MUST increase when a backward-compatible defect, vulnerability, or implementation problem is corrected without adding a new supported capability.

Increasing `MAJOR` resets `MINOR` and `PATCH` to zero. Increasing `MINOR` resets `PATCH` to zero. Released version numbers MUST NOT be reused.

Major version zero (`0.y.z`) denotes initial development without a stable public contract. New, unreleased projects SHOULD begin at `0.1.0` unless an accountable product and release decision establishes another target. `1.0.0` denotes the first stable supported public contract; it does not by itself authorize production use.

## Prerelease and build identity

Before final candidate freeze, work that is not an authorized normal release MUST use a prerelease identifier when represented as an artifact version:

- `-dev.N` for active development builds;
- `-alpha.N` for early internal validation;
- `-beta.N` for broader validation of substantially complete scope; and
- `-rc.N` for a frozen review attempt presented to final readiness gates.

`N` MUST be a positive, monotonically increasing integer within the target version and prerelease stage. A project MUST NOT describe a prerelease as a production release.

Under the exact candidate-promotion procedure below, a frozen final release candidate MAY carry the intended normal content version so the reviewed bytes do not require a version edit before release. In that case, the `-rc.N` identifier/tag and reserved detached-record identifier carry the proposed candidate identity during review. They do not by themselves establish canonical release state `candidate`. The artifact MUST NOT be represented, distributed, or treated as an authorized normal release before release authorization.

Build metadata MAY append immutable build identity, such as `+build.1842.sha.a1b2c3d`. Build metadata does not change Semantic Version precedence and MUST NOT be used to disguise different functional content under one released version.

Git release tags MUST use `vMAJOR.MINOR.PATCH` for normal releases and the corresponding full prerelease version for published prereleases. The `v` is part of the tag name, not part of the Semantic Version value.

## Required version states

The following values are distinct and MUST NOT be conflated:

- **SGK version:** the version of the governance kit applied to the project.
- **Schema version:** the version of the `project.json` structure.
- **Development version:** the version identity of current unreleased work.
- **Target release version:** the intended normal version approved during planning.
- **Release-candidate version:** the immutable prerelease coordination identity presented for readiness review; under exact promotion, it may identify frozen content that already carries the target normal content version. This identity is distinct from canonical release state `candidate`.
- **Distribution baseline version:** the exact non-runtime version currently published through an authorized distribution channel.
- **Production baseline version:** the exact runtime version currently authorized and operating in production.

`project.json` is the machine-readable source for these values. A project-management system may mirror them but MUST preserve their meaning and MUST NOT become a competing authority. The active release declares `release.releaseType` as `distribution` for a non-runtime publication, `runtime` for deployment to an operating environment, or `hybrid` when the same authorized release establishes both baselines.

The portable release contract uses `release.candidateIdentity` and `release.finalIdentity`. `candidateIdentity` is `null` until an accepted candidate exists; when populated it contains the release-candidate version and tag, full source revision, artifact name, format, SHA-256 digest, retained location, and detached candidate-record ID and location. `finalIdentity` is `null` until publication or deployment; when populated it contains the final tag, detached final release-record ID and location, distribution location, and release timestamp. The final identity records that release event. The top-level `distribution` and `production` objects separately retain the current baselines after the next target release is planned. The executable schema validates this structure, state-dependent presence, and the applicable baseline requirement for a released distribution, runtime, or hybrid event. Accountable review still verifies cross-field equality, external identities, and that summary baselines mirror the authoritative objects; portable JSON Schema does not supply those comparisons, repository lookups, or approval decisions.

## Selecting version impact

The sprint or authorized change record MUST identify the proposed version impact as `none`, `patch`, `minor`, or `major` and explain why.

The release authority validates the final version against the complete approved change set. When changes in one release imply different version increments, the highest required increment controls.

Change class and version impact measure different concerns:

- Change class measures governance and delivery risk.
- Version impact communicates compatibility and capability change.

A C4 security correction may be a `PATCH`; a low-risk incompatible public-contract change may still require a `MAJOR` version. Neither value determines the other.

Changes that do not affect a released deliverable, such as internal planning updates, MAY have `none` as product version impact. They remain subject to document, schema, or SGK versioning when those artifacts change.

## SGK policy versioning

SGK itself uses Semantic Versioning with these interpretations:

- `MAJOR`: changes authority, required controls, required evidence, lifecycle meaning, or adoption obligations incompatibly.
- `MINOR`: adds a backward-compatible rule, artifact, role, state, or clarified capability that adopting projects can incorporate without invalidating existing compliant evidence.
- `PATCH`: corrects wording, links, formatting, or ambiguity without changing an obligation, authority, required artifact, state meaning, or compliance outcome.

Editorial changes that could alter reasonable interpretation are not automatically `PATCH`; use the higher impact when obligations or outcomes may change.

## Commit and change traceability

Every retained integration commit or squash-merge commit MUST communicate its change type and controlling work. The commit type proposes version impact but does not authorize a release:

- `fix:` normally proposes `PATCH`;
- `feat:` normally proposes `MINOR`;
- `type!:` or a `BREAKING CHANGE:` footer proposes `MAJOR`; and
- `docs:`, `test:`, `refactor:`, `build:`, `ci:`, `chore:`, `perf:`, `security:`, and `revert:` require explicit version-impact evaluation.

Commit or pull-request metadata MUST reference the controlling sprint, requirement, decision, finding, or work-item identifier. Governance change class MUST be recorded separately from commit type.

## Release candidate requirements

Before release, identify and verify as applicable:

- target version, release-candidate version and tag, full source revision, reserved candidate-record identifier, and approved change set;
- immutable artifact name, format, retained location, and SHA-256 digest when an artifact is produced;
- acceptance criteria and required test evidence;
- QA, Security, UI/UX, Architecture, Documentation, DevOps/Release, and Operations gates;
- resolved, risk-accepted, deferred, and known findings;
- configuration, secrets, infrastructure, and environment readiness;
- migration status and backward-compatibility evidence;
- deployment procedure;
- rollback point or recovery procedure;
- monitoring, alerting, support, and responsible owner; and
- release notes and user or operator communication.

Release evidence MUST also identify the controlled NIST baseline editions and project applicability profile; applicable security, privacy, AI, and software-supply-chain requirements; unresolved or accepted gaps; and the exact evidence used for each affected gate. When applicable, include the dependency/component inventory or SBOM, source and artifact integrity evidence, build provenance or attestation, vulnerability status, privacy validation, and AI model/system lineage and evaluation evidence.

Mark a gate `not-required` only when an accountable function determines it does not apply. Absence of evidence is not approval.

Before a release becomes `candidate`, production readiness MUST show a separate scoped gate for every applicable product, QA, security/privacy, UX/accessibility, architecture, documentation, DevOps/release, operations, records, and governance function. Each gate records owner, scope, state, evidence, decision, decision date, conditions, and review or expiration date when applicable. Each scoped gate is `satisfied`, `not-required`, or properly `waived` by its accountable owner; an unresolved unacceptable finding sets the affected gate to `blocked`.

Release readiness MUST also confirm applicable legal, City policy, privacy, accessibility, records, procurement, licensing, security, and operational evidence without inventing or interpreting the controlling authority. A distribution release does not itself establish formal City policy approval or effective status.

The release candidate reviewed and approved MUST be the same source revision and artifact released. A material change after approval creates a new release candidate and requires the affected validation and approvals to be repeated.

## Candidate-to-final identity and exact promotion

Every candidate MUST have one immutable identity tuple containing the target content version, candidate identifier and tag, full source revision, artifact name, format, retained location and SHA-256 digest, and detached candidate-record identifier. All validation, gates, findings, and approval records MUST identify that tuple.

While release state remains `planned`, complete the intended final content, including final embedded content-version values, and validate the exact integrated source revision. Approved pre-adoption or project placeholders MAY remain only when they are intentionally part of the release and require no post-approval byte change. If a merge, squash, or other integration action produces a new source revision, validate that integrated revision before using it in a proposed candidate tuple.

Allocate the next monotonically increasing candidate identifier and tag `vMAJOR.MINOR.PATCH-rc.N`, and reserve a stable detached candidate-record identifier. Create the immutable candidate tag on the exact validated source revision, build the final-version distribution artifact once from that revision using only approved tracked content, and record the creation procedure, tool versions, manifest when applicable, retained location, and SHA-256 digest. This creates a proposed candidate tuple for review; release state remains `planned`. A candidate tag MUST NOT be moved, reused, or deleted to conceal a failed or superseded attempt.

Complete candidate-scoped validation and every scoped production-readiness gate against the exact target version, candidate identifier/tag, full source revision, artifact name/format/location/digest, and reserved candidate-record identifier. Prefreeze validation that could not identify the complete tuple is insufficient. Each gate MUST be `satisfied`, `not-required`, or properly `waived` by its accountable owner; an unresolved unacceptable finding keeps the affected gate `blocked`.

After readiness passes, the designated release authority MUST record candidate acceptance for that exact tuple, including authority, timestamp, evidence, findings, conditions, and authorized scope. Candidate acceptance establishes readiness; it is not final release authorization.

Only after candidate acceptance may the durable detached candidate record be finalized and made immutable. The exact source revision cannot contain its own final identifier, and the artifact cannot contain its own complete digest without changing it, so the authoritative record remains outside the bytes it identifies. A reserved identifier or mutable review package is not the authoritative record. Because this standard sequence creates the candidate tag before the artifact digest and acceptance decision exist, a separate immutable repository release/prerelease record or equivalent MUST carry the complete decision.

After the authoritative detached record exists, update `project.json` on the mutable working branch to record release state `candidate` and the complete candidate identity. That state-only commit is not part of the candidate source or artifact and MUST NOT move the candidate tag. The frozen candidate revision MAY show `planned` because the complete evidence and decision did not exist when that revision was created.

Obtain a separate final release authorization for the exact accepted candidate tuple and record release state `authorized`. Candidate acceptance and final release authorization remain separately scoped and attributable even when the same properly authorized person performs both functions.

After release authorization, create the normal tag `vMAJOR.MINOR.PATCH` on the exact commit referenced by the approved candidate tag, then verify both tag references resolve to that same full source revision. Publish, promote, or reattach the stored candidate artifact bytes without rebuilding them, and verify the published SHA-256 digest equals the approved candidate digest. The candidate and final annotated tag objects MAY record different decisions, but their source commit MUST remain identical.

After successful publication or deployment and digest verification, create and finalize the detached final release record binding both tags, full source revision, artifact digest/location, applicable baseline, authorization, timestamp, release notes, and known conditions.

Only after that detached final record exists, update current project state in a separate mutable-branch commit with `release.finalIdentity`, authorization, release state, and the applicable current distribution or production baseline pointing to the final record. A `distribution` release populates the top-level `distribution` record, a `runtime` release establishes the top-level `production` baseline, and a `hybrid` release does both. This post-release state commit is evidence about the immutable release; it is not part of the released source or artifact. A non-runtime distribution MAY remain production state `not-released`; runtime software MUST record its production baseline and operational evidence.

Any change to tracked source, distributed content, embedded version metadata, manifest, or artifact bytes invalidates the candidate. Create `rc.N+1`, a new candidate tag, artifact, digest, and candidate record, then repeat affected validation and approvals. Do not relabel a changed or rebuilt artifact as the previously approved candidate.

## Authorization and publication

- For the SGK distribution itself, the Enterprise AI Manager is the designated candidate-acceptance and final release authority. Required CISO, Legal, or other City subject-matter consultation MUST be recorded when materially applicable, but consultation does not itself authorize the candidate or release. An adopting project MUST designate its own release authority in controlled project state and does not inherit the SGK distribution's authorization.
- The SGK v1.0 consultation sequencing decision in `GOVERNANCE.md` permits that consultation to continue separately from the publication build. It does not substitute for exact-candidate acceptance or final release authorization.
- Only the designated release authority may approve the applicable distribution or production release.
- Required gates MUST be satisfied or explicitly waived by the accountable authority.
- The implementer MUST NOT infer approval from silence, schedule pressure, a version label, or successful tests.
- Record who authorized the release, when, the exact version, source revision, artifact identity, distribution or production target, and any accepted risk.
- Create the normal version tag only for the revision authorized for release.
- Publish release notes that identify included capabilities, corrections, breaking changes, migrations, known issues, and operator or user actions.
- Update `project.json`, the release record, and the project-management record to reflect the actual state.

Use the canonical release states from `05-project-state.md`: `not-planned`, `planned`, `candidate`, `authorized`, `released`, `failed`, `rolled-back`, `superseded`, and `withdrawn`. Release state MUST advance only when the corresponding evidence and authority exist.

A `released` or `superseded` release record MUST retain its complete accepted candidate identity, authorization, and final release-event identity. A `rolled-back` record MUST retain the accepted candidate identity and authorization; it retains final identity when publication or deployment completed before rollback and leaves it `null` when an authorized promotion attempt was reversed before completion. Because `failed` and `withdrawn` can occur before or after candidate acceptance or authorization, they retain all evidence actually reached and MUST NOT fabricate identities or approvals that never existed.

Once published, a released version, its source tag, and its artifacts MUST NOT be changed, replaced, or silently rebuilt. Any correction requires a new version. Mutable aliases MAY point to a current supported release only when the project documents their purpose and the immutable version remains available.

## Deployment and environment promotion

- Deploy only the authorized artifact and configuration to the intended environment.
- Promote the same verified artifact across environments when technically practical; do not rebuild functionally different artifacts under the same version.
- Verify migration and deployment results, health, monitoring, and critical workflows.
- Stop or roll back when release criteria fail or unacceptable impact appears.
- Record the environment, deployment time, outcome, production baseline, known issues, and follow-up work.

Environment names and deployment sequence do not change the product version. Environment-specific configuration MUST be traceable without changing the identity of the released artifact.

## Operations handoff

Before production release, identify the production owner, supported baseline and environment, service expectations, monitoring/logging/alerting ownership, support and incident path, backup/recovery obligations and evidence, known operational findings, maintenance ownership, release/configuration history location, and required user/operator communication.

Operations acceptance is distinct from deployment and release authorization. Release may proceed only with the applicable operations gate `satisfied` or properly `waived`. After release, `.governance/rules/70-operations.md` governs the production baseline and controlled return of defects, incidents, maintenance, and enhancements into the lifecycle.

## Hotfixes, rollback, and superseded releases

- A hotfix MUST trace to the affected production baseline and normally targets the next available `PATCH` version.
- A hotfix remains subject to its change class, security review, tests, approval, release identity, and evidence requirements.
- A rollback MUST NOT delete, move, relabel, or reuse the failed release version.
- After rollback, record the failed or rolled-back version, the restored production baseline, reason, impact, authorization, and follow-up action.
- A superseded or withdrawn version remains part of the audit history and MUST be distinguishable from the active production baseline.

## Multiple components and schemas

Independently deployable components MAY have independent Semantic Versions when their ownership, public contracts, release records, and production baselines are explicit. A repository-wide version MUST NOT imply that every component changed unless the project intentionally uses synchronized versioning.

API versions, database schema versions, message schema versions, and document schema versions MAY differ from the product release version. Their compatibility and migrations MUST be documented and traceable to the release that introduced them.

## CI/CD boundary

- Continuous integration verifies project-defined checks for a proposed revision and produces review evidence.
- Pipeline actors and services MUST use attributable identities, strong authentication, least privilege, protected secrets, and risk-proportionate isolation and monitoring.
- Material source, dependency, build, test, and artifact inputs and outputs MUST be integrity-checked at their handoffs; the release record MUST retain relevant provenance and verification evidence.
- When required by the project baseline, contract, or risk decision, retain a component inventory or SBOM and signed or otherwise integrity-protected build attestations. These records support but do not replace review, vulnerability management, testing, gates, or release authority.
- Continuous delivery may prepare an identified, immutable release candidate for an approved environment.
- Continuous deployment may be used only when the project's approved release model explicitly authorizes it and preserves required gates, rollback, monitoring, version identity, and audit records.
- Pipeline success does not satisfy a missing governance approval and MUST NOT convert a blocked release into an authorized release.
- Automated evaluation or enforcement of governance gates is not part of SGK v1.0.

## Emergency changes

Emergency work may use an expedited path authorized for the risk, but it MUST retain minimum security, testing, approval, version identity, rollback, and traceability. Complete the required post-release review and documentation after service is stabilized.
