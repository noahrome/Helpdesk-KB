# SGK v1.0 Final Independent Audit

## Document control

- **Status:** Complete — Findings 13–20 owner-verified and closed; SGK v1.0 release is not ready or authorized
- **Audit authorization:** The SGK owner directed: close `FINDING-SGK-012` and proceed with the audit.
- **Finding 12 owner closeout recorded:** 2026-09-08T17:16:15-06:00
- **Audit completed:** 2026-09-09T08:54:35-06:00
- **Owner disposition:** All Findings 13–20 approved for NOW remediation on 2026-09-09T12:20:28-06:00
- **Owner closeout recorded:** 2026-09-09T15:42:04-06:00
- **Remediation evidence:** [Final-Audit Remediation — Findings 13–20](09-final-audit-remediation.md)
- **Audit scope:** Authoritative SDLC framework, SGK transfer-package baseline, all tracked SGK Markdown and JSON artifacts, repository and GitHub release state, and the approved Section 1–7 review records.
- **Execution boundary:** This audit records evidence and findings only. It does not authorize remediation, an authoritative Word-document change, a pull request, merge, tag, candidate, artifact build, publication, release, City policy adoption, training/onboarding, or BuildTracker work.
- **Model setting:** Sol Ultra was used for final policy integration and independent cross-document review. Approval authority remains human.

## Executive result

`FINDING-SGK-012` is **closed by owner disposition**. The owner-approved procedure and its incorporated controls remain part of `1.0.0-dev.5`; this audit does not reopen that finding.

The audit identified eight current-version findings, `FINDING-SGK-013` through `FINDING-SGK-020`. The owner approved every NOW disposition and directed all bounded corrections. After implementation and validation, the owner verified the corrections, accepted `1.0.0-dev.6`, and administratively closed all eight findings.

The distribution is still **not authorized for release**. No candidate, tag, distribution artifact, pull request, merge, publication, release, City adoption action, training effort, BuildTracker change, workflow, dashboard, or automated governance enforcement was created.

## Progress at this checkpoint

| Work | State | Evidence or next action |
|---|---|---|
| Sections 1–4 | Approved, incorporated, and closed | Review records 01–04 |
| Section 5, Findings 1–11 | Approved, incorporated, verified, and closed | [Cross-Document Readiness Audit](05-cross-document-readiness-audit.md) |
| Finding 12 | Incorporated and owner-closed | [Candidate-to-Final Identity Procedure](07-candidate-to-final-identity-proposal.md) |
| Final independent audit | Complete | This record |
| Findings 13–20 | Owner-approved, remediated, verified, and closed | [Remediation and closeout record](09-final-audit-remediation.md) |
| Tracked Word derivative provenance | Closed without changing Word bytes | [Framework source provenance](../../reference/framework-source-provenance.md) |
| Authoritative Word editing | Not authorized or started | Separate owner decision after content closeout |
| PR, merge, candidate, tag, artifact, publication, and release | Not authorized or started | Separate decisions under the [final checklist](06-final-incorporation-and-release-checklist.md) |
| Training/onboarding | FUTURE until the complete SGK receives final approval | `FC-004` |
| BuildTracker integration reminder | Separate FUTURE effort after SGK completion | `FC-005` |

## Sources and reconciliation

### Authoritative conceptual framework

The attached **AI-Assisted Software Development Lifecycle Framework v1.0** remains the conceptual authority. It defines the eleven organizational phases, the thirteen normalized SGK lifecycle stages, logically distinct specialist functions, prototype evaluation, production readiness, release control, operations, feedback paths, artifact hierarchy, and authority model.

The source was reviewed without modification. Its SHA-256 digest at audit time was:

`18fb3a12ef7558cd94cd1fa5954c408cf859a9b861879bdece20f95092260ac6`

### Locked SGK implementation baseline

The attached `SGK_v1_Transfer_Package.md` remains the implementation baseline for the SGK's tool-neutral repository model, authority hierarchy, proportional change classes, canonical state, versioning, bounded discovery, and v1.0 scope exclusions. Its SHA-256 digest at audit time was:

`e55f3efaa261665075ffb999c685dab66f5825e8bae1203a9f7761c2dd24140f`

### Repository state at original audit completion

- Development version: `1.0.0-dev.5`
- Target release: `1.0.0`
- Release state: `planned`
- Production state: `not-released`
- Schema: JSON Schema Draft 2020-12, contract version `2.0.0`
- Review branch revision before this audit record: `12a6d1e1f2166bb9464020678e10ec1138b5c497`
- GitHub: private template repository with `main` as default; no tags, releases, workflow artifacts, workflows, open pull requests, or mechanically enforced branch protection were present at audit time.

### Current remediation state

