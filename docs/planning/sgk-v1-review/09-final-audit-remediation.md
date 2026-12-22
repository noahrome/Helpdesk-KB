# SGK v1.0 Final-Audit Remediation — Findings 13–20

## Document control

- **Status:** Owner-verified, accepted, and administratively closed
- **Controlled work:** `CHG-SGK-FINDINGS-13-20`
- **Development version:** `1.0.0-dev.6`
- **Schema version:** `3.0.0`
- **Owner disposition:** `1.0.0-dev.6` remediation accepted; Findings 13–20 closed
- **Authorization recorded:** 2026-09-09T12:20:28-06:00
- **Implementation and validation completed:** 2026-09-09T13:46:11-06:00
- **Owner closeout recorded:** 2026-09-09T15:42:04-06:00
- **Exact accepted review-package revision:** `09c7e34d5c218266084580e6caba5342dcd68dcc`
- **Post-closeout validation completed:** 2026-09-09T15:56:20-06:00
- **Prepared by:** SGK development, QA, and audit functions
- **Decision owner:** SGK owner (approval authority)
- **Purpose:** Record the separately traceable corrections and combined validation needed to resolve the eight findings in the [Final Independent Audit](08-final-sgk-audit.md).
- **Execution boundary:** This batch does not authorize a Word-byte change, pull request, merge, candidate, tag, distribution artifact, publication, release, City policy adoption, training/onboarding, BuildTracker change, workflow, dashboard, or automated governance enforcement.

## Outcome

All eight approved corrections were implemented and recorded as `resolved`, then verified by the SGK owner and administratively advanced to `closed`. The owner accepted the bounded `1.0.0-dev.6` remediation as an accepted development revision. No risk acceptance, finding deferral, gate waiver, new canonical state, or new template family was used. One nonessential version-profile generalization was recorded as `FC-008 — FUTURE` and was not implemented.

The SGK release remains `planned`, both release identity objects remain `null`, production remains `not-released`, and the release gate is `pending` because release evidence and decisions are not yet ready. This remediation does not create or authorize a release candidate.

## Finding-by-finding implementation

### FINDING-SGK-013 — Candidate transition and detached-record sequence

**Result:** `closed` after owner verification of the resolved remediation

- Kept release state `planned` while the proposed RC tag, source revision, artifact identity/digest, and reserved record ID are assembled.
- Required candidate-scoped validation and every scoped readiness gate to be `satisfied`, `not-required`, or properly `waived` by its accountable owner before acceptance.
- Separated candidate acceptance from final release authorization.
- Required a separate immutable decision-bearing record after candidate acceptance because the standard candidate tag is created before the artifact digest and decision exist.
- Allowed the mutable `project.json` transition to `candidate` only after that detached record exists.
- Corrected the Finding 12 procedure and final release checklist without reopening or changing Finding 12's approved build-once promotion decision.

**Evidence:** `.governance/rules/05-project-state.md`, `.governance/rules/60-release.md`, `07-candidate-to-final-identity-proposal.md`, and `06-final-incorporation-and-release-checklist.md`.

### FINDING-SGK-014 — Portable release-identity schema

**Result:** `closed` after owner verification of the resolved remediation

- Advanced the independently versioned JSON Schema from `2.0.0` to `3.0.0` because the release-object change is incompatible.
- Replaced flat nullable candidate fields with required `release.candidateIdentity` and `release.finalIdentity` keys.
- Added required `release.releaseType`, a top-level current `distribution` baseline independent of the active release event, and `summary.currentDistributionBaseline` for at-a-glance reporting.
- Defined candidate version/tag, full Git or scheme-qualified source revision, artifact name/format/SHA-256 digest/retained location, detached candidate record, final tag, detached final release record, distribution location, and release timestamp.
- Added state-dependent constraints for `not-planned`, `planned`, `candidate`, `authorized`, and `released`.
- Migrated the current SGK `planned` release to `candidateIdentity: null` and `finalIdentity: null`.
- Updated README, bootstrap, release rules, data-contract history, validation evidence, and current schema references.

