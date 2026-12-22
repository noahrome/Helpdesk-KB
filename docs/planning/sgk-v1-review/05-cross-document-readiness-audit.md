# SGK v1.0 Cross-Document Readiness Audit

## Document control

- **Status:** Closed — Findings 1–12 owner-closed; later final-audit findings are tracked separately
- **Review started:** 2026-09-08T12:47:50-06:00
- **Dispositions approved by:** SGK owner (approval authority)
- **Dispositions and incorporation authorization recorded:** 2026-09-08T13:25:52-06:00
- **Findings 1–11 owner closeout recorded:** 2026-09-08T14:10:10-06:00
- **Finding 12 procedure and development-layer preflight approved:** 2026-09-08T14:40:50-06:00
- **Finding 12 owner closeout recorded:** 2026-09-08T17:16:15-06:00
- **Final independent audit completed:** 2026-09-09T08:54:35-06:00
- **Review scope:** `README.md`, `GOVERNANCE.md`, `project.json`, `.governance/rules/*.md`, `CONTRIBUTING.md`, pull-request template, bootstrap prompt, sprint template, future considerations, the SGK transfer package, and the authoritative SDLC framework.
- **Review purpose:** Identify only material conflicts, missing controls, and normalization required before final SGK v1.0 approval.
- **Authorized change:** Incorporate Findings 1–11 into the SGK Markdown, templates, and current-state record, then commit and push the bounded result to the existing review branch for continuity. This does not authorize editing the authoritative Word framework, resolving Finding 12 without owner approval, opening or merging a pull request, tagging, publishing, releasing, training/onboarding, or BuildTracker work.
- **Current Finding 12 authorization:** Incorporate the approved candidate-to-final procedure and work-identity preflight, validate the bounded change, and present it for owner closeout. Do not create a candidate, tag, artifact, pull request, merge, publication, or release.
- **Final-audit authorization:** The owner directed closure of Finding 12 and continuation into the final audit. That direction authorized evidence review and recording, not remediation or release execution.

## Overall assessment

The SGK foundation is coherent and materially implements the locked transfer-package decisions. Section 4 resolved the structural `project.json` contract defects. The approved lifecycle, policy-administration, AI-delegation, sprint-readiness, authority, security, specialist-review, and operations controls for Findings 1–11 are now incorporated in the `1.0.0-dev.4` review candidate.

Findings 1–11 are verified, owner-approved, and closed. The approved Finding 12 procedure and development-layer work-identity preflight are incorporated in `1.0.0-dev.5`, and the owner closed Finding 12 on 2026-09-08T17:16:15-06:00.

The later [Final Independent Audit](08-final-sgk-audit.md) does not reopen Findings 1–12. It records newly identified cross-document findings under new identifiers and now controls final-release readiness.

## Current remediation assessment

This assessment distinguishes implemented evidence from owner disposition. A finding is not closed merely because implementation exists.

| Findings | Current evidence | Recommended disposition |
|---|---|---|
| `FINDING-SGK-005` through `FINDING-SGK-007` | Section 4 implemented and validated schema 2.0.0, the complete bootstrap data contract, scoped gates, controlled artifact metadata, canonical validation states, and `plan.comparisonState`. | **Closed** by owner disposition and accepted Section 4 evidence. |
| `FINDING-SGK-001` through `FINDING-SGK-004`, and `FINDING-SGK-009` through `FINDING-SGK-011` | Owner-approved controls are incorporated across the Constitution, rules, bootstrap prompt, sprint/PR templates, contributing guidance, README, and project state. | **Closed** after owner verification and approval. |
| `FINDING-SGK-008` | Stable `controlled-record:` identifiers, access instructions, a repository-resolvable policy-administration reference, and the pre-adoption boundary are recorded. Official City publication values remain a formal-adoption condition. | **Closed for pre-adoption distribution** by owner disposition; City policy effect remains unavailable until formal values are supplied. |
| `FINDING-SGK-012` | The approved work-identity preflight, build-once promotion, detached release record, exact tag/source/artifact binding, invalidation, and post-release state controls are incorporated. | **Closed** by owner disposition. Later cross-document issues are separately recorded in the final audit. |

## Owner dispositions approved