- Development version: `1.0.0-dev.6`
- Target release: `1.0.0`
- Release state: `planned`
- Candidate and final identities: `null`
- Production state: `not-released`
- Schema: JSON Schema Draft 2020-12, contract version `3.0.0`
- Findings 13–20: `closed`
- Release gate: `pending`; required evidence and decisions are not yet ready, and no release-stage action is authorized

## New findings

### FINDING-SGK-013 — Candidate transition and detached-record sequence conflict

- **Type:** Release-state and evidence-order conflict
- **Severity:** High
- **Affected artifacts:** `05-project-state.md`, `60-release.md`, the Finding 12 procedure, and final release checklist
- **Finding:** The canonical model says `candidate` means production-readiness requirements have passed, and the Release Rules require applicable gates to be satisfied or waived before the release becomes `candidate`. The implemented procedure instead creates the candidate record and changes `project.json` to `candidate` before the subsequent gate confirmation and candidate decision. It also requires an immutable detached candidate record to contain a decision that occurs later.
- **Impact:** The procedure cannot be followed literally without either advancing state before its evidence exists or attempting to amend an immutable record after approval.
- **Required disposition:** **NOW**
- **Minimal correction:** Keep release state `planned` while the exact tag, source revision, artifact, and digest are assembled. Complete candidate-scoped validation and readiness decisions, create or finalize the detached decision record, and only then transition current state to `candidate`. Keep final release authorization separate.
- **Decision owner:** Governance and release authorities
- **Status:** `closed` — see [remediation and owner-closeout evidence](09-final-audit-remediation.md#finding-sgk-013--candidate-transition-and-detached-record-sequence)

### FINDING-SGK-014 — Schema does not enforce the required release-identity tuple

- **Type:** Executable data-contract gap
- **Severity:** High
- **Affected artifacts:** `.governance/schemas/project.schema.json`, `project.json`, Release Rules, and bootstrap guidance
- **Finding:** The Release Rules require the candidate tag, full source revision, artifact name, format, SHA-256 digest, retained location, and detached candidate-record identifier. The schema has no canonical candidate-record, artifact-name, artifact-format, or artifact-location fields. Its release-state conditional permits `sourceTag: null`, an unrelated normal Semantic Version as the candidate identity, and an arbitrary non-SHA digest for a `candidate` state.
- **Impact:** Two developers or AI agents can produce structurally valid but materially incompatible candidate records, defeating the portable contract implemented under FC-007.
- **Required disposition:** **NOW**
- **Minimal correction:** Add a small canonical release-identity structure and conditional constraints for `candidate`, `authorized`, and `released`. Align the bootstrap and example `project.json`. Preserve the rule that schema conformance is structural evidence only and cannot approve a gate or release.
- **Decision owner:** Governance and release authorities
- **Status:** `closed` — see [remediation and owner-closeout evidence](09-final-audit-remediation.md#finding-sgk-014--portable-release-identity-schema)

### FINDING-SGK-015 — Delegated-agent authority exception is overbroad

- **Type:** Authority conflict
- **Severity:** High
- **Affected artifact:** `.governance/rules/30-development.md`
- **Finding:** The delegated-work rule lists approval, risk, gate, finding-closure, release, external-transmission, deployment, purchase, communication, and account actions in one prohibition followed by “unless that exact action and authority are explicitly provided.” Grammatically, the exception applies to the entire list. That conflicts with the Constitution and approved delegation model, which make self-approval, risk acceptance, gate satisfaction or waiver, and release authorization non-delegable to a subagent merely through a work charter.
- **Impact:** An agent could interpret task wording as authority to perform decisions that require a separate accountable function.
- **Required disposition:** **NOW**
- **Minimal correction:** Split absolute decision-authority prohibitions from externally consequential actions. Permit the explicit-authorization exception only for transmission, deployment, purchases, external communications, and account changes within separately established authority.
- **Decision owner:** Governance authority
- **Status:** `closed` — see [remediation and owner-closeout evidence](09-final-audit-remediation.md#finding-sgk-015--delegated-agent-authority)

### FINDING-SGK-016 — Approved prototype lifecycle controls were not incorporated

- **Type:** Approved-control omission
- **Severity:** High
- **Affected artifacts:** Product, Development, Testing, and Project State Rules
- **Finding:** The owner approved a common lifecycle pattern—entry, accountable function, outcome, evidence, gates, completion decision, next stage, and controlled return—and specific prototype evaluation controls. Current authoritative rules name `prototype` and define prototype boundaries but do not govern prototype evaluation evidence, findings, decision, return paths, or the prohibition on presenting a prototype as a release candidate before readiness.
- **Impact:** One authoritative lifecycle phase lacks the observable controls the master framework and approved proposal require.
- **Required disposition:** **NOW**
- **Minimal correction:** Add the concise common lifecycle control pattern and prototype evaluation/return requirements to existing rules. Do not create another template or rule family.
- **Decision owner:** Product, QA, architecture, security, and governance authorities as applicable
- **Status:** `closed` — see [remediation and owner-closeout evidence](09-final-audit-remediation.md#finding-sgk-016--common-lifecycle-and-prototype-controls)

### FINDING-SGK-017 — Reviewed-change and expedited-path policy is not normalized

- **Type:** Governance terminology and integration-policy ambiguity
- **Severity:** High
- **Affected artifacts:** `README.md`, `GOVERNANCE.md`, `CONTRIBUTING.md`, and Development Rules
- **Finding:** The prior audit required criteria for “material,” “proper authority,” “equivalent reviewed change,” and “approved expedited path,” but those operative terms remain undefined. The README presents opening a pull request as unconditional, while the Constitution and contributing rules permit an approved C1 expedited path. The direct-push prohibition also applies only to a “protected” primary branch, even though mechanical branch protection is documented as FUTURE; read literally, an unprotected primary branch falls outside the prohibition.
- **Impact:** Teams can implement materially different review paths and may treat absent platform protection as permission to bypass policy review.
- **Required disposition:** **NOW**
- **Minimal correction:** Define minimum authority, evidence, traceability, and timing criteria for equivalent and expedited review; qualify the README workflow; and prohibit unauthorized direct integration to the designated primary branch regardless of platform settings. Keep mechanical enforcement under `FC-003` and automated governance enforcement under `FC-001`.
- **Decision owner:** Governance authority
- **Status:** `closed` — see [remediation and owner-closeout evidence](09-final-audit-remediation.md#finding-sgk-017--normalized-review-and-expedited-paths)

### FINDING-SGK-018 — Non-runtime SGK distribution cannot reach canonical `released` truthfully

- **Type:** State-model applicability gap
- **Severity:** High
- **Affected artifacts:** Project State Rules, Release Rules, `project.json`, and final release checklist
- **Finding:** The Release Rules expressly govern SGK policy versions, which are published as a non-runtime distribution. The canonical release state defines `released` only as deployed and recorded, while the approved SGK procedure uses publication or distribution and may correctly retain production state `not-released` because no runtime production environment exists.
- **Impact:** SGK cannot record its own repository distribution release without either misusing “deployed” or inventing an undocumented state mapping.
- **Required disposition:** **NOW**
- **Minimal correction:** Define `released` as published or deployed, as applicable, and explicitly allow a non-runtime distribution to remain `production.state = not-released` while recording its distribution baseline. Preserve runtime deployment and operational-baseline requirements for software services.
- **Decision owner:** Governance and release authorities
- **Status:** `closed` — see [remediation and owner-closeout evidence](09-final-audit-remediation.md#finding-sgk-018--non-runtime-distribution-release)

### FINDING-SGK-019 — Pull-request preflight omits the current production baseline

- **Type:** Required-evidence omission
- **Severity:** Medium
- **Affected artifact:** `.github/pull_request_template.md`
- **Finding:** The approved work-identity preflight requires development identity, target release, candidate identity when present, and current production baseline. The pull-request template lists only development, target, and candidate identities.
- **Impact:** Retained pull-request evidence may not demonstrate which production baseline the change was assessed against.
- **Required disposition:** **NOW**
- **Minimal correction:** Add current production baseline to the existing preflight field; do not add a new template.
- **Decision owner:** Governance and development authorities
- **Status:** `closed` — see [remediation and owner-closeout evidence](09-final-audit-remediation.md#finding-sgk-019--pull-request-production-baseline)

### FINDING-SGK-020 — Repository Word artifact has unresolved provenance

- **Type:** Controlled-source and release-packaging ambiguity
- **Severity:** Medium
- **Affected artifact:** `SDLC & Deliverance Governance Framework.docx`
- **Finding:** The repository tracks a Word document whose name and bytes differ from the attached authoritative `AI-Assisted_SDLC_Framework.docx`. The tracked file's SHA-256 digest is `123c8d5f99aae49e18ddd2336b7d2831d5e72c5d14eabdf701a761e676a0b086`; the authoritative source digest is `18fb3a12ef7558cd94cd1fa5954c408cf859a9b861879bdece20f95092260ac6`. The tracked file broadly follows the same chapter structure but is not identified by `project.json` as the controlled authoritative source or an approved derivative.
- **Impact:** A developer cloning the template could reasonably treat the unclassified repository document as authoritative, creating competing policy sources.
- **Required disposition:** **NOW**
- **Minimal correction:** Before final packaging, record the file's provenance and authority and decide whether to retain it as a clearly labeled derivative or exclude it from the SGK distribution. Do not edit, replace, or remove the Word artifact without explicit owner authorization.
- **Decision owner:** SGK owner and organizational SDLC/records authority as applicable
- **Status:** `closed` — the retained non-authoritative derivative disposition and owner closeout are recorded in [remediation evidence](09-final-audit-remediation.md#finding-sgk-020--word-artifact-provenance)

## Controls that passed

- The locked eight-level artifact hierarchy is consistent across the README, Constitution, Governance Rules, and bootstrap prompt.
- Product and architecture authority boundaries are coherent; architecture may constrain implementation but may not silently redefine approved product scope.
- City adoption remains separate from SGK repository distribution, tagging, or release.
- QA is a distinct accountable function. The delegated **QA and Testing Reviewer** supplies evidence but cannot satisfy the QA gate by itself.
- Lifecycle stage, work status, blocking state, health, plan comparison, progress, gate state, finding state, release state, and production state remain explicitly distinct.
- The work-identity preflight correctly reads actor/function and authority from controlled state rather than inferring identity from task wording.
- Semantic Versioning, Conventional Commits, immutable version/tag/artifact rules, build-once promotion, and the distinction between change class and version impact are directionally consistent with industry practice.
- Security rules cover least privilege, authorization boundaries, secrets, sensitive data, external AI/tool use, supply-chain risk, delegated context, findings, and accountable risk acceptance.
- Operations and evolution have an accountable owner, production-baseline, monitoring, incident, recovery, maintenance, feedback, and controlled-return model.
- Stakeholder and project-management views derive from one canonical state model rather than creating role-specific truth.
- The bootstrap remains tool-neutral and initializes Git, rules, state, schema validation, security posture, a ready-work boundary, and bounded subagent roles.
- FC-001 remains FUTURE. No enforcement software or universal CI/CD workflow was added.

## Validation evidence

The following bullets record the original audit reproduction against schema 2.0.0. The post-remediation validation, including schema 3.0.0 positive and negative release-state cases, is in [Final-Audit Remediation — Findings 13–20](09-final-audit-remediation.md#combined-validation).

- `project.json` parses as JSON.
- `project.json` passes JSON Schema Draft 2020-12 validation with `ajv-cli` 5.0.0, `ajv-formats` 3.0.1, strict mode, and standard union-type support.
- Five established negative cases correctly reject: noncanonical work status, unexpected fields, a satisfied gate without evidence, lifecycle/phase mismatch, and completed authorized work without approved readiness.
- A deliberately invalid candidate tuple incorrectly passes the current schema. That reproduced result is the evidence for `FINDING-SGK-014`; it does not invalidate the schema validator's structural pass for the current `planned` record.
- The schema digest remains `sha256:1efc70552dcd0393b9ee6af576dd895382d7047ce295a95f5c7339762f94d404`.
- All local links in the 26 scoped Markdown files resolve.
- No developer-specific absolute path appears in the tracked SGK Markdown or JSON artifacts.
- Repository whitespace checks pass, and unrelated untracked files remain untouched.

## Future-consideration decision

At the time of the audit, no new Future Consideration was required for Findings 13–20; they correct contradictions or omissions in already-approved v1.0 behavior and therefore belong in the current SGK closeout. During remediation validation, optional support for standardized non-SemVer schema profiles was separately recorded as `FC-008 — FUTURE` without expanding v1.0.

Existing boundaries remain unchanged:

- `FC-001 — Automated Governance Enforcement`: **FUTURE**
- `FC-002 — Tool-Specific Governance Adapters`: **FUTURE**
- `FC-003 — Mechanical GitHub Branch Protection`: **FUTURE**
- `FC-004 — AI-Assisted Development Training and Onboarding`: **FUTURE**, after full SGK completion
- `FC-005 — BuildTracker SGK Operating-Model Integration`: **FUTURE** and a separate effort
- `FC-006 — System Retirement and Decommissioning Lifecycle`: **FUTURE**
- `FC-007 — Executable project.json Schema and Validation`: **NOW**, implemented; Finding 14's approved correction advances the current contract to schema 3.0.0
- `FC-008 — Standard Alternative Versioning Schema Profiles`: **FUTURE**; schema 3.0.0 remains the standardized SemVer profile

## Owner closeout result

On 2026-09-09T15:42:04-06:00, the SGK owner, acting only as SGK content and governance authority for this remediation closeout, verified the recorded remediation at Git revision `09c7e34d5c218266084580e6caba5342dcd68dcc`, accepted the bounded `1.0.0-dev.6` remediation change set as an accepted development revision, and administratively closed `FINDING-SGK-013` through `FINDING-SGK-020`.

This decision does not approve or waive a specialist gate, accept risk, authorize a pull request, merge, candidate, tag, artifact, publication or release, establish a distribution or production baseline, or approve, adopt, or make SGK effective as City policy. Each later action remains separately controlled.
