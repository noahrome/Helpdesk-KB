# SGK v1.0 Final Incorporation and Release Checklist

**Current publication increment:** See [SGK publication closeout](12-publication-closeout.md). The owner's September 11 direction authorizes the publication build and moves CISO/Legal consultation to separate follow-up. Historical stop boundaries below describe their original decisions; they do not cancel that later bounded authorization. Exact-candidate acceptance and final release authorization remain separately required.

## Document control

- **Status:** Findings 1–20 closed — Stage 7 execution complete; state-only closeout record authorized for separate review
- **Purpose:** Preserve the completed SGK review and closeout record and define the separately controlled integration and release stages that remain.
- **Current authorization:** `DEC-SGK-V1-STAGE-7-STATE-CLOSEOUT` authorizes only the two-file target-state record described below and its transport from merged revision `c557f30ac96d7c5c0b2e4ada755bbfa9dac6079f` through a state-only branch and pull request. The GitHub pull-request record governs the transient review and merge decision for that transport.
- **Not yet authorized:** Beginning Stage 8; editing the authoritative Word framework; creating a candidate or tag; building or publishing a distribution artifact; releasing SGK v1.0; formal City adoption; training/onboarding; BuildTracker work; or workflows, dashboards, and automated enforcement.

The state-only authorization does not itself authorize its pull request to merge. Any such merge requires separate exact-head owner approval recorded in the GitHub pull-request record; that transient transport decision does not create another recursive project-state change.

## Approval package

The owner reviewed:

1. `01-ai-agent-delegation-proposal.md`
2. `02-city-policy-readiness-proposal.md`
3. `03-lifecycle-operating-controls-proposal.md`
4. `04-project-state-data-contract-proposal.md`
5. `05-cross-document-readiness-audit.md`
6. this incorporation and release checklist
7. `07-candidate-to-final-identity-proposal.md`
8. `08-final-sgk-audit.md`
9. `09-final-audit-remediation.md`

The review method allowed the owner to:

- approve as written;
- approve with identified changes;
- defer a specific item to FUTURE; or
- decline a specific item with a recorded reason.

Approval of one proposal does not silently approve another.

## Stage 1 — Record final decisions

- [x] Record owner disposition for Sections 1–5 and Findings 1–11.
- [x] Record owner verification, approval, and administrative closure of Findings 1–11.
- [x] Resolve conflicts among approved proposals for Findings 1–11; Finding 12 remains a separate open decision.
- [x] Record the SGK owner as content approval authority and approve controlled placeholders for other formal City policy-administration values.
- [x] Confirm that an SGK distribution release with placeholders does not constitute formal City policy adoption or effective status.
- [x] Approve stable controlled-record identifiers and access instructions for the authoritative SDLC framework and transfer/approval evidence for pre-adoption distribution.
- [x] Approve `.governance/rules/70-operations.md` for v1.0.
- [x] Record `FC-007 — Executable project.json Schema and Validation` as NOW, implemented, and accepted; retain FC-001 automated enforcement as FUTURE.
- [x] Approve the exact candidate-to-final identity procedure and development-layer work-identity preflight in `07-candidate-to-final-identity-proposal.md`.
- [x] Authorize a bounded repository commit and push to the existing review branch; keep Word-framework editing, pull-request creation/merge, and release as separate later decisions.

## Stage 2 — Establish the controlled finalization change

Perform only after the owner authorizes incorporation.

- [x] Use the approved `codex/sgk-v1-review-package` branch before editing authoritative SGK files.
- [x] Record the branch and review package as the current authorized work.
- [x] Record the approved proposal revisions, approver function, approval timestamp, and authorized stages.
- [x] Reconfirm the repository state and preserve unrelated user changes.
- [x] Limit the authorized commit and push to the exact SGK review files on the existing review branch; do not open or merge a pull request, tag, publish, or release.

## Stage 3 — Incorporate approved policy changes

After explicit authorization, update only the documents affected by approved decisions.

### Constitution and entry guidance

- [x] Add policy-administration, applicability, conformance, external-obligation, delegation-accountability, and records clauses to `GOVERNANCE.md`.
- [x] Update `README.md` with City adoption, full lifecycle, current version, and approved read order.
- [x] Define normative requirement words using BCP 14.

### Rule files