1. **Approved:** Close `FINDING-SGK-005`, `FINDING-SGK-006`, and `FINDING-SGK-007` using the accepted Section 4 implementation and validation evidence.
2. **Approved and authorized for incorporation:** Remediate `FINDING-SGK-001` through `FINDING-SGK-004` and `FINDING-SGK-009` through `FINDING-SGK-011`; keep them `resolved` until owner closeout verifies the incorporated result.
3. **Approved:** Close `FINDING-SGK-008` for pre-adoption distribution. Formal City policy effect remains unavailable until accountable authorities provide the official controlled values and locations.
4. **Approved:** Keep `FINDING-SGK-012` open and resolve it before candidate creation.

On 2026-09-08T14:10:10-06:00, the owner reviewed the incorporated evidence, approved and closed `FINDING-SGK-001` through `FINDING-SGK-004` and `FINDING-SGK-009` through `FINDING-SGK-011`, confirmed that all Findings 1–11 are closed, and directed work to Finding 12.

On 2026-09-08T14:40:50-06:00, the owner approved all seven decisions in `07-candidate-to-final-identity-proposal.md` and the development-layer work-identity preflight, and directed incorporation. This approval authorizes the policy changes but not release execution.

On 2026-09-08T17:16:15-06:00, the owner directed closure of `FINDING-SGK-012` and continuation into the final audit. The finding is administratively closed. No release-execution authority was created.

The owner identified themself as the SGK approval authority. That role does not silently assign separate City policy-adoption, release, records, security, QA, or other functional authority.

## Findings required before final approval

### FINDING-SGK-001 — Bootstrap authority order conflicts with the Constitution

- **Type:** Governance conflict
- **Severity:** High
- **Affected artifacts:** Bootstrap prompt, `GOVERNANCE.md`, `README.md`, `00-governance.md`
- **Finding:** The bootstrap prompt places `.governance/rules/` and `project.json` above approved architecture, product, roadmap, and sprint artifacts. The Constitution says `project.json` operationalizes governance but does not replace it. The bootstrap also omits the approved roadmap from the locked hierarchy.
- **Required disposition:** NOW
- **Recommendation:** Use the exact locked hierarchy everywhere. State applicable law and City policy as governing external obligations without reordering lower project artifacts.
- **Decision owner:** Governance authority
- **Remediation evidence:** `README.md`, `GOVERNANCE.md`, `00-governance.md`, and the bootstrap prompt now use the locked project-artifact hierarchy and separately state how external obligations constrain it.
- **Status:** `closed`

### FINDING-SGK-002 — Product and architecture precedence needs a conflict rule

- **Type:** Authority ambiguity
- **Severity:** High
- **Affected artifacts:** `GOVERNANCE.md`, architecture and product rules
- **Finding:** Architecture Decisions appear above Product Definition in the locked hierarchy, while SGK correctly says architecture follows approved product requirements. A literal reading could imply architecture may redefine product scope.
- **Required disposition:** NOW
- **Recommendation:** Retain the locked hierarchy but state that architecture constrains implementation and may not silently redefine product outcomes or scope. Material cross-domain conflict requires a joint recorded decision by the accountable authorities.
- **Decision owner:** Governance, product, and architecture authorities
- **Remediation evidence:** `README.md`, `GOVERNANCE.md`, `00-governance.md`, and `10-architecture.md` now retain the hierarchy while defining the product/architecture boundary and joint-decision rule.
- **Status:** `closed`

### FINDING-SGK-003 — Security change-class language conflicts

- **Type:** Rule conflict
- **Severity:** High
- **Affected artifacts:** Bootstrap prompt, `GOVERNANCE.md`, `50-security.md`
- **Finding:** The Constitution and security rule classify specified sensitive changes as C4 unless the authorized security function determines otherwise. The bootstrap states they are always at least “Class 4,” eliminating the authorized classification decision and drifting from canonical `C4` terminology.
- **Required disposition:** NOW
- **Recommendation:** Use the Constitution's exact rule and `C4` label in the bootstrap prompt.
- **Decision owner:** Governance and security authorities
- **Remediation evidence:** The bootstrap prompt now uses canonical `C4` terminology and preserves the authorized security function's classification decision exactly as required by the Constitution and `50-security.md`.
- **Status:** `closed`

