# SGK v1.0 Review Package

## Purpose

This package contains the SGK v1.0 policy and operating-model review record. The owner approved and closed Findings 1–12, approved all NOW dispositions for Findings 13–20, and directed their bounded remediation. On 2026-09-09, the owner verified the completed corrections, accepted `1.0.0-dev.6`, and administratively closed Findings 13–20. The authoritative Word framework has not been edited.

The canonical project-state model is approved and incorporated. Stage 7 repository integration is complete. Finding 21 is resolved, Findings 22–28 are owner-closed, and the SGK distribution is classified `Public`. The Enterprise AI Manager subsequently authorized the publication-review build and directed CISO/Legal consultation to continue separately, not as a build blocker. The current edition is `1.0.0-dev.8`; exact final-release decisions remain pending. See [publication closeout and evidence](12-publication-closeout.md).

## Review status

| Sequence | Review document | Recommendation | Status |
|---|---|---|---|
| 1 | [AI Agent Delegation and Subagent Operating Model](01-ai-agent-delegation-proposal.md) | NOW | Incorporated, approved, and closed |
| 2 | [City Policy Authority and Adoption Controls](02-city-policy-readiness-proposal.md) | NOW | Incorporated, approved, and closed |
| 3 | [Lifecycle Operating Controls](03-lifecycle-operating-controls-proposal.md) | NOW | Incorporated, approved, and closed |
| 4 | [`project.json` Data Contract Alignment](04-project-state-data-contract-proposal.md) | NOW | Closed and accepted |
| 5 | [Cross-Document Readiness Audit](05-cross-document-readiness-audit.md) | Resolve before v1.0 | Findings 1–12 closed |
| 6 | [Final Incorporation and Release Checklist](06-final-incorporation-and-release-checklist.md) | NOW | Stage 7 complete; publication-review build authorized; immutable final release pending |
| 7 | [Finding 12 — Candidate-to-Final Identity Procedure](07-candidate-to-final-identity-proposal.md) | NOW | Incorporated and owner-closed |
| 8 | [Final Independent Audit](08-final-sgk-audit.md) | Resolve before v1.0 | Complete; Findings 13–20 remediated and owner-closed |
| 9 | [Final-Audit Remediation — Findings 13–20](09-final-audit-remediation.md) | NOW | Accepted and owner-closed |
| 10 | [Security and Privacy Readiness Review](10-security-privacy-readiness-review.md) | Resolve before v1.0 | Finding 21 resolved; Findings 22–28 closed; Public classification approved; exact-release gate pending owner review; consultation separate |
| 11 | [CISO and Legal Consultation Package](11-security-privacy-consultation-package.md) | NOW | Owner approved and bound to content revision `1e59d4eb8eb3135888570465e6fd1f6f47c36580`; not issued |
| 12 | [Publication Closeout and Editorial Review](12-publication-closeout.md) | NOW | Full handbook and private review site published with search and linked references; owner edition review next |

## Approved and incorporated decisions

### AI delegation

- Delegation distributes work but not accountability or approval authority.
- Every subagent receives a bounded charter and returns a standard handoff.
- Read-only is the bootstrap default.
- Standard concurrency is no more than three subagents and one delegation level.
- Shared-file integration belongs to the primary agent.
- The standard testing role is named **QA and Testing Reviewer**. It provides evidence but never satisfies the accountable QA gate by itself.

### City policy readiness

- SGK becomes the operational standard for covered City software work only through formal City adoption.
- The distribution records policy owner, approval, applicability, effective/review dates, conformance, tailoring, and exception authority.
- Projects identify applicable legal, records, privacy, accessibility, security, procurement, and operational obligations without SGK inventing local values.
- Every project assigns accountable product, technical, review, release, and operations functions.
- Uppercase normative terms use the standard BCP 14 meanings.

### Lifecycle completion

- Idea, Discovery, Product Definition, roadmap planning, sprint readiness, specialist review, prototype, readiness, operations, and evolution receive explicit operating controls.
- Implementation begins at `ready`, not merely `approved`.
- Specialist applicability and decisions are scoped and evidenced.
- Add `70-operations.md` for Operations and Evolution.
- Keep system retirement under FC-006 FUTURE.

### Machine-readable state