- [x] Correct authority and cross-domain conflict language in `00-governance.md`.
- [x] Add vendor, data, procurement, portability, and external-obligation decisions to `10-architecture.md`.
- [x] Add Idea, Discovery, Product Concept, Product Definition, accessibility, privacy, and records inputs to `20-product.md`.
- [x] Add roadmap, sprint readiness, delegation, provenance, planning, and controlled-return controls to `30-development.md`.
- [x] Add validation-result vocabulary, specialist-review evidence, and independent-review limits to `40-testing.md`.
- [x] Add AI-service approval, least-context, external transmission, and delegation security controls to `50-security.md`.
- [x] Add scoped readiness gates and operations handoff to `60-release.md`.
- [x] Create approved `70-operations.md`.

### Machine-readable state

- [x] Update `project.json` to the approved documented data contract.
- [x] Record separate authorized-work and scoped gate records.
- [x] Align plan, progress, validation, authority, artifact, security, compliance, environment, and documentation fields.
- [x] Preserve approved project-state decisions and timestamps.
- [x] Use controlled placeholders or `null`; do not invent City or project decisions.
- [x] Retain schema 2.0.0 and update the SGK development version to `1.0.0-dev.4` under the approved versioning rule.
- [x] Preserve that historical Section 4 evidence and advance the current contract to schema 3.0.0 under the later owner-approved Finding 14 correction.

### Templates and operating guidance

- [x] Correct the bootstrap authority hierarchy and security-classification language.
- [x] Add complete project authority, policy, lifecycle, state, schema, delegation, and operations initialization requirements to the bootstrap prompt.
- [x] Update the sprint template to require `ready` before implementation and include concise state, plan, gate, evidence, and delegation records.
- [x] Update the pull-request template with affected gate, release, production, and delegated-work evidence.
- [x] Reconcile `CONTRIBUTING.md` with approved C1, pull-request, CI/CD, delegation, and state rules.
- [x] Add the work-identity preflight to the Constitution, README, Governance, Project State, and Development Rules, bootstrap prompt, contributing workflow, and pull-request template.
- [x] Add the approved build-once, detached-record, exact-promotion, invalidation, and post-release-state controls to the Release and Project State Rules.

## Stage 4 — Reconcile the authoritative Word framework

Perform this stage only if the owner explicitly authorizes editing the Word document.

- [ ] Preserve the original Word file as the controlled source or approved prior version.
- [ ] Create an edited version with minimal, traceable changes.
- [ ] Add only organizational policy or lifecycle clarifications approved by the owner; do not copy operational detail that belongs only in SGK.
- [ ] Keep the master framework conceptually authoritative and technology-neutral.
- [ ] Record the relationship between the framework version and SGK version.
- [ ] Render the edited DOCX to page images.
- [ ] Visually inspect every page for layout, typography, tables, clipping, page breaks, and revision artifacts.
- [ ] Correct and rerender until visual QA passes.
- [ ] Present the changed Word artifact and change summary for approval before replacing or publishing an authoritative copy.

## Stage 5 — Resolve audit findings

- [x] Update `FINDING-SGK-001` through `FINDING-SGK-011` with remediation evidence.
- [x] Verify Findings 1–11 against their controlling proposals and authoritative framework.
- [x] Close Findings 1–11 after verification and owner disposition.
- [x] Approve and incorporate the Finding 12 procedure and mark the remediated finding `resolved`.
- [x] Record the owner's disposition closing Finding 12 and preserve subsequent audit issues as separately numbered findings.
- [x] Confirm that no risk acceptance, deferral, or gate waiver was used to close Finding 12 or complete the audit.
- [x] Record the owner's approval of all NOW dispositions for Findings 13–20 and authorization to make all bounded corrections.
- [x] Incorporate and validate Findings 13–20 as separately traceable corrections under `CHG-SGK-FINDINGS-13-20`.
- [x] Present the combined remediation, record owner verification and acceptance of `1.0.0-dev.6`, and administratively close Findings 13–20.

## Stage 6 — Technical and policy validation