### FINDING-SGK-004 — Sprint readiness and state evidence are incomplete

- **Type:** State-contract gap
- **Severity:** High
- **Affected artifacts:** Sprint template, `05-project-state.md`, bootstrap prompt
- **Finding:** The sprint template permits implementation after `approved`, although the canonical meaning of `approved` is “authorized but not yet ready to begin.” It also lacks required identifiers, timestamps, health evidence, plan actuals and variance, baseline approval/history, progress measurement fields, scoped gates, and evidence references.
- **Required disposition:** NOW
- **Recommendation:** Require the sprint to reach `ready` before `in-progress` and add the missing state/evidence fields without turning the sprint into a large form.
- **Decision owner:** Governance and planning authorities
- **Remediation evidence:** `GOVERNANCE.md`, `30-development.md`, the bootstrap prompt, and sprint template now require `ready` before implementation and record actuals, variance, progress measurement, scoped gates, readiness, evidence, and delegation.
- **Status:** `closed`

### FINDING-SGK-005 — `project.json` does not meet its documented bootstrap contract

- **Type:** Data-contract gap
- **Severity:** High
- **Affected artifacts:** `project.json`, bootstrap prompt
- **Finding:** The bootstrap requires product and technical owners, governance and release authority, security classification and baseline, testing expectations, environments, documentation locations, required artifacts, and current authorization. The current template does not provide complete structures for those records.
- **Required disposition:** NOW
- **Recommendation:** Adopt `04-project-state-data-contract-proposal.md` and reconcile the bootstrap requirements to the approved schema.
- **Decision owner:** Governance authority
- **Remediation evidence:** Accepted Section 4 schema 2.0.0, migrated `project.json`, linked bootstrap requirements, positive validation, and five negative validation cases.
- **Status:** `closed`

### FINDING-SGK-006 — Gate scope is conflated

- **Type:** State-model implementation defect
- **Severity:** High
- **Affected artifact:** `project.json`
- **Finding:** The governance gate is satisfied for the approved canonical project-state model while the current summary names governance review of the remaining SGK package as the next required gate. One function-keyed gate record cannot accurately represent both scopes.
- **Required disposition:** NOW
- **Recommendation:** Use stable, scoped gate records for the affected entity, artifact set, capability, or release.
- **Decision owner:** Governance authority
- **Remediation evidence:** `project.json` now uses a gate array with stable IDs, function, scope type/ID, target release, state, owner, evidence, decision, conditions, and review fields.
- **Status:** `closed`

### FINDING-SGK-007 — Undefined and inconsistent machine-readable state fields remain

- **Type:** State normalization
- **Severity:** High
- **Affected artifact:** `project.json`
- **Finding:** `authorityState: active` is not a canonical state and has no documented mapping. `plan.scheduleState` does not use the canonical “plan comparison” field name.
- **Required disposition:** NOW
- **Recommendation:** Replace the artifact field with controlled artifact/decision metadata and rename the plan field to `comparisonState`.
- **Decision owner:** Governance authority
- **Remediation evidence:** Schema 2.0.0 and `project.json` removed undefined `authorityState`, use controlled artifact decision metadata, and use canonical `plan.comparisonState`.
- **Status:** `closed`

### FINDING-SGK-008 — Highest authorities and approval evidence are not resolvable from a clone

- **Type:** Evidence and records gap
- **Severity:** High
- **Affected artifacts:** `project.json`, repository adoption guidance
- **Finding:** The master framework and transfer package are referenced only through unresolved `external:` filenames. A developer cloning the repository cannot reliably locate the governing source or reconstruct the evidence.
- **Required disposition:** NOW
- **Recommendation:** Record a stable controlled City location or official record identifier. Include a controlled copy only if the document owner authorizes it. Do not silently convert or edit the Word framework.
- **Decision owner:** Policy owner and records authority
- **Remediation evidence:** `project.json` uses stable `controlled-record:` identifiers and request instructions for the external framework/transfer package, and a repository-resolvable `GOVERNANCE.md` policy-administration reference. The README and Constitution state that formal City adoption still requires official controlled values and location.
- **Status:** `closed` for pre-adoption distribution; formal City adoption condition retained

