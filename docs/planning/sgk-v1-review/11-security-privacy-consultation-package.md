# SGK v1.0 CISO and Legal Consultation Package

## Control

- **Record ID:** `SGK-REVIEW-11`
- **Status:** Approved and bound for consultation; not issued
- **Purpose:** Obtain documented CISO and Legal subject-matter input for the SGK v1.0 combined security/privacy gate
- **Owner and final SGK decision authority:** Enterprise AI Manager
- **Development version:** `1.0.0-dev.7`
- **Branch:** `codex/sgk-security-privacy-review`
- **Source baseline:** `c4a07916d3eef7d71b7ad5b84b004d6bb1f5ecd3`
- **Exact consultation revision:** `1e59d4eb8eb3135888570465e6fd1f6f47c36580`
- **Distribution classification:** `Public`; publication remains unauthorized
- **Target release:** `1.0.0`
- **Response requested by:** Enterprise AI Manager to set before issue
- **Prepared:** 2026-09-10

This is a one-time consultation record for SGK v1.0, not a reusable template, automated workflow, release authorization, or City policy-adoption record.

## Owner approval

- **Decision ID:** `DEC-SGK-CONSULTATION-PACKAGE-APPROVAL-001`
- **Decision:** Approve this package for controlled content commit and revision binding before issue.
- **Decided by:** Enterprise AI Manager (SGK owner and final approval authority)
- **Decided at:** 2026-09-10T17:17:37-06:00
- **Authorized effect:** Establish an immutable consultation-content revision, bind this cover record and `project.json` to that exact revision in a subsequent state-only commit, and prepare the approved package for transmission through an approved City channel.
- **No implied effect:** This approval does not issue the package, record CISO or Legal consultation, satisfy or waive the combined security/privacy gate, authorize publication, begin Stage 8, or authorize a candidate, tag, artifact, baseline, release, training/onboarding deliverable, or BuildTracker change.

## Revision binding

- **Normative consultation-content revision:** `1e59d4eb8eb3135888570465e6fd1f6f47c36580`
- **Content tree:** `923f3a064cc185fb38512d7103cb014130ee9124`
- **Binding method:** This cover record and `project.json` were updated in a later state-only commit so the immutable content commit could be identified without creating a self-referential hash.
- **Reviewer instruction:** Review and identify `1e59d4eb8eb3135888570465e6fd1f6f47c36580` in every response. The later binding commit is administrative evidence and is not the normative review revision.

## Issue prerequisites

Before sending this package:

1. [x] the Enterprise AI Manager approves the package text;
2. [x] the reviewed SGK files, this package, and the approval state are committed as one immutable consultation-content revision;
3. [x] a subsequent state-only binding commit records that full content-commit identifier in this cover record and `project.json` without changing the normative review content;
4. [ ] the request and transmittal identify the content commit—not the later binding commit—as the exact consultation revision;
5. [ ] recipients receive approved access to that exact content revision and the complete NIST appendix; and
6. [ ] no material change is made during consultation without identifying a new content revision and renewing affected review.

The binding commit is an administrative cover and project-state record. The normative consultation scope is the exact immutable content commit identified by the bound package.

A response that does not identify the reviewed revision is advisory input but is insufficient evidence for the release-scoped gate.

## Executive summary

The SDLC Governance Kit (SGK) is a small, tool-neutral development operating system intended to establish consistent governance for human and AI-assisted software delivery. It defines authority, project state, change classification, architecture and product boundaries, secure development, testing, versioning, release, operations, traceability, and evidence requirements.

The Enterprise AI Manager has approved the following SGK v1.0 security/privacy baseline:

1. NIST Cybersecurity Framework 2.0;
2. NIST SP 800-218, Secure Software Development Framework 1.1;
3. NIST Privacy Framework 1.0;
4. NIST SP 800-218A as a mandatory project applicability assessment, with applicable practices required for delivered AI models or systems; and
5. NIST SP 800-204D as a mandatory project applicability assessment, with applicable practices required for software supply-chain and CI/CD systems.

Complete official copies are included in [`docs/appendices/nist/`](../../appendices/nist/README.md), with controlled SHA-256 digests. SGK operationalizes the applicable principles but does not claim that repository adoption alone proves NIST compliance.

## Decisions already made

- The Enterprise AI Manager is the accountable authority for SGK content, security/privacy disposition, exceptions and risk decisions within assigned authority, release-candidate acceptance, and final SGK distribution authorization.
- The Enterprise AI Manager consults the CISO on material cybersecurity matters and Legal on material privacy, legal, records, regulatory, or disclosure matters. Consultation informs but does not transfer final SGK authority unless controlling law or formally adopted City policy requires concurrence or assigns the decision elsewhere.
- SGK uses one combined release-scoped security/privacy gate.
- Findings 22–28 are remediated, owner-accepted, and closed. Finding 21, which established the authority and gate model, remains resolved.
- The SGK distribution is classified `Public`; that classification does not authorize publication.
- The security/privacy and release gates remain `pending`.
- Stage 8, candidate creation, tagging, distribution-artifact creation, publication, release, formal City adoption, training/onboarding, and BuildTracker implementation remain unauthorized.

## Requested consultation outcome

For your assigned subject matter, select one response and explain any conditions or findings:

- **No material concern:** No material issue identified for the exact reviewed revision.
- **Support with conditions:** No blocking objection if the stated conditions are completed and evidenced.
- **Material objection:** A material issue must be resolved, accepted by proper authority, or otherwise dispositioned before the combined gate can be satisfied.
- **Concurrence required:** Identify the controlling authority that requires concurrence and the basis.
- **Unable to assess:** Identify missing information, access, expertise, or timing and the next responsible action.

Silence or lack of response is not concurrence, approval, or gate satisfaction.

## CISO consultation scope

Please review and identify any material cybersecurity gap, objection, condition, required concurrence, or stricter City requirement concerning:

- completeness and appropriateness of the five-publication NIST baseline and applicability model;
- the `Public` distribution classification from a cybersecurity perspective;
- governance, accountability, security-risk analysis, threat-model triggers, and risk/exception boundaries;
- development environment, repository, identity, authentication, least privilege, access review, secrets, source protection, and AI-assisted-development controls;
- dependency/component inventory, SBOM applicability, source integrity, vulnerability status, provenance, attestation, build, artifact, and CI/CD supply-chain controls;
- minimum security-verification categories and specialist evidence;
- vulnerability intake, severity, prioritization, mitigation/remediation, monitoring, disclosure, incident, recovery, and recurrence-prevention requirements; and
- release blocking, gate evidence, immutable release identity, and separation of pipeline execution from release authority.

## Legal consultation scope

Please review and identify any material privacy, legal, records, regulatory, disclosure, policy-administration, or required-concurrence issue concerning:

- the NIST Privacy Framework baseline and privacy-impact-assessment triggers;
- purpose and authority, necessity, proportionality, minimization, accuracy, inference/linkage, access, sharing, retention, deletion, and secondary-use controls;
- notices, consent, choice, access, correction, appeal, redress, or other individual-facing obligations when applicable;
- AI services, external transmission, third parties, vendors, records, licensing, intellectual property, disclosure, and publication boundaries;
- the `Public` distribution classification from privacy, records, disclosure, and legal perspectives;
- the distinction between an SGK distribution release and formal City policy adoption or effective status; and
- wording that preserves applicable law and formally adopted City policy as controlling and avoids inventing local legal conclusions, classifications, rights, schedules, or authorities.

## Materials for review

Review the exact consultation revision of:

- [`GOVERNANCE.md`](../../../GOVERNANCE.md)
- [Security Rules](../../../.governance/rules/50-security.md)
- [Architecture Rules](../../../.governance/rules/10-architecture.md)
- [Product Rules](../../../.governance/rules/20-product.md)
- [Development Rules](../../../.governance/rules/30-development.md)
- [Testing Rules](../../../.governance/rules/40-testing.md)
- [Release and Versioning Rules](../../../.governance/rules/60-release.md)
- [Operations and Evolution Rules](../../../.governance/rules/70-operations.md)
- [Project Bootstrap Prompt](../../bootstrap/project-bootstrap-prompt.md)
- [Security and Privacy Readiness Review](10-security-privacy-readiness-review.md)
- [Controlled NIST Appendix](../../appendices/nist/README.md)
- [`project.json`](../../../project.json)

Provide repository access or transmit copies only through an approved City channel. Do not include credentials, vulnerability details, protected system information, personal information, or other content inconsistent with the approved distribution classification.

## CISO response record

- **Reviewer name/title:**
- **Function/office:** CISO / Information Security
- **Response date:**
- **Exact revision reviewed:**
- **Scope reviewed:**
- **Outcome:** No material concern | Support with conditions | Material objection | Concurrence required | Unable to assess
- **Findings or conditions:**
- **Controlling City policy or authority references:**
- **Required action and owner:**
- **Evidence location:**
- **Additional comments:**

## Legal response record

- **Reviewer name/title:**
- **Function/office:** Legal
- **Response date:**
- **Exact revision reviewed:**
- **Scope reviewed:**
- **Outcome:** No material concern | Support with conditions | Material objection | Concurrence required | Unable to assess
- **Findings or conditions:**
- **Controlling law, City policy, records, privacy, or authority references:**
- **Required action and owner:**
- **Evidence location:**
- **Additional comments:**

## Enterprise AI Manager disposition

After both responses are recorded, the Enterprise AI Manager documents for each finding, condition, or recommendation:

- accepted and incorporated;
- accepted with a different implementation and rationale;
- not incorporated, with authority and evidence-based rationale;
- returned for clarification;
- recorded as a new finding, exception, or risk decision; or
- deferred to formal City policy adoption because it does not affect SGK distribution readiness.

Material revisions require renewed review by each materially affected consulted function. Consultation completion does not itself satisfy the combined security/privacy gate; the Enterprise AI Manager makes and records that separate decision for the exact release scope.

## Suggested transmittal message

**Subject:** Consultation requested — SDLC Governance Kit v1.0 security and privacy baseline

I am requesting your subject-matter review of the SDLC Governance Kit v1.0 at the exact revision identified in the attached consultation package. The package separates the CISO and Legal scopes and identifies the specific outcome and evidence requested.

This is consultation supporting my final SGK security/privacy disposition as Enterprise AI Manager. It is not a request to authorize release or formal City policy adoption. Please identify any material concern, condition, required concurrence, stricter City requirement, or inability to assess, and ensure your response identifies the exact revision reviewed.

Please return your response through the approved City channel by the date shown in the package.

## Completion condition

Consultation is complete only when attributable CISO and Legal responses identify the exact revision reviewed, the Enterprise AI Manager records the disposition of every material response, resulting changes are validated and re-reviewed when necessary, and the evidence is linked to the pending combined security/privacy gate.