- [x] Validate JSON syntax and canonical values. The current `planned` distribution-release state and schema 3.0.0 release/baseline structures pass strict Draft 2020-12 validation and the recorded positive/negative matrix.
- [x] Validate all internal Markdown links in the bounded SGK scope; every local link resolves.
- [x] Check authority order and lifecycle names across every document. The hierarchy, absolute delegated decision boundaries, and common lifecycle/prototype controls pass.
- [x] Check version, schema, release, distribution, production, gate, finding, and work-state consistency. Development version `1.0.0-dev.6`, schema 3.0.0, `planned` distribution release, null release identities/current distribution baseline, and `not-released` production are consistent.
- [x] Check that every mandatory bootstrap field exists in the approved data contract, including release type, candidate/final event identities, current distribution and production baselines, and derivative provenance control.
- [x] Check that every lifecycle stage has an entry, outcome, accountable function, evidence, decision, next stage, and return path, including prototype evaluation.
- [x] Check that implementation authority, specialist independence, acceptance, release authority, and operations ownership remain distinct.
- [x] Check that City-specific values are controlled and no legal, policy, records, or security requirements were invented.
- [x] Check that FC-001 remains FUTURE, FC-008 remains a nonimplemented FUTURE option, and no automation, dashboard, or enforcement software was added.
- [x] Preserve schema 2.0.0 as an exact digest-verifiable repository snapshot so its approved historical evidence survives branch-integration strategy.
- [x] Run `git diff --check` and inspect the complete repository diff.
- [x] Verify that unrelated user files remain untouched and untracked files intended for SGK are explicitly identified.

Stage 6 and owner closeout are complete for the Findings 13–20 remediation. The combined evidence and acceptance decision are in `09-final-audit-remediation.md`. Candidate-scoped release readiness remains a separate decision.

The remediation evidence was committed and pushed to the review branch as `09c7e34d5c218266084580e6caba5342dcd68dcc` under the prior bounded authorization. That evidence action does not start or satisfy Stage 7, which applies to the accepted finalization revision after content closeout.

## Stage 7 authorization record

