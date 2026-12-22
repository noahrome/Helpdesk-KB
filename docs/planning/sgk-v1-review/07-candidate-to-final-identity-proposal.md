# Finding 12 — Candidate-to-Final Identity Procedure

## Document control

- **Status:** Incorporated and owner-closed
- **Finding:** `FINDING-SGK-012`
- **Recommended disposition:** NOW
- **Decision owner:** SGK owner acting as governance authority; release execution also requires the designated release authority
- **Prepared:** 2026-09-08T14:10:10-06:00
- **Approved for incorporation by:** SGK owner (approval authority)
- **Approval recorded:** 2026-09-08T14:40:50-06:00
- **Approved revision note:** All seven proposed decisions approved with the required development-layer work-identity preflight.
- **Owner closeout recorded:** 2026-09-08T17:16:15-06:00
- **Purpose:** Define an exact, auditable relationship among the SGK content version, development version, release-candidate identifier, Git tags, source revision, distribution artifact, artifact digest, approval record, and post-release project state.
- **Scope:** SGK v1.0 candidate preparation and promotion. The rule is tool-neutral; Git and GitHub are the current SGK implementation.
- **Execution boundary:** Procedure approval and incorporation do not authorize a pull request or merge, candidate or tag creation, artifact build or publication, final release, or formal City policy adoption.

## Problem to resolve

SGK requires the approved release candidate to be the same source revision and artifact that is finally released. However, changing embedded content from `1.0.0-rc.1` to `1.0.0`, inserting the final commit hash into the commit that is being hashed, or inserting an artifact digest into the artifact being digested necessarily changes identity.

A valid procedure therefore needs two layers:

1. an immutable content and artifact layer that is reviewed once and promoted without change; and
2. a detached release-record layer that binds the candidate and final decisions to the immutable content.

## Proposed identity model

| Identity | Meaning | Proposed SGK v1.0 value or form |
|---|---|---|
| Target/content version | Version displayed by the frozen content and final distribution | `1.0.0` |
| Development version | Mutable work before candidate freeze | `1.0.0-dev.N` |
| Candidate identifier | Prerelease coordination identity; it does not rewrite frozen content | `1.0.0-rc.N` |
| Candidate tag | Immutable Git reference to the frozen source revision | `v1.0.0-rc.N` |
| Final tag | Immutable Git reference to the exact same source revision after authorization | `v1.0.0` |
| Source revision | Full Git commit identifier referenced by both tags | Full commit hash |
| Distribution artifact | Final-version payload built once from the frozen source | `SGK-1.0.0.zip` or an equivalently identified immutable package |
| Artifact digest | Cryptographic identity used for candidate review and final publication | `sha256:<digest>` |
| Candidate record | Separate immutable record finalized after candidate acceptance and binding the candidate tag, commit, artifact, digest, evidence, and decision | `REL-SGK-1.0.0-RC.N` |
| Final release record | Detached record binding final tag to the same commit and digest | `REL-SGK-1.0.0` |
| Post-release state record | Mutable-branch update reporting what was released | Separate state-only commit after release |

The content version and candidate identifier answer different questions. `1.0.0` identifies the bytes being considered for final release. `1.0.0-rc.N` identifies the review attempt and its evidence. Candidate status MUST be visible in the candidate tag, candidate record, and release interface; the artifact MUST NOT be represented as an authorized final release before the release decision.

## Development-layer work-identity preflight

AI systems MUST NOT infer identity or authority from the apparent type of work. Before a human developer or AI agent edits files, executes a material command, delegates work, or proposes a state transition, it MUST read the controlled artifacts and report:

- actor or tool identity and accountable function;
- controlling sprint or authorized-work ID and approval/readiness state;
- development version, target release, candidate identity when present, and current distribution and production baselines when present;
- branch or current source revision;
- permitted scope, prohibited actions, and state transitions the actor may propose or perform; and
- next required gate or decision and its owner.

The preflight is a verification statement derived from `project.json`, the controlling sprint or change record, and applicable rules. It does not create authority. Missing, stale, contradictory, blocked, or unauthorized values stop the affected work until reconciled.

A developer does not shift personal identity for each activity. If one person or agent performs multiple permitted functions, each material action identifies the function being exercised. Changing the function label does not create independent review or confer acceptance, gate, risk, or release authority.

### Effect on the existing prerelease rule

The current release rule requires unreleased artifacts to use a prerelease identifier. The approved procedure adds a narrow build-once promotion rule: development, alpha, and beta artifacts continue to carry prerelease versions, but a frozen final release candidate MAY carry the intended normal content version when all candidate status is carried by the immutable `-rc.N` tag and detached record and the artifact cannot be represented or distributed as final before authorization. This clarification is necessary to promote exactly the reviewed bytes; it is not permission to omit candidate identity.

## Proposed procedure