**Schema digest:** `sha256:c75528d6a332cd0e7fd9f7b380ac523ff12a573c9fea9b1b276be4b9ef498651`

**Portable limitation:** Standard JSON Schema Draft 2020-12 cannot compare the target version, candidate version, and candidate tag for semantic equality or resolve external tags, revisions, records, and artifact bytes. The schema enforces formats and state-dependent structure; the Release Rules require accountable tuple and repository verification. This limitation is not deferred automation.

### FINDING-SGK-015 — Delegated-agent authority

**Result:** `closed` after owner verification of the resolved remediation

- Made product, architecture, policy, acceptance, risk/security-exception, gate, finding-closure, self-acceptance, candidate, and release decisions absolute delegated-agent prohibitions.
- Limited explicitly chartered operational actions to external transmission/publication, deployment execution, purchases, communications, and account changes.
- Required both pre-existing organizational authority and an exact action/system/data/scope charter; tool capability remains insufficient.

**Evidence:** `.governance/rules/30-development.md`.

### FINDING-SGK-016 — Common lifecycle and prototype controls

**Result:** `closed` after owner verification of the resolved remediation

- Added the approved lifecycle record pattern: entry/prerequisite, accountable function, outcome, evidence, applicable gates, completion/acceptance, next stage, and controlled return path.
- Added product questions, integrated-development boundaries, QA evidence, specialist findings, decisions, and return paths for prototype evaluation.
- Prohibited treating an operating demonstration as production-ready or as a candidate before the readiness and release controls are complete.

**Evidence:** `.governance/rules/05-project-state.md`, `.governance/rules/20-product.md`, `.governance/rules/30-development.md`, and `.governance/rules/40-testing.md`.

### FINDING-SGK-017 — Normalized review and expedited paths

**Result:** `closed` after owner verification of the resolved remediation

- Defined materiality by decision, risk, obligation, evidence, version, release, and baseline effects rather than code size or file count.
- Defined accountable/proper authority by assigned scope, evidence, and independence; role labels and tool access do not confer authority.
- Required an equivalent reviewed change to preserve exact pre-integration revision, scope, identities/functions, diff/content, evidence, findings, gates, decisions, approval, and renewed review after a material change.
- Limited the approved C1 expedited path to an expressly authorized C1 procedure with traceability, tests/evidence, applicable specialist decisions, and review no later than release; it cannot waive risk, gates, or release authority.
- Prohibited unauthorized direct integration to the designated primary branch regardless of mechanical branch protection.
- Kept mechanical GitHub branch protection under `FC-003` and automated governance enforcement under `FC-001`.

**Evidence:** `GOVERNANCE.md`, `README.md`, `CONTRIBUTING.md`, `.governance/rules/30-development.md`, and the bootstrap prompt.

### FINDING-SGK-018 — Non-runtime distribution release

**Result:** `closed` after owner verification of the resolved remediation

- Defined `released` as authorized publication or deployment, as applicable.
- Added a distinct top-level distribution baseline with version, location, owner, detached release record, and publication time for non-runtime deliverables.
- Kept the current distribution baseline independent of `release.finalIdentity`, so planning the next target does not erase the version still published.
- Required `distribution`, `runtime`, or `hybrid` release type and schema-enforced promotion of each applicable current baseline.
- Allowed a non-runtime distribution such as SGK to be released while production state remains `not-released`.
- Preserved production baseline, environment, owner, deployment, and operations evidence for runtime software.
- Kept SGK distribution release separate from formal City policy adoption.

**Evidence:** `GOVERNANCE.md`, `README.md`, `.governance/rules/05-project-state.md`, `.governance/rules/60-release.md`, bootstrap guidance, and the final checklist.

### FINDING-SGK-019 — Pull-request production baseline

**Result:** `closed` after owner verification of the resolved remediation

- Added the current distribution and production baselines to the existing pull-request work-identity preflight.
- Required an explicit `none` when no distribution baseline exists and `none` together with production state `not-released` when no production baseline exists.

**Evidence:** `.github/pull_request_template.md`.

### FINDING-SGK-020 — Word artifact provenance