- Align `project.json` to one documented data contract.
- Add a current authorized-work record.
- Replace function-keyed gates with stable, scoped gate records.
- Add authority, security, compliance, validation, environment, and documentation references.
- Replace undefined artifact state and align plan-comparison naming.
- Implement FC-007 executable schema and structural validation in v1.0; keep automated governance enforcement under FC-001 FUTURE.

### Final incorporation and release

- Incorporation, Word editing, Git/GitHub integration, merge, and release remain separately controlled actions.
- Human and AI contributors read and report work identity from controlled state; they do not infer it from task wording or switch personal identities to gain authority.
- The approved candidate and final tags resolve to the same source commit, and final publication promotes the same stored artifact bytes and digest without rebuilding.
- Detached candidate/release records and later state-only commits preserve exact revision and digest evidence without creating self-reference.
- An SGK `v1.0.0` distribution tag does not by itself approve or make SGK effective as City policy; formal City adoption is a separate recorded decision.
- The approved proposals are incorporated first and validated as a complete candidate.
- The authoritative Word framework is edited only with explicit authorization and render-based visual QA.
- SGK v1.0 release requires its own recorded release authorization.
- Training/onboarding and BuildTracker integration begin only after SGK approval.

## Audit result

The Section 5 audit found twelve material items. All twelve were incorporated and owner-closed:

1. Bootstrap authority-order conflict
2. Product/architecture conflict ambiguity
3. Security change-class conflict
4. Incomplete sprint readiness and state evidence
5. Incomplete `project.json` contract
6. Unscoped gate records
7. Undefined machine-readable state fields
8. Unresolvable external authority references
9. Partial AI/subagent governance
10. Missing Operations/Evolution rule coverage
11. Missing City policy administration
12. Undefined candidate-to-final version and source-identity procedure

The full evidence and remediation map are in [Cross-Document Readiness Audit](05-cross-document-readiness-audit.md).

The subsequent [Final Independent Audit](08-final-sgk-audit.md) found eight additional internal-consistency and release-readiness items, `FINDING-SGK-013` through `FINDING-SGK-020`. The owner approved all eight NOW dispositions, verified their implementation, accepted `1.0.0-dev.6`, and closed all eight findings. The [remediation record](09-final-audit-remediation.md) preserves the correction and closeout evidence. Release remains `planned` and unauthorized; the release gate remains `pending`.

The [Security and Privacy Readiness Review](10-security-privacy-readiness-review.md) identified Findings `FINDING-SGK-021` through `FINDING-SGK-028`. The Enterprise AI Manager approved and resolved Finding 21 by establishing the SGK authorization and consultation model and one combined pending security/privacy gate, then approved Findings 22–28 for bounded incorporation. Their controls and the complete official NIST appendix are incorporated in the current development revision. The Enterprise AI Manager accepted that exact remediation, administratively closed Findings 22–28, and classified the SGK distribution `Public` without authorizing publication. The repository remains unblocked; consultation and the gate decision remain pending.

## Completed and unchanged boundaries

- The canonical project-state model is approved.
- Versioning and release semantics are approved.
- FC-001 Automated Governance Enforcement remains FUTURE.
- FC-008 Standard Alternative Versioning Schema Profiles is FUTURE; schema 3.0.0 remains the standardized SemVer profile.
- Tool-specific adapters remain FUTURE.
- Training and onboarding remain after final SGK approval.
- BuildTracker implementation remains separate.
- The authoritative Word framework has not been edited. The differing tracked Word file is retained and explicitly labeled as a non-authoritative derivative.
- No workflow software, dashboard, CI/CD implementation, or enforcement automation was added.

## Owner closeout status

Findings 1–20 and 22–28 are closed. Finding 21 remains resolved and is not a blocker. The current development identity is `1.0.0-dev.8`. The owner authorized complete Word/PDF editions and an invited-reviewer website with suggestions and search. External publications are now linked rather than reproduced in those editions; the five original NIST PDFs remain controlled repository references.

The combined security/privacy and release gates still require exact-release evidence and the Enterprise AI Manager's decisions. CISO/Legal consultation proceeds separately under the owner's sequencing direction. No immutable `1.0.0` candidate, tag, final release, distribution baseline or effective City policy is implied by a review-site publication. Training/onboarding follows final SGK approval; BuildTracker remains separate. The historical audit and consultation records above preserve their original scopes and dates; [Section 12](12-publication-closeout.md) records the later publication authorization and current progress.