### 1. Prepare the frozen content

Complete all approved content and finalization changes before proposed-candidate assembly. The finalization revision MUST:

- contain the intended final SGK content version, such as `1.0.0`, wherever that version is part of the distributed content;
- contain no unresolved placeholder that would require changing the candidate bytes after approval, except approved City pre-adoption placeholders that are intentionally part of the release;
- identify the target release without claiming it is already authorized or released;
- pass the pre-freeze source/content validation and review applicable before the proposed tuple exists; and
- contain only tracked, approved distribution content.

If integration creates a different merge or squash commit, that integrated commit becomes the proposed candidate source only after validation is rerun against it.

### 2. Assemble the proposed candidate identity

While release state remains `planned`, allocate the next monotonically increasing candidate identifier and immutable candidate tag, such as `v1.0.0-rc.1`, and reserve a stable detached candidate-record identifier. Create the candidate tag on the exact validated source revision and record the full commit identifier. The tag freezes the proposed source identity; it does not by itself establish release state `candidate`. A candidate tag MUST NOT be moved, reused, or deleted to conceal a failed or superseded attempt.

### 3. Build the distribution artifact once

Create the final-version distribution artifact once from the tagged source revision. For SGK v1.0, the artifact payload MUST be generated only from the approved tracked repository tree and MUST exclude `.git`, local files, credentials, caches, staging directories, unrelated untracked content, and the provenance-only Word derivative and historical formatting scripts identified in `docs/reference/framework-source-provenance.md`.

Record:

- artifact name and format;
- exact source revision and candidate tag;
- creation procedure and tool versions;
- file manifest when the artifact is not a direct repository snapshot;
- SHA-256 digest; and
- creation timestamp and responsible function.

The artifact name MAY use the target content version because candidate status is carried by the candidate tag and reserved candidate-record identity. The artifact MUST remain clearly marked as unapproved while under candidate review. At this point the tuple is proposed and release state remains `planned`.

### 4. Validate the exact proposed tuple and decide readiness

Complete candidate-scoped validation against the exact target version, candidate identifier and tag, full source revision, artifact name, format, retained location and SHA-256 digest, and reserved candidate-record identifier. Prefreeze evidence that cannot identify that complete tuple is insufficient.

Every scoped readiness gate MUST be recorded as `satisfied`, `not-required`, or properly `waived` by its accountable owner. An unresolved unacceptable finding keeps the affected gate `blocked` and prevents candidate acceptance. When readiness requirements have been met, the designated release authority records candidate acceptance for the exact tuple, including authority, timestamp, evidence, findings, conditions, and authorized scope. Candidate acceptance is not final release authorization.

### 5. Finalize the detached candidate record

Only after candidate acceptance, finalize `REL-SGK-1.0.0-RC.N` outside the bytes whose identity it records. Because the standard sequence creates the immutable candidate tag before the artifact digest and acceptance decision exist, the tag and the decision-bearing candidate record are separate immutable objects. The candidate record MAY be a GitHub prerelease record or another controlled record, provided it is durable and resolvable from the repository. A reserved identifier or mutable review package is not the authoritative record.

The candidate record MUST bind:

- content version, candidate identifier, and candidate tag;
- exact full source revision;
- artifact name, format, SHA-256 digest, and retained location;
- validation and gate evidence;
- known findings, exceptions, and conditions;
- candidate decision, authority, and timestamp; and
- superseding candidate when applicable.

An exact commit identifier cannot be truthfully embedded in the commit that determines that identifier, and a full artifact digest cannot be embedded in the artifact being digested. Detached records are therefore REQUIRED for those self-referential values.

### 6. Record current candidate state separately

After the immutable candidate record exists, update `project.json` on the mutable working branch to record the complete candidate identity and release state `candidate`. This state-only commit MUST NOT move the candidate tag or become part of the candidate artifact.

The frozen candidate revision may show the immediately preceding `planned` state because candidate identity did not exist when that revision was created. The detached candidate record and later mutable state record are authoritative for the transition. This is a deliberate non-self-referential design, not missing evidence.

### 7. Authorize the exact accepted candidate

Obtain a separate final release authorization for the exact accepted candidate tuple. The authorization MUST identify the candidate tag, full source revision, artifact digest, and candidate record. Candidate acceptance and final release authorization remain separately scoped and attributable even when the same properly authorized person performs both functions. Approval of content does not substitute for release authorization.

### 8. Promote without changing source or bytes

After release authorization:

- create immutable final tag `v1.0.0` pointing to the exact commit referenced by `v1.0.0-rc.N`;
- publish, promote, or reattach the previously stored artifact bytes without rebuilding them;
- verify the published SHA-256 digest equals the candidate digest;
- create final release record `REL-SGK-1.0.0` binding both tags, the source revision, artifact digest, authorization, timestamp, release notes, and known conditions; and
- preserve the candidate record and tag as history.