### FINDING-SGK-009 — AI-agent and subagent governance is partial

- **Type:** Operating-model gap
- **Severity:** High
- **Affected artifacts:** Constitution, development/testing/security rules, bootstrap prompt, sprint template
- **Finding:** The bootstrap has five useful reviewer roles but lacks authoritative controls for bounded charters, access, edit ownership, primary-agent accountability, provenance, verification, reconciliation, failure, and no-self-approval.
- **Required disposition:** NOW
- **Recommendation:** Adopt `01-ai-agent-delegation-proposal.md` and incorporate it into existing rules.
- **Decision owner:** Governance authority
- **Remediation evidence:** `GOVERNANCE.md`, `30-development.md`, `40-testing.md`, `50-security.md`, `CONTRIBUTING.md`, the bootstrap prompt, sprint template, and pull-request template now govern charters, access, edit ownership, accountability, provenance, verification, reconciliation, failure, handoff, QA independence, and no-self-approval.
- **Status:** `closed`

### FINDING-SGK-010 — Operations and Evolution are not fully governed

- **Type:** Lifecycle gap
- **Severity:** High
- **Affected artifacts:** README, state model, release rule, rule set
- **Finding:** SGK claims continued evolution and includes Operations and Evolution in the lifecycle, but the permanent rule set ends at release and provides only scattered operational controls.
- **Required disposition:** NOW
- **Recommendation:** Adopt the operations controls in `03-lifecycle-operating-controls-proposal.md` and create `.governance/rules/70-operations.md`. Keep retirement under FC-006.
- **Decision owner:** Governance, release, and operations authorities
- **Remediation evidence:** `70-operations.md` now governs production ownership, baselines, monitoring, incidents, recovery, maintenance, feedback, evolution, evidence, and controlled lifecycle returns; README, Constitution, development/release rules, and bootstrap guidance link the control. FC-006 remains FUTURE.
- **Status:** `closed`

### FINDING-SGK-011 — City policy administration is missing

- **Type:** Policy authority gap
- **Severity:** High
- **Affected artifacts:** README, Constitution, project state, bootstrap prompt
- **Finding:** SGK does not yet identify applicability, policy owner, approving authority, effective/review dates, conformance, tailoring, or its relationship to City legal, records, privacy, accessibility, procurement, security, and operational requirements.
- **Required disposition:** NOW
- **Recommendation:** Adopt `02-city-policy-readiness-proposal.md`. Keep actual City values as controlled placeholders until the accountable functions supply them.
- **Decision owner:** City policy authority
- **Remediation evidence:** README and `GOVERNANCE.md` distinguish distribution from adoption and define applicability, policy administration, conformance, tailoring, external obligations, records, and accountable functions. Owning rules and bootstrap guidance apply those requirements; `project.json` references the record and retains the formal-adoption condition.
- **Status:** `closed`

### FINDING-SGK-012 — Candidate-to-final identity procedure is undefined

- **Type:** Release procedure ambiguity
- **Severity:** High
- **Affected artifacts:** `60-release.md`, `project.json`, final incorporation/release checklist
- **Finding:** The approved release rule requires the reviewed candidate and released revision/artifact to be identical, while SGK source also records development, candidate, target, release, and current-state metadata. A naïve change from `1.0.0-rc.1` to `1.0.0` after candidate approval would create a different source revision and violate exact-candidate traceability.
- **Required disposition:** NOW
- **Recommendation:** Before candidate creation, approve a procedure that explicitly relates the SGK content version, development version, candidate version/tag, final tag, exact source revision, artifact digest, and post-release state record. Any source or artifact change after approval requires renewed validation and authorization.
- **Decision owner:** Governance and release authorities
- **Decision proposal:** [`07-candidate-to-final-identity-proposal.md`](07-candidate-to-final-identity-proposal.md)
- **Remediation evidence:** `GOVERNANCE.md`, `README.md`, `00-governance.md`, `05-project-state.md`, `30-development.md`, `60-release.md`, the bootstrap prompt, contributing workflow, and pull-request template now require an explicit work-identity preflight and an exact build-once candidate-promotion procedure using detached records. `project.json` records the approved decision and retains all release fields in `planned` state because no candidate exists.
- **Status:** `closed` by owner disposition