- **Decision ID:** `DEC-SGK-V1-STAGE-7-PR`
- **Authorized by:** SGK owner (approval authority)
- **Authorized at:** 2026-09-09T16:25:23-06:00
- **Accepted remediation revision:** `09c7e34d5c218266084580e6caba5342dcd68dcc`
- **Closeout baseline revision:** `84e6b8abca2c837cb8d7f23093ddfd8f9e448f08`
- **Source branch:** `codex/sgk-v1-review-package`
- **Target branch:** `main`
- **State initialization validation completed:** 2026-09-09T16:29:58-06:00
- **Pull request:** [#1 — SGK 1.0.0-dev.6 development revision for review](https://github.com/dpiersol/sdlc-governance-kit/pull/1)
- **Pull request opened from:** `21f33e142887ceb8ffb8a67ca07cb3319a4b2036`
- **Pull request base at opening:** `b7dd1c678b05046d05e6b86c22a9003b887489ff`
- **Pull request exact reviewed head:** `c8e53180f4c5d24654715b3ebb490de7fe8b6847`
- **Pull request state:** Merged
- **Pull-request evidence validation completed:** 2026-09-09T16:41:48-06:00
- **Authorized actions:** Record and validate Stage 7 state; confirm development version `1.0.0-dev.6` and target `1.0.0`; stage only controlled SGK files; commit and push the finalization revision; open a pull request using the repository template; record the exact PR revision, evidence, findings, gates, risks, and exclusions; and perform bounded review.
- **Explicit exclusions:** Merge or direct integration to `main`; candidate acceptance; tags or artifacts; publication or release; distribution or production baseline creation; specialist-gate or risk decisions; authoritative Word editing; City policy adoption; training/onboarding; BuildTracker work; workflows, dashboards, or automated enforcement.

The SGK owner authorized only the Stage 7 preparation and pull-request review above. Opening the pull request does not approve it, authorize merge, or begin Stage 8.

Pull request #1 was opened from the authorized branch to `main`. This state-and-evidence update necessarily advances the pull-request head beyond its opening revision. After the update is validated and pushed, the pull-request description must identify the new exact review head; review applies only to that exact revision.

## Stage 7 merge and integration record

- **Merge decision ID:** `DEC-SGK-V1-STAGE-7-MERGE`
- **Approval authority:** SGK owner
- **Authorized scope:** Approve PR #1 at exact head `c8e53180f4c5d24654715b3ebb490de7fe8b6847` and merge only that reviewed revision into `main`.
- **Decision timestamp basis:** 2026-09-09T17:09:01-06:00, the exact GitHub owner-executed merge event; the originating task record preserves the preceding exact-head authorization.
- **Pre-merge base:** `b7dd1c678b05046d05e6b86c22a9003b887489ff`
- **Merge revision:** `c557f30ac96d7c5c0b2e4ada755bbfa9dac6079f`
- **Merge method:** Merge commit
- **Merged by:** `dpiersol`
- **Merged at:** 2026-09-09T17:09:01-06:00
- **Reviewed and integrated tree:** `3da18ea637d32b47cef131603e55c6e5efc310f6`
- **Tree comparison:** Exact match
- **Post-merge validation:** Passed — JSON parsing; strict Schema 3.0.0 validation and digest verification; complete release-state matrix; 143 unique IDs; 28 Markdown files and 43 local links; integrated diff check; release/baseline boundary assertions; and confirmation that no tag or GitHub release was created.
- **Decision boundary:** This is a PR-review and repository-integration decision only. It does not approve the proposed SGK artifacts, begin Stage 8, accept a candidate, authorize a release, or establish a distribution or production baseline.

The merge commit used GitHub's standard `Merge PR #1: ...` subject rather than the Conventional Commits form proposed by the SGK rule introduced in that same bootstrap merge. Its body preserves the decision, controlled work, and C3 traceability. Because the prior `main` baseline did not yet contain that requirement and the SGK artifacts remain proposed, this is recorded as a nonblocking bootstrap observation with prospective application; no exception or waiver is inferred. If and when the proposed rule is approved and applicable, future governed integration commits must use its required syntax.

## Stage 7 state-only closeout authorization

- **Decision ID:** `DEC-SGK-V1-STAGE-7-STATE-CLOSEOUT`
- **Authorized by:** SGK owner (approval authority)
- **Authorized at:** 2026-09-09T17:15:19-06:00
- **Base revision:** `c557f30ac96d7c5c0b2e4ada755bbfa9dac6079f`
- **Branch:** `codex/sgk-stage-7-closeout`
- **Allowed files:** `project.json` and this checklist only
- **Authorized state changes:** PR-review gate `in-review` to `satisfied`; Stage 7 work `in-review` to `complete`; exact merge and validation evidence; next required decision before Stage 8.
- **Stop boundary:** Open the state-only closeout pull request and stop before merge for exact-revision owner review.
- **State-only closeout validation completed:** 2026-09-09T17:35:25-06:00
- **State-only validation result:** Passed — JSON parsing; strict Schema 3.0.0 validation; complete release-state matrix; 156 unique IDs; all 28 scoped Markdown files and 43 local links; state-transition and gate-decision assertions; exact two-file diff; and unchanged governance, security, release, distribution, production, artifact, and non-Stage-7 gate objects.
- **Preserved state:** Overall governance `in-progress`; lifecycle `specialist-review`; Constitution, Rules, and Schema 3.0.0 artifacts `proposed`; security review `pending`; release `planned`; release gate `pending`; candidate and final identities null; distribution and production baselines null; production `not-released`.

The state-only pull request is the reviewed transport for this already-completed event. Its GitHub record carries its own transient review and merge status so SGK does not create an endless sequence of state-only pull requests that exist only to record their predecessor.

## Stage 7 — Commit and pull-request review

Perform only the actions in `DEC-SGK-V1-STAGE-7-PR` and stop before merge unless the owner issues a separate exact-revision merge authorization.

- [x] Confirm development version `1.0.0-dev.6` and target `1.0.0` under the accepted change set and candidate-identity procedure.
- [x] Stage only SGK files; exclude unrelated user and staging artifacts. The initial Stage 7 commit contained only `project.json` and this checklist; unrelated untracked files remain excluded.
- [x] Commit the validated finalization revision with the approved Conventional Commit message and controlling-work reference. Initial Stage 7 revision: `21f33e142887ceb8ffb8a67ca07cb3319a4b2036`.
- [x] Push the finalization revision to the configured private GitHub review branch.
- [x] Open pull request [#1](https://github.com/dpiersol/sdlc-governance-kit/pull/1) using the SGK template.
- [x] Record and validate the exact current source revision, approved document revisions, validation evidence, known issues, and remaining gates in the pull-request description. Pull request #1 is the external exact-head review record and must be updated immediately after this evidence commit is pushed and after any later head change.
- [x] Complete required pull-request review against exact head `c8e53180f4c5d24654715b3ebb490de7fe8b6847`; the owner approved that revision for merge after bounded authority, state/release, and delivery/adoption reviews passed.
- [x] If the revision changes, rerun affected validation and renew affected review. The source head did not change after review; PR-description-only corrections were rechecked without changing the reviewed tree.
- [x] Merge only after the owner authorizes merge and required checks or waivers are recorded. The owner issued exact-head authorization; GitHub reported no configured status checks, so none were represented as passed or waived.
- [x] Identify and validate the exact merged source revision. Merge revision `c557f30ac96d7c5c0b2e4ada755bbfa9dac6079f` has parents `b7dd1c678b05046d05e6b86c22a9003b887489ff` and `c8e53180f4c5d24654715b3ebb490de7fe8b6847`; its tree exactly matches the reviewed head and passed post-merge validation.

## Stage 8 — Create and approve the release candidate

Do not begin proposed-candidate assembly until the owner separately authorizes it after content closeout, pre-freeze source/content validation, and integration. Canonical candidate state is not created until the complete tuple passes candidate-scoped validation and readiness decisions, receives candidate acceptance, and has a finalized detached candidate record.

- [ ] Freeze the intended final content version in the exact integrated revision and validate that revision without claiming release authorization.
- [ ] While release state remains `planned`, allocate the next `MAJOR.MINOR.PATCH-rc.N` identifier and immutable `vMAJOR.MINOR.PATCH-rc.N` tag, reserve a stable detached candidate-record identifier, and create the tag on that exact revision.
- [ ] Build the final-version distribution artifact once from approved tracked content, explicitly excluding the provenance-only Word derivative and its two historical formatting scripts identified in `docs/reference/framework-source-provenance.md`, and record the artifact manifest, procedure, tools, location, and SHA-256 digest.
- [ ] Validate the complete proposed tuple and record every scoped readiness gate as `satisfied`, `not-required`, or properly `waived`; a blocked gate or unresolved unacceptable finding stops the sequence.
- [ ] Obtain a recorded candidate-acceptance decision from the designated release authority for the exact tuple with authority, timestamp, evidence, findings, conditions, and authorized scope. This is not final release authorization.
- [ ] Finalize a separate immutable detached candidate record binding content version, candidate identity/tag, full source revision, artifact/digest/location, evidence, gates, findings, and candidate-acceptance decision.
- [ ] Only after the detached record exists, update `project.json` to release state `candidate` in a separate mutable-branch commit that does not move the tag or change the artifact.
- [ ] If tracked source, distributed content, embedded version metadata, manifest, or artifact bytes change, create and validate `rc.N+1` with a new tag, artifact, digest, record, and affected approvals.

## Stage 9 — Release SGK v1.0

Release is separate from merge and candidate approval unless the designated release authority explicitly combines the decisions while identifying the exact revision and artifact.

- [ ] Confirm all v1.0 gates remain satisfied or properly waived.
- [ ] Confirm all release-blocking findings are closed or properly dispositioned.
- [ ] Obtain separate final release authorization for the exact accepted candidate tuple and record release state `authorized`.
- [ ] Create immutable tag `v1.0.0` only on that exact authorized revision.
- [ ] Confirm the final and approved candidate tags resolve to the same full source revision.
- [ ] Publish, promote, or reattach the stored candidate artifact bytes without rebuilding them and verify the SHA-256 digest is unchanged.
- [ ] Create and finalize the detached final release record binding both tags, full source revision, artifact digest/location, distribution baseline, release notes, known issues, policy placeholders, release authority, and timestamp.
- [ ] In a separate mutable-branch post-release state update, populate `release.finalIdentity` and the top-level `distribution` baseline with the detached record pointer and actual publication evidence without changing the immutable source, tags, or artifact. Production may remain `not-released` for this non-runtime distribution.
- [ ] State explicitly that the SGK distribution release does not make it effective City policy without separate formal City adoption.
- [ ] Verify the GitHub repository and template settings reflect the authorized distribution release.

## Stage 10 — Post-release reminders

After the complete SGK has received final approval:

- [ ] Remind the owner that `FC-004` training and onboarding is eligible for separate authorization.
- [ ] Remind the owner that `FC-005` BuildTracker planning is eligible for separate authorization.
- [ ] Do not activate or perform either effort without a new authorized task.

## Final authorization record

Unchecked boxes are planning aids, not approval evidence. When review is complete, create a dated authorization record containing:

- approval-record identifier;
- approver name and accountable function;
- approval timestamp;
- exact review-package revision or content digest;
- disposition of each proposal and owner decision;
- approved changes and explicit exclusions;
- stages authorized now;
- stages deferred, rejected, or requiring a later decision;
- conditions and required follow-up;
- candidate-to-final identity procedure decision; and
- evidence/reference location.

The authorization statement should read:

> I approve the identified revisions and dispositions in the SGK v1.0 review package for the stages expressly listed in this authorization record. Any unlisted proposal, City-specific value, Word-document change, commit, push, merge, tag, publication, adoption, or release action remains unauthorized.
