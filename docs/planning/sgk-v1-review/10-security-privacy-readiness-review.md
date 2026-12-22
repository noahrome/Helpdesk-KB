# SGK v1.0 Security and Privacy Readiness Review

## Control

- **Review ID:** `SGK-REVIEW-10`
- **Status:** Finding 21 resolved; Findings 22–28 closed; Public classification approved; combined gate pending consultation and final evidence review
- **Review type:** Advisory policy and control-gap assessment
- **Source baseline:** `c4a07916d3eef7d71b7ad5b84b004d6bb1f5ecd3`
- **Development version:** `1.0.0-dev.7`
- **Target release:** `1.0.0`
- **Change class:** `C3` for the review; any approved security-sensitive implementation is classified separately and may be `C4`
- **Prepared:** 2026-09-10
- **Prepared by:** AI development/audit function for the SGK owner
- **Decision authority:** Enterprise AI Manager for all SGK authorizations for SGK itself, with required CISO, Legal, and other City subject-matter consultation when materially applicable

This review does not satisfy a security or privacy gate. It identifies strengths, gaps, dispositions, and the controls required before release-candidate preparation. Finding 21 is approved and resolved. The Enterprise AI Manager approved Findings 22 through 28 as a bounded `NOW` remediation batch and subsequently accepted the exact remediation revision and administratively closed those findings. Classification, consultation, and the combined gate decision remain separate.

PR #2 was merged as `c4a07916d3eef7d71b7ad5b84b004d6bb1f5ecd3`. The group-review draft was completed and approved with no additional comments. Those events close the prior content-review step; they do not supply the missing security/privacy authority, evidence, or release decision.

## Scope and stop boundary

Reviewed:

- `GOVERNANCE.md`;
- `.governance/rules/10-architecture.md`;
- `.governance/rules/20-product.md`;
- `.governance/rules/30-development.md`;
- `.governance/rules/40-testing.md`;
- `.governance/rules/50-security.md`;
- `.governance/rules/60-release.md`;
- `.governance/rules/70-operations.md`;
- `project.json` and Schema 3.0.0;
- the project bootstrap prompt, sprint template, and pull-request template; and
- current authoritative industry guidance relevant to a tool-neutral municipal secure-development policy.

Not performed:

- no penetration test, source-code vulnerability scan, secret scan, dependency scan, infrastructure assessment, or City-system assessment;
- no legal conclusion, City data classification, privacy determination, records determination, or risk acceptance;
- no gate satisfaction, waiver, release candidate, tag, distribution artifact, publication, release, or City adoption; and
- no CI/CD workflow, dashboard, enforcement software, or new template.

The Enterprise AI Manager expressly authorized Findings 22 through 28 as a bounded remediation batch and directed all five NIST publications to be included in full in the appendix. A pending review or gate is not a work blocker while consultation and responsible review can continue. Stop before Stage 8, candidate creation, publication, release, or City adoption unless separately authorized.

## Standards basis

The comparison uses current, authoritative, tool-neutral sources:

- [NIST SP 800-218, Secure Software Development Framework (SSDF) 1.1](https://csrc.nist.gov/pubs/sp/800/218/final) — final guidance for integrating secure-development practices into an SDLC.
- [NIST SP 800-218A, Secure Software Development Practices for Generative AI and Dual-Use Foundation Models](https://csrc.nist.gov/pubs/sp/800/218/a/final) — the final SSDF community profile for AI model development, used with SSDF 1.1 when the project develops, integrates, or acquires applicable AI systems.
- [NIST Cybersecurity Framework 2.0](https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final) — organization-level cybersecurity risk outcomes across Govern, Identify, Protect, Detect, Respond, and Recover.
- [NIST Privacy Framework 1.0](https://csrc.nist.gov/pubs/cswp/10/nist-privacy-framework-version-10/final) — the current final privacy-risk-management framework. Privacy Framework 1.1 remains an initial public draft and is not treated here as a final baseline.
- [NIST SP 800-204D](https://csrc.nist.gov/pubs/sp/800/204/d/final) — final guidance for integrating software-supply-chain security into DevSecOps CI/CD pipelines.

These publications are reference standards, not automatically binding City policy. The authorized City function must select the controlling City and project baselines and identify any required crosswalk, profile, or equivalent standard.

## Existing strengths to preserve

The current SGK already establishes a strong policy foundation:

1. Security applies throughout the lifecycle rather than only at release.
2. Identity, authorization, sensitive-data handling, trust-boundary, major-control, and material attack-surface changes default to `C4`.
3. Least privilege, deny-by-default authorization, server-side enforcement, input validation, output encoding, data protection, safe failure, and auditability are required.
4. Secrets and sensitive data are prohibited in source, prompts, fixtures, logs, screenshots, examples, and release artifacts unless specifically authorized and protected.
5. AI services, models, tools, plugins, connectors, data, and external transmission require approval for the applicable purpose and classification.
6. Delegated context and permissions must be minimized; tool capability does not create authority.
7. Implementers and AI agents cannot accept material security/privacy risk, approve exceptions, satisfy their own gate, or authorize a release.
8. Security findings, escalation, compensating controls, exception expiry, and release blocking are recognized.
9. Product and architecture rules require data-use, classification, retention, external-obligation, dependency, and trust-boundary considerations.
10. Testing rules require risk-based security/privacy coverage and treat test results as evidence rather than approval.
11. Release rules separate candidate acceptance, release authorization, immutable identity, artifact integrity, publication, distribution baseline, and production state.
12. Operations rules retain incident, vulnerability, recovery, maintenance, monitoring, and controlled lifecycle-return responsibilities.

The findings below tighten missing evidence and operating requirements. They do not replace these controls.

## Findings summary

| ID | Finding | Severity | Recommended disposition | Release effect |
|---|---|---|---|---|
| `FINDING-SGK-021` | Accountable security/privacy authority and gate are not established | Blocking at discovery | `NOW — IMPLEMENTED` | Resolved; combined gate remains pending |
| `FINDING-SGK-022` | No approved security/privacy baseline or standards profile is referenced | High | `NOW` | Blocks security/privacy gate satisfaction |
| `FINDING-SGK-023` | Threat, attack-surface, data-flow, and privacy-risk assessment triggers are incomplete | High | `NOW` | Required correction before candidate freeze |
| `FINDING-SGK-024` | Secure development environment and AI-assisted-development safeguards need explicit minimum outcomes | High | `NOW` | Required correction before candidate freeze |
| `FINDING-SGK-025` | Software supply-chain inventory, provenance, and SBOM applicability are not explicit | High | `NOW` | Required release-readiness evidence |
| `FINDING-SGK-026` | The risk-based security verification plan lacks minimum evidence categories | High | `NOW` | Required correction before candidate freeze |
| `FINDING-SGK-027` | Vulnerability intake, prioritization, remediation, disclosure, and root-cause requirements are incomplete | High | `NOW` | Required correction before candidate freeze |
| `FINDING-SGK-028` | Privacy engineering and impact-assessment requirements are not explicit enough for City adoption | High | `NOW` | Required correction before candidate freeze |

No new automation, workflow, dashboard, enforcement service, or standalone template is recommended. The bounded remediation can be made in the existing Constitution, rules, bootstrap prompt, sprint/PR templates, and `project.json` state.

## FINDING-SGK-021 — Accountable authority and gate are not established

### Owner disposition

- **Decision ID:** `DEC-SGK-FINDING-021-DISPOSITION`
- **Decision:** Approve the Finding 21 recommendation and disposition it as `NOW`.
- **Decided by:** Enterprise AI Manager (SGK owner and accountable approval authority)
- **Decided at:** 2026-09-10T11:29:33-06:00
- **Finding state:** `resolved`; the approved authority model is incorporated and structurally validated, while the combined security/privacy gate correctly remains `pending`
- **Authorized effect:** Prepare one combined SGK security/privacy gate owned by the Enterprise AI Manager, with documented CISO and Legal consultation when their subject matter is implicated.
- **Preserved boundary:** This decision does not satisfy or waive the security/privacy gate, accept a specific risk or exception, authorize Stage 8, or authorize a candidate, tag, artifact, publication, release, or City adoption.

### Owner authority clarification and proposed controlling wording

The SGK owner subsequently identified the **Enterprise AI Manager** as the accountable final authorization authority for SGK itself. The Enterprise AI Manager consults the CISO and Legal when their subject matter is implicated, but the SGK authorization decision remains with the Enterprise AI Manager unless applicable law or a higher City policy expressly requires another authority's concurrence or assigns that decision elsewhere.

Controlling wording incorporated into the controlled SGK artifacts:

> The Enterprise AI Manager is the accountable approval authority for all authorizations made under the SDLC Governance Kit for the SGK itself, including SGK content, security and privacy disposition, SGK exceptions and risk decisions within the Enterprise AI Manager's assigned authority, release-candidate acceptance, and final authorization of the SGK distribution. The Enterprise AI Manager MUST consult the CISO on material cybersecurity matters, Legal on material privacy, legal, records, regulatory, or disclosure matters, and other City subject-matter authorities when their assigned responsibilities are materially implicated. Material consultation and its disposition MUST be recorded. Consultation informs the decision and does not transfer final SGK authorization authority. Applicable law or formally adopted City policy that requires concurrence or assigns a decision to another authority remains controlling.

This assignment governs the SGK policy and distribution. It does not automatically make the Enterprise AI Manager the product, architecture, QA, security, release, or operations authority for every project that adopts SGK. Each adopting project MUST assign its operational decision authorities through controlled project state and applicable City policy.

Under this model, SGK v1.0 uses one combined security/privacy gate owned by the Enterprise AI Manager. The gate remains `pending` until the review evidence is complete and required CISO and Legal consultation is recorded. Advice from a consulted function is not itself gate satisfaction, risk acceptance, candidate acceptance, or release authorization.

### Baseline evidence before the owner decision

At the review baseline, `project.json` recorded:

- `authorities.securityPrivacy.accountableParty = "security and privacy authority"`;
- `authorities.securityPrivacy.effectiveAt = null`;
- no authority evidence;
- `security.classification = null`;
- `security.classificationAuthority = null`;
- `security.baselineReference = null`;
- `security.reviewState = "pending"`; and
- no security or privacy gate in the `gates` collection for target release `1.0.0`.

Before the owner clarification, the repository identified the SGK owner as the content approval authority but did not expressly assign SGK security/privacy disposition, exception, risk-acceptance, candidate-acceptance, and distribution-authorization responsibility to that role.

### Risk

Before the owner clarification, no accountable party was identified who could determine applicability, select the baseline, assign classification, accept security/privacy evidence, disposition risk, or satisfy the release-scoped gate. The owner has now identified the Enterprise AI Manager as that accountable SGK authority. The remaining risk is that the controlling artifacts and release-scoped gate do not yet record the decision, consultation requirements, or evidence path.

### Recommendation

Disposition: `NOW`.

1. Identify the accountable security/privacy authority by controlled organizational function, office, or specifically authorized person. **Decided: Enterprise AI Manager.**
2. Record decision scope, effective date, authority evidence, consultation requirements, and any required separation of duties. **Implemented.**
3. Decide whether security and privacy use one combined gate or distinct gates. **Decided: one combined gate.**
4. Add the target-release gate record in `project.json` with state `pending` until evidence is presented. **Implemented; gate remains pending.**
5. Do not set a gate to `satisfied`, `not-required`, or `waived` without the accountable authority's recorded decision and evidence.

### Decision and implementation status

The Enterprise AI Manager is the SGK owner and accountable authority for the combined SGK security/privacy review and gate. The Enterprise AI Manager will consult the CISO and Legal, and other City subject-matter authorities when applicable, while retaining final SGK authorization authority subject to controlling law and formally adopted City policy.

Finding 21 is incorporated in:

- `README.md`;
- `GOVERNANCE.md`;
- `.governance/rules/00-governance.md`;
- `.governance/rules/50-security.md`;
- `.governance/rules/60-release.md`;
- `docs/bootstrap/project-bootstrap-prompt.md`; and
- `project.json`.

`project.json` now identifies the Enterprise AI Manager's authority and organizational-assignment basis, records the consultation model, creates one combined release-scoped security/privacy gate in `pending` state, preserves `blocking.isBlocked = false`, and advances the development identity to `1.0.0-dev.7`. The file passed strict JSON Schema Draft 2020-12 validation against Schema 3.0.0 using `ajv-cli` 5.0.0 and `ajv-formats` 3.0.1. The gate is not satisfied, no risk or exception is accepted, and no Stage 8 or release action is authorized by this decision.

## FINDING-SGK-022 — Security/privacy baseline is not identified

### Evidence

At the review baseline, the Security Rules stated sound general outcomes, but `security.baselineReference` was null and the compliance record contained only the not-yet-assessed City-adoption entry. The repository did not identify the approved security baseline, privacy baseline, versions, applicability decision, or crosswalk that an adopting project must use.

### Risk

Different developers, vendors, and AI agents can implement the same high-level rule differently. Reviewers cannot determine which controls are required, what evidence is sufficient, or whether a project-specific omission is acceptable.

### Recommendation

Disposition: `NOW`.

- Use NIST CSF 2.0 as the organization-level risk-governance reference, NIST SSDF 1.1 as the secure-development reference, and NIST Privacy Framework 1.0 as the privacy-risk reference unless the accountable City authority selects an equivalent or stricter controlled baseline.
- Require every project to assess NIST SP 800-218A; apply its applicable practices when the project develops, integrates, or acquires an applicable AI model or AI system. AI-assisted coding alone does not make every project an AI-model-development project.
- Require each adopting project to record the selected authority, source, version, applicability, required profile or crosswalk, exceptions, and evidence location.
- Preserve City-specific policy, legal, classification, records, accessibility, procurement, and privacy decisions as controlled external inputs rather than inventing them in SGK.

### Proposed bounded changes

- Tighten `GOVERNANCE.md` Sections 7 and 17.
- Add baseline-selection and evidence requirements to `50-security.md`.
- Add the required baseline fields to the bootstrap prompt.
- Populate the SGK distribution's own `security.baselineReference` only after the accountable authority selects it.

## FINDING-SGK-023 — Risk-modeling triggers are incomplete

### Evidence

SGK requires product data analysis, architecture boundaries, C4 classification for high-risk changes, security review, and risk-based testing. It does not expressly require a threat model, attack-surface assessment, abuse-case analysis, data-flow review, or privacy-risk assessment for defined triggers.

NIST SSDF practice PW.1 calls for identifying security requirements and likely operational risks and using risk modeling such as threat modeling or attack-surface mapping. The current SGK can satisfy this outcome without prescribing one modeling notation or tool.

### Risk

Security and privacy concerns may be discovered only during final review. Material abuse paths, external data flows, authorization boundaries, third-party transmission, and privacy consequences may remain undocumented.

### Recommendation

Disposition: `NOW`.

Require proportionate security and privacy risk-model evidence for:

- every `C4` change;
- `C3` changes that materially affect trust boundaries, external interfaces, data flows, identity, authorization, sensitive data, AI services, or public exposure; and
- any lower-class change elevated by the accountable security/privacy function.

The record must identify system and data boundaries, assets, actors, entry points, trust transitions, misuse/abuse cases, threats or privacy problems, mitigations, residual risk, evidence, owner, and review decision. The accountable authority may record `not-required` with rationale for an inapplicable scope.

Use existing product, architecture, sprint, or decision artifacts. Do not create a mandatory new template in SGK v1.0.

## FINDING-SGK-024 — Secure development and AI-assisted-development outcomes need tightening

### Evidence

Current rules cover approved tools, least privilege, data minimization, external transmission, secret handling, AI delegation, version control, review, and immutable release identity. They do not expressly require a secured development environment and toolchain baseline covering repository administration, strong authentication, access review, environment separation, tool provenance, or suspicious-activity monitoring. They also do not state directly that AI-generated code, configuration, tests, commands, and dependency suggestions remain untrusted until reviewed and validated.

### Risk

An approved AI tool or repository account may still be overprivileged or misconfigured. Untrusted repository content, tool output, prompts, generated commands, plugins, or dependency suggestions could influence an agent to expose data, execute an unsafe action, or bypass authority.

### Recommendation

Disposition: `NOW`.

Add tool-neutral required outcomes:

- strong authentication and least-privilege access for source, build, artifact, secret, and deployment systems;
- attributable accounts, periodic access review, protected administrative actions, and prompt revocation;
- separation or controlled isolation of development, test, build, and production access proportionate to risk;
- approved toolchain and plugin/connector inventory with version, source, owner, permissions, data boundary, and update responsibility;
- review of untrusted instructions and repository content before an AI agent treats them as operational input;
- human or accountable automated verification of AI-generated code and configuration under the same security standard as human-authored work;
- explicit review before executing generated commands, transmitting data, changing accounts, publishing, or deploying; and
- monitoring and escalation appropriate to the development environment's risk.

Keep automated governance enforcement under `FC-001 — FUTURE` and GitHub branch-protection mechanics under `FC-003 — FUTURE`. Policy requirements remain binding without those automations.

## FINDING-SGK-025 — Supply-chain inventory and provenance are incomplete

### Evidence

SGK requires approved dependencies, material supply-chain and licensing review, provenance evidence, artifact identity, manifests, and SHA-256 digests. It does not expressly require an inventory of released components, dependency provenance, lock/resolution evidence, vulnerability status, or an SBOM applicability decision.

NIST SSDF 1.1 includes protecting releases and collecting provenance for release components. NIST SP 800-204D addresses software-supply-chain security in CI/CD. The requirement can remain proportional and tool-neutral.

### Risk

An organization may be unable to identify affected releases quickly when a dependency is compromised or a vulnerability is disclosed. A final artifact digest proves artifact identity but does not identify its components or their provenance.

### Recommendation

Disposition: `NOW`.

Require, as applicable:

- an inventory of direct and materially relevant transitive components;
- source, version, license, integrity/provenance, owner, and update responsibility;
- reproducible or recorded dependency resolution and approved repositories;
- vulnerability and malicious-package review appropriate to risk;
- an SBOM for releasable software, or a recorded `not-required` decision for non-runtime or inapplicable distributions;
- retention of the inventory/SBOM with the release evidence; and
- renewal when component or artifact content changes.

For the SGK document distribution, the security and release authorities may determine that an SBOM is not required, but that decision must be explicit and evidenced rather than inferred.

## FINDING-SGK-026 — Security verification minimums are not explicit

### Evidence

Testing Rules require relevant security checks, permissions/data-isolation testing, static analysis where appropriate, and recorded evidence. SGK does not require the security verification plan to consider a standardized minimum set of test categories.

### Risk

Projects can report “security testing passed” while omitting applicable checks. Reviewers may see inconsistent evidence across technologies and teams.

### Recommendation

Disposition: `NOW`.

Require every project or material change to assess and record the applicability of:

- secret detection;
- dependency and component vulnerability analysis;
- static code analysis;
- dynamic or interactive application testing;
- authorization and data-isolation negative tests;
- input, output, injection, and abuse-case tests;
- infrastructure-as-code, container, cloud, and configuration checks;
- artifact integrity and provenance verification;
- privacy and sensitive-data leakage checks; and
- manual specialist review where automation is insufficient.

The accountable function may mark a category `not-required` with rationale. Tools, thresholds, coverage, environment, limitations, findings, and evidence remain project-specific. CI evidence does not satisfy the security/privacy gate by itself.

## FINDING-SGK-027 — Vulnerability management and disclosure are incomplete

### Evidence

Current rules require findings, escalation, incident handling, remediation, security validation, and release. They do not require each adopting project to identify a vulnerability intake channel, severity method, remediation or mitigation expectations, coordinated-disclosure responsibilities, affected-user/vendor notification authority, recurring component monitoring, or root-cause review.

NIST SSDF practice RV addresses identifying residual vulnerabilities, disclosure policy, risk-based response, and root-cause analysis.

### Risk

After release, reporters and operators may not know where to report a vulnerability, how it will be prioritized, who can disclose it, or how quickly mitigation decisions must be made. Recurring causes may remain uncorrected.

### Recommendation

Disposition: `NOW`.

Require each adopting project to reference the organization's approved vulnerability-management and disclosure process and record:

- intake and emergency contacts;
- severity and prioritization method;
- response, mitigation, remediation, and escalation expectations;
- monitoring sources and review cadence;
- affected versions and current baselines;
- disclosure, regulatory, records, vendor, and user-notification decision owners;
- exception and risk-acceptance authority;
- validation and release path; and
- root-cause and recurrence-prevention review for material vulnerabilities.

SGK should require these fields but must not invent City-specific timelines, notification duties, or disclosure rules.

## FINDING-SGK-028 — Privacy engineering and impact assessment are incomplete

### Evidence

Product Rules require the project to identify what data is collected, generated, inferred, transmitted, stored, logged, shared, retained, and deleted, including purpose, ownership, authorized users, classification, and applicable privacy requirements. Security Rules require data protection and minimization of delegated and test context. The bootstrap prompt asks for classification and sensitive data.

The SGK does not explicitly require a privacy-risk or impact assessment decision when personal or sensitive information is involved, nor does it consistently require purpose limitation, collection minimization, inference risk, notice/choice/rights where applicable, third-party sharing, retention authority, or privacy validation evidence.

NIST's Privacy Framework treats privacy as enterprise risk management and distinguishes privacy risk from cybersecurity risk. A secure system can still create adverse privacy consequences.

### Risk

A project may protect data from unauthorized access while still collecting too much, using it beyond the approved purpose, creating harmful inferences, retaining it without authority, or failing to identify required notices and individual-facing obligations.

### Recommendation

Disposition: `NOW`.

Require a privacy applicability and impact-assessment decision during discovery and before architecture approval whenever the project collects, generates, infers, links, monitors, shares, or makes decisions using personal or sensitive information. The record should identify:

- purpose and authority for each material processing activity;
- necessity, proportionality, and data minimization;
- data subjects and reasonably foreseeable consequences;
- collection, inference, use, access, sharing, retention, deletion, and records obligations;
- notices, consent, choice, access, correction, appeal, or other rights when applicable;
- third parties, AI services, cross-boundary transmission, and secondary-use restrictions;
- technical and administrative mitigations;
- residual privacy risk and decision authority; and
- validation evidence and review date.

The accountable privacy/legal/records functions determine applicable City requirements. SGK must not invent legal conclusions, rights, retention periods, or approval authority.

## Recommended disposition and implementation order

The approved remediation batch used this bounded order:

1. Resolve `FINDING-SGK-021` by establishing the accountable authority and pending gate record.
2. Resolve `FINDING-SGK-022` by selecting or referencing the controlled security/privacy baseline.
3. Incorporate Findings 23–28 into existing artifacts only; do not add standalone templates or enforcement software.
4. Update `project.json` to record the authorized remediation work, finding states, evidence, security baseline, and gate state without implying satisfaction.
5. Validate JSON, Schema 3.0.0, links, identifiers, authority hierarchy, state boundaries, and cross-document consistency.
6. Present the exact remediation revision to the SGK owner and accountable security/privacy authority.
7. Only the accountable security/privacy authority may satisfy, waive, or mark the scoped gate not required.
8. Return for a separate owner decision before Stage 8. Do not create a candidate, tag, distribution artifact, or release during remediation.

## Completed checkpoint — Finding 21

The authority assignment is decided and implemented:

Record:

- accountable security and privacy authority: Enterprise AI Manager;
- review-gate model: one combined security/privacy gate;
- authority basis: Enterprise AI Manager organizational assignment and SGK owner declaration;
- consultation: CISO, Legal, and other City subject-matter authorities when materially applicable;
- dual-role handling: each decision identifies the function being exercised and records required consultation; consultation does not create independent approval or transfer authority; and
- risk and exception authority: Enterprise AI Manager within assigned authority, subject to controlling law and formally adopted City policy.

Finding 21 is `resolved` and is not a blocker. Findings 22 through 28 are owner-approved and `closed`. The combined gate and `security.reviewState` remain `pending` because the SGK distribution classification, required consultation, and final gate review are incomplete. Stage 8 remains separately unauthorized.

## Completed implementation checkpoint — Findings 22 through 28

### Owner disposition

- **Decision ID:** `DEC-SGK-FINDINGS-022-028-DISPOSITION`
- **Decision:** Approve all Findings 22–28 recommendations as `NOW`; integrate all five NIST references as day-one guidance and include complete official copies in the appendix.
- **Decided by:** Enterprise AI Manager (SGK owner and accountable approval authority)
- **Decided at:** 2026-09-10T14:23:13-06:00
- **Finding state:** `resolved` for Findings 22–28 after implementation and validation; administrative closure and gate satisfaction remain separate decisions
- **Preserved boundary:** No Stage 8, release candidate, tag, distribution artifact, publication, release, City adoption, workflow, dashboard, or automated enforcement is authorized.

### Approved baseline

Approve the following default SGK security/privacy reference profile:

- **NIST Cybersecurity Framework 2.0** for organization-level cybersecurity governance and risk outcomes;
- **NIST SP 800-218, SSDF 1.1** for secure software-development practices;
- **NIST Privacy Framework 1.0** for privacy-risk management;
- **NIST SP 800-218A** as a required project applicability assessment, with applicable practices mandatory when a project develops, integrates, or acquires an applicable AI model or AI system; and
- **NIST SP 800-204D** as a required project applicability assessment, with applicable supply-chain and CI/CD practices mandatory when those systems are used.

### Disposition

`NOW` — adopted as SGK's tool-neutral default reference baseline, subject to applicable law, formally adopted City policy, and any equivalent or stricter baseline selected by the Enterprise AI Manager after required consultation.

### Practical effect

This decision standardizes the starting point without claiming that SGK or an adopting project is automatically compliant with every control in every publication. Each adopting project must still record:

- which references and versions apply;
- the selected profile or crosswalk;
- project and data classification;
- City-specific policy and legal requirements;
- exceptions or equivalent controls;
- accountable authority and consultation; and
- evidence location and review date.

AI-assisted coding by itself does not trigger the delivered-system AI profile. The SP 800-218A applicability assessment is still required; its delivered-system practices apply when the project develops, integrates, or acquires an applicable AI model or AI system.

### Implemented bounded changes

- Incorporated the baseline, risk-modeling, secure-development, supply-chain, verification, vulnerability-management, privacy-engineering, AI, and operational principles in the existing Constitution, rule files, bootstrap prompt, sprint template, and pull-request template.
- Included unchanged official copies of all five publications in `docs/appendices/nist/` with official provenance, edition status, page counts, and controlled SHA-256 digests.
- Populated the SGK distribution's `security.baselineReference`, compliance references, authoritative appendix artifacts, decision record, validation evidence, and finding states in `project.json`.
- Kept the combined security/privacy gate `pending` until material CISO, Legal, and other applicable consultation is recorded and the Enterprise AI Manager reviews the exact evidence.
- Added no separate control template, schema version, workflow, dashboard, or enforcement mechanism. `FC-001` remains `FUTURE`.

### Finding-by-finding implementation map

| Finding | Implemented result | Primary controlled artifacts |
|---|---|---|
| `FINDING-SGK-022` | Adopted the five-publication baseline, mandatory applicability model, edition-control process, and complete appendix. | `GOVERNANCE.md`, `50-security.md`, `docs/appendices/nist/`, `project.json` |
| `FINDING-SGK-023` | Required proportionate security/privacy risk analysis and documented threat modeling for C4 and material C3 work. | `10-architecture.md`, `50-security.md`, bootstrap, sprint/PR records |
| `FINDING-SGK-024` | Required secured environments, attributable identity, strong authentication, least privilege, approved/provenanced inputs, and equal review of human- and AI-generated output. | `30-development.md`, `50-security.md`, PR checklist |
| `FINDING-SGK-025` | Required risk-based component inventory/SBOM decisions, source and artifact integrity, provenance/attestation, protected pipelines, and retained release evidence. | `10-architecture.md`, `50-security.md`, `60-release.md` |
| `FINDING-SGK-026` | Established a common security/privacy verification category set with accountable applicability decisions and evidence requirements. | `40-testing.md`, sprint template, bootstrap, PR checklist |
| `FINDING-SGK-027` | Required vulnerability intake, severity/prioritization, recurring monitoring, disclosure/notification responsibility, root-cause analysis, and recurrence prevention. | `50-security.md`, `70-operations.md`, bootstrap |
| `FINDING-SGK-028` | Required privacy applicability and impact decisions, purpose limitation, minimization, inference/linkage review, retention/deletion authority, individual-facing obligations when applicable, and residual-risk evidence. | `20-product.md`, `10-architecture.md`, `50-security.md`, testing and sprint controls |

### Validation result

At `2026-09-10T14:40:08-06:00`:

- `project.json` passed strict JSON Schema Draft 2020-12 validation against SGK Schema 3.0.0 using `ajv-cli` 5.0.0 and `ajv-formats` 3.0.1;
- all five official appendix PDFs passed their recorded SHA-256 checks;
- all pages in all five PDFs opened and yielded text through `pypdf`, and each cover was rendered and visually inspected;
- scoped local Markdown links resolved, project-state IDs were unique, and `git diff --check` passed; and
- governance remained unblocked, the security/privacy and release gates remained `pending`, release remained `planned`, candidate and final identities remained `null`, no release tag was created, and no distribution or production baseline was established.

### Owner closeout

- **Decision ID:** `DEC-SGK-FINDINGS-022-028-CLOSEOUT`
- **Decision:** Accept the exact `1.0.0-dev.7` remediation presented for review and administratively close Findings 22–28.
- **Decided by:** Enterprise AI Manager (SGK owner and accountable approval authority)
- **Decided at:** 2026-09-10T16:03:50-06:00
- **Effect:** Findings 22–28 transition from `resolved` to `closed`; the completed remediation condition is removed from the combined gate.
- **No implied effect:** This decision does not determine the SGK distribution classification, record CISO or Legal consultation, satisfy or waive the combined security/privacy gate, authorize Stage 8, or authorize a candidate, tag, distribution artifact, publication, release, or City adoption.

## Completed checkpoint — SGK distribution classification

### Approved decision

- **Decision ID:** `DEC-SGK-DISTRIBUTION-CLASSIFICATION-001`
- **Classification:** `Public`
- **Scope:** SGK distribution content
- **Decided by:** Enterprise AI Manager (SGK owner and classification authority)
- **Decided at:** 2026-09-10T16:08:26-06:00
- **Rationale:** The intended distribution contains governance policy, templates, rules, and public NIST publications and is not intended to contain credentials, personal information, confidential operational data, vulnerability details, or protected City-system information.
- **City mapping:** If an authoritative City classification vocabulary uses a different label, map `Public` to the exact equivalent rather than creating a competing SGK classification.
- **Preserved boundary:** Classification does not authorize publication, make SGK effective City policy, satisfy the security/privacy gate, or authorize Stage 8 or release.

Keep repository access and publication controlled until the separate release authorization. Content classification does not authorize publication, make the policy effective, or permit sensitive information to be added later. If the City's authoritative classification vocabulary uses another label, record the exact City label and source rather than creating a new SGK label.

## Next checkpoint — CISO and Legal consultation

The Enterprise AI Manager retains the SGK decision. Consultation provides material subject-matter evidence and does not independently satisfy the gate or transfer authority.

### CISO consultation scope

Request review of:

- the five-publication NIST baseline and mandatory applicability model;
- the `Public` distribution classification from a cybersecurity perspective;
- threat-model and risk-analysis triggers;
- secure-development environment, identity, access, AI-assisted-development, and source-protection requirements;
- component inventory/SBOM, provenance, attestation, repository, build, artifact, and CI/CD supply-chain controls;
- security verification minimums, vulnerability intake, severity, monitoring, disclosure, incident, recovery, and release-blocking rules; and
- any material cybersecurity gap, objection, condition, or stricter City requirement.

### Legal consultation scope

Request review of:

- the Privacy Framework baseline and privacy-impact-assessment triggers;
- purpose limitation, minimization, inference/linkage, sharing, retention/deletion authority, and individual-facing obligations where applicable;
- AI services, external transmission, third parties, records, disclosure, and policy-publication boundaries;
- the `Public` distribution classification from privacy, records, disclosure, and legal perspectives;
- language preserving applicable law and formally adopted City policy as controlling; and
- any material legal/privacy gap, objection, condition, required concurrence, or stricter City requirement.

### Required consultation record

For each consultation, record the consulted function, reviewer, date, exact revision reviewed, scope, response, findings or conditions, Enterprise AI Manager disposition, resulting changes or rationale for no change, and evidence location. An unavailable or deferred consultation must be recorded accurately and may not be represented as concurrence.

### Action requested

The Enterprise AI Manager approved the [CISO and Legal Consultation Package](11-security-privacy-consultation-package.md) under `DEC-SGK-CONSULTATION-PACKAGE-APPROVAL-001`. The immutable consultation content is bound to revision `1e59d4eb8eb3135888570465e6fd1f6f47c36580`; the later binding update is state-only and does not change the normative review content. The package has not been issued. The Enterprise AI Manager must set the response date and provide the package and exact revision to the CISO and Legal through an approved City channel. No consultation outcome has been inferred or recorded yet.