## Required normalization during incorporation

These items are not separate design forks. They should be corrected with the approved proposals:

1. Define the normative meanings of `MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT`, `MAY`, and `REQUIRED`, or use one consistent drafting convention.
2. Define the validation-result vocabulary separately from gate state and finding disposition.
3. Harmonize C1 expedited-path language with the README's normal pull-request workflow.
4. Keep finding status, gate waiver, test result, and exception decision distinct.
5. Expand the pull-request template to show affected gate, release, and production transitions explicitly.
6. Define or provide decision criteria for “material,” “proper authority,” “equivalent reviewed change,” and “approved expedited path.”
7. Define where material state-transition history is retained; Git history alone is insufficient when the authoritative record is not identifiable.
8. Reconcile the README's `v1.0` presentation with the actual prerelease version at final release.

## Project-specific decisions that do not belong in reusable SGK core

SGK MUST require these where applicable, but each project or City overlay supplies the actual values:

- technology stack and architecture;
- exact CI checks and thresholds;
- branch strategy beyond the SGK minimum;
- deployment and rollback procedures;
- named reviewers and operational contacts;
- data-classification scheme;
- accessibility, privacy, records, procurement, and legal standards;
- evidence-storage system and retention schedule; and
- project-specific roadmap and artifact content.

## Future items

Existing Future Considerations remain correctly deferred:

- FC-001 — Automated Governance Enforcement
- FC-002 — Tool-Specific Governance Adapters
- FC-003 — Mechanical GitHub Branch Protection
- FC-004 — AI-Assisted Development Training and Onboarding
- FC-005 — BuildTracker SGK Operating-Model Integration
- FC-006 — System Retirement and Decommissioning Lifecycle

FC-007 was removed from the future backlog by owner decision and completed in Section 4:

- **FC-007 — Executable `project.json` Schema and Validation**
- **Disposition:** NOW — implemented and accepted
- **Boundary:** Portable structural conformance validation is included. Automated governance decisions and enforcement remain excluded under `FC-001 — FUTURE`.

## Validation completed

- `project.json` parses and passes strict JSON Schema Draft 2020-12 validation with `ajv-cli` 5.0.0 and `ajv-formats` 3.0.1.
- The schema digest remains `sha256:1efc70552dcd0393b9ee6af576dd895382d7047ce295a95f5c7339762f94d404`.
- Lifecycle stage, work status, and development-version summary fields agree with their authoritative objects; scoped gate, artifact, and transition IDs are unique.
- The locked eight-level authority order appears consistently in README, Constitution, governance rule, and bootstrap prompt.
- All thirteen canonical lifecycle stages in the executable schema appear in `05-project-state.md`; Operations and Evolution are governed by `70-operations.md`.
- Local Markdown links resolve across the scoped SGK Markdown set.
- Stale `Class 4`, `Testing Reviewer`, function-keyed gate, `scheduleState`, `authorityState`, unresolved `external:`, and FC-007-FUTURE implementation language is absent from current authoritative artifacts.
- Findings in this Section 5 audit reconcile to twelve `closed` records.
- FC-001 remains FUTURE; no CI/CD workflow, dashboard, synchronization, or enforcement software was added.
- Git diff whitespace validation passes, and no developer-specific absolute paths appear in the SGK artifacts.
- Unrelated untracked staging and document files were not modified.

## Exit criteria for this audit

This Section 5 audit is closed. The final independent audit found separate issues after closure; those issues are recorded in [Final Independent Audit](08-final-sgk-audit.md) and block final release readiness without reopening Findings 1–12.

This audit was eligible for closure when:

- the owner approves or changes the four review proposals;
- approved controls are incorporated into the authoritative SGK Markdown and JSON files;
- all high-severity findings `FINDING-SGK-001` through `FINDING-SGK-012` are resolved and verified;
- final cross-document validation passes;
- the City policy-administration placeholders are assigned or explicitly accepted as controlled pre-adoption placeholders; and
- the owner explicitly authorizes, defers, or rejects Word-framework editing and each later commit, push, merge, tag, publication, and release action; the audit does not require every optional action to be authorized before it can close.