The candidate and final annotated tag objects may differ because they record different decisions, but both tag references MUST resolve to the same source commit.

### 9. Update post-release state

After publication, create a separate state-only commit on the mutable primary branch. It MUST record the actual release state, authorization, `release.finalIdentity`, exact source revision, artifact digest, publication or deployment location, and state-transition evidence. It MUST also update the top-level current `distribution` or `production` baseline, as applicable, with the final detached release-record pointer. It MUST state that this later state commit is not part of the immutable `v1.0.0` source or artifact. A non-runtime distribution may remain production state `not-released`.

### 10. Invalidate on any change

Any change to tracked source, distributed content, embedded version metadata, manifest, or artifact bytes after candidate creation invalidates that candidate. Create `rc.N+1`, a new candidate tag, new artifact and digest, new candidate record, and rerun affected validation and approvals. Do not move tags, overwrite artifacts, reuse versions, or describe a rebuild as the previously approved artifact.

## Authority boundaries

- The SGK owner may approve this governance procedure and SGK content within the recorded authority.
- Only the designated release authority may authorize candidate promotion and final publication.
- Required specialist gate owners retain their gate authority.
- Formal City policy adoption remains a separate decision and is not created by an SGK distribution release.
- An AI agent or CI/CD system may prepare evidence within authorization but MUST NOT supply missing human or organizational approval.

## Approved implementation map

1. Add the identity-layer, detached-record, build-once, promotion, invalidation, and post-release-state requirements to `.governance/rules/60-release.md`.
2. Add the work-identity preflight and non-self-referential transition rule to `.governance/rules/05-project-state.md` without changing canonical states.
3. Add the work-identity preflight to `GOVERNANCE.md`, `00-governance.md`, `30-development.md`, the README, bootstrap prompt, contributing workflow, and pull-request evidence.
4. Update the final incorporation and release checklist to use this exact sequence.
5. Update `project.json` to record the approved procedure decision and resolved finding; do not populate candidate identity fields until an actual candidate exists.
6. Rerun schema, link, terminology, state, and cross-document validation.

Finding 12 did not initially require a schema change. The later Final Independent Audit identified the portable release-identity contract as separate `FINDING-SGK-014`; its approved remediation is recorded independently. Automated enforcement remains `FC-001 — FUTURE`.

## Alternatives not recommended

- **Edit `-rc.N` to the normal version after approval:** changes the reviewed source and artifact.
- **Release an artifact that still identifies itself as `-rc.N` under a normal version tag:** creates contradictory Semantic Version identity.
- **Rebuild from the same source after approval:** produces an unreviewed artifact unless byte identity is independently proven; SGK should promote the stored candidate bytes instead.
- **Embed a commit hash or complete artifact digest inside the object being identified:** creates an impossible self-reference.
- **Skip post-release project-state updates:** leaves the current-state record false or stale.

## Owner decisions

The owner approved:

1. Approve the two-layer model: immutable content/artifact plus detached release records.
2. Approve freezing the intended final content version before candidate review while carrying candidate status in `-rc.N` tags and records.
3. Approve candidate and final tags pointing to the same source commit.
4. Approve build-once promotion using the same stored artifact bytes and SHA-256 digest.
5. Approve the separate mutable `project.json` candidate and post-release state commits.
6. Approve invalidation and `rc.N+1` whenever source or artifact identity changes.
7. Approve the implementation map and retain all release, specialist, and City-adoption authority boundaries.

## Owner decision and incorporation record

The owner approved all seven decisions and the development-layer work-identity preflight on 2026-09-08T14:40:50-06:00.

- **Implemented in:** `GOVERNANCE.md`, `README.md`, `00-governance.md`, `05-project-state.md`, `30-development.md`, `60-release.md`, the bootstrap prompt, `CONTRIBUTING.md`, the pull-request template, `project.json`, and the finalization review records.
- **Implemented version:** `1.0.0-dev.5`
- **Boundary retained:** No candidate, tag, distribution artifact, pull request, merge, publication, release, workflow, or automated enforcement was created.
- **Finding state:** `closed` by owner disposition on 2026-09-08T17:16:15-06:00.

## Subsequent audit boundary

The [Final Independent Audit](08-final-sgk-audit.md) identified new cross-document findings after this closeout. Those findings do not reopen `FINDING-SGK-012`; they are separately numbered and require their own owner dispositions before final SGK approval or release.

The owner approved Findings 13–20 for remediation on 2026-09-09. `FINDING-SGK-013` corrected the implementation sequence above so candidate-scoped validation, readiness decisions, candidate acceptance, and the finalized detached decision record all precede the mutable transition to release state `candidate`. This correction preserves Finding 12's approved build-once identity model while removing the later-discovered ordering ambiguity.