**Result:** `closed` after owner verification of the resolved remediation

- Retained `SDLC & Deliverance Governance Framework.docx` without changing, replacing, renaming, or removing its bytes.
- Classified it as a non-authoritative repository derivative, not the organizational SDLC authority.
- Recorded both verified SHA-256 digests and the authority relationship in [Framework Source and Repository Derivative](../../reference/framework-source-provenance.md), linked it from the README, and reflected the derivative under the authoritative framework's `project.json` metadata.
- Labeled both hard-coded formatting scripts historical and nonportable, and excluded the derivative and scripts from the governed adoption baseline and default SGK distribution.
- Kept any future authoritative Word edit, replacement, removal, or publication subject to a separate recorded authorization.

**Authoritative source digest:** `sha256:18fb3a12ef7558cd94cd1fa5954c408cf859a9b861879bdece20f95092260ac6`

**Retained derivative digest:** `sha256:123c8d5f99aae49e18ddd2336b7d2831d5e72c5d14eabdf701a761e676a0b086`

## Combined validation

- JSON syntax: passed.
- Strict Draft 2020-12 validation with `ajv-cli` 5.0.0, `ajv-formats` 3.0.1, strict mode, and union-type support: passed.
- Ten positive release-state, baseline, and SemVer-profile structures, including distribution, runtime, hybrid, rolled-back, superseded, retained-baseline, and scheme-qualified revision cases: passed.
- Forty negative contract cases covering the original five cases plus release sequence, identity, authorization, applicable baseline, target-version, SemVer syntax/profile, tag, commit, and immutability violations: rejected as expected.
- One deliberately mismatched target/candidate/tag/summary tuple: accepted structurally, confirming the documented portable cross-field limitation and the need for accountable review.
- Schema digest: matched the recorded `sha256:c75528d6a332cd0e7fd9f7b380ac523ff12a573c9fea9b1b276be4b9ef498651`.
- Local Markdown links in the bounded SGK scope: passed.
- Version, schema, candidate sequence, release/production state, authority, prototype, and primary-branch terminology checks: passed.
- Repository whitespace and JSON parsing checks: passed.
- Python document-formatting utilities: parsed successfully; they were not executed and no Word bytes changed.
- Unrelated user and staging files: untouched and excluded from the SGK change set.

Validation proves structural and cross-document conformance within its recorded scope. It did not itself provide owner closeout; the separately attributable owner decision below provides only the recorded governance closeout. Neither validation nor closeout provides a specialist gate decision, release authorization, City policy adoption, or technical enforcement.

## Future-consideration decision

The approved findings were corrected in v1.0. One optional generalization discovered during validation was recorded without expanding the remediation scope.

- `FC-001 — Automated Governance Enforcement` remains **FUTURE**.
- `FC-003 — Mechanical GitHub Branch Protection` remains **FUTURE**.
- `FC-004 — AI-Assisted Development Training and Onboarding` remains **FUTURE** until the complete SGK receives final approval.
- `FC-005 — BuildTracker SGK Operating-Model Integration` remains a separate **FUTURE** effort.
- `FC-008 — Standard Alternative Versioning Schema Profiles` is **FUTURE**; schema 3.0.0 remains the standardized SemVer profile.

## Owner closeout decision

**Decision ID:** `DEC-SGK-FINDINGS-13-20-CLOSEOUT`

On 2026-09-09T15:42:04-06:00, the SGK owner, acting only as SGK content and governance authority for this remediation closeout, verified the recorded remediation at Git revision `09c7e34d5c218266084580e6caba5342dcd68dcc`, accepted the bounded `1.0.0-dev.6` remediation change set as an accepted development revision, and administratively closed `FINDING-SGK-013` through `FINDING-SGK-020`.

This decision does not approve or waive a specialist gate, accept risk, authorize a pull request, merge, candidate, tag, artifact, publication or release, establish a distribution or production baseline, or approve, adopt, or make SGK effective as City policy. Training/onboarding and BuildTracker work also remain separately controlled under the [Final Incorporation and Release Checklist](06-final-incorporation-and-release-checklist.md).
