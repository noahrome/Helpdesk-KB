# City Policy Authority and Adoption Controls — Review Proposal

## Document control

- **Status:** Incorporated, owner-approved, and closed
- **Approved by:** SGK owner
- **Approval recorded:** 2026-09-08T11:25:49-06:00
- **Approved revision note:** All ten owner decisions approved as written.
- **Incorporation authorized by:** SGK owner (approval authority)
- **Incorporation authorization recorded:** 2026-09-08T13:25:52-06:00
- **Owner closeout recorded:** 2026-09-08T14:10:10-06:00
- **Recommended disposition:** NOW
- **Purpose:** Add the minimum administrative and compliance controls required for SGK to serve as authoritative City guidance for AI-assisted software development.
- **Scope:** Policy authority, applicability, adoption, accountability, conformance, tailoring, external obligations, records, and review.
- **Not authorized by this proposal:** Creation of legal requirements, retention schedules, procurement terms, data classifications, or named authorities that the City has not supplied.
- **Proposed incorporation targets:** `README.md`, `GOVERNANCE.md`, `project.json`, `.governance/rules/10-architecture.md`, `.governance/rules/20-product.md`, `.governance/rules/30-development.md`, `.governance/rules/40-testing.md`, `.governance/rules/50-security.md`, `.governance/rules/60-release.md`, and the bootstrap prompt.

## Recommendation

Approve these controls for incorporation so SGK is ready to be presented for formal City adoption while preserving its role as a reusable, tool-neutral kit. Owner approval of this proposal authorizes preparation of SGK content only; it does not make SGK an approved or effective City policy. Do not place City-specific names, dates, systems, legal interpretations, or retention periods into the reusable core until the accountable City functions provide them.

The City adoption decision should establish that:

1. the organizational SDLC framework is the conceptual authority;
2. SGK is the required operational standard for covered software work;
3. each covered project instantiates SGK and assigns accountable authorities;
4. project tailoring may add detail but may not weaken mandatory controls without an approved exception; and
5. tool configuration, project-management systems, AI tools, and CI/CD implementations consume the policy rather than replace it.

Applicable law and formally adopted City policy constrain all work. Within project artifacts, the locked SGK hierarchy applies: Organizational SDLC Framework → Project Constitution → Approved Architecture Decisions → Product Definition → Approved Roadmap → Active Sprint Specification → Repository / Agent Rules → Implementation Decisions.

## Distribution release versus City policy adoption

An SGK distribution release and formal City policy adoption are different decisions. A repository tag, GitHub release, template publication, or SGK `v1.0.0` designation identifies the distributed kit; it does not by itself make the kit an approved or effective City policy.

City policy status becomes `approved` or `effective` only through the City's authorized adoption process and recorded policy-administration fields. A distribution MAY contain controlled placeholders for City-specific values, but the release notes and README MUST state that those placeholders require formal assignment before City policy effect.

## Required policy-administration record

The City-controlled SGK distribution MUST identify:

- policy title and identifier;
- policy owner;
- approving authority;
- approval date;
- effective date;
- next review date or review frequency;
- policy version;
- superseded policy, when applicable;
- applicability statement;
- exception authority and process;
- official publication location; and
- related City policies, standards, and procedures.

Until formal values are supplied, use explicit placeholders such as `[City policy owner]` or `TBD — owner: [function]`. Do not invent names, dates, legal citations, or authority.

## Applicability

The City adoption statement SHOULD apply to software created, materially changed, acquired for customization, integrated, or operated on behalf of the City when City personnel, contractors, vendors, or AI development agents participate in the lifecycle.

The adoption authority MUST determine and record treatment of:

- prototypes and proofs of concept;
- low-code or no-code applications;
- scripts and automations;
- vendor-managed or software-as-a-service configurations;
- open-source contributions;
- emergency changes;
- legacy systems adopted after deployment; and
- work performed under contract.

SGK change classes provide proportional governance. Applicability exceptions MUST NOT be created informally by calling material software work a prototype, experiment, configuration change, or maintenance task.

## Required project authority assignments

Before implementation begins, every covered project MUST identify the accountable functions or named authorities for:

- product and business outcome;
- product or business outcome acceptance;
- technical architecture;
- project or program coordination;
- development;
- QA verification;
- security and privacy;
- accessibility and UX when applicable;
- documentation;
- release authorization; and
- production operations and support.

One person may perform multiple functions when permitted, but the project MUST preserve which function is acting and MUST NOT infer independent approval merely because one person or agent changed roles.

## Conformance and tailoring

### Normative language

In the final SGK, the terms `MUST`, `MUST NOT`, `REQUIRED`, `SHOULD`, `SHOULD NOT`, and `MAY` SHOULD be interpreted as described by [BCP 14](https://www.rfc-editor.org/info/bcp14) when they appear in uppercase. Lowercase uses retain their ordinary meaning. This gives policy authors, developers, reviewers, and AI agents a standard interpretation of requirements and recommendations.

A project conforms to SGK when it:

- adopts the required governance artifacts;
- assigns accountable authorities;
- uses the canonical lifecycle and state meanings;
- classifies and authorizes changes;
- preserves decision-to-production traceability;
- performs the reviews and gates applicable to risk;
- records evidence, findings, exceptions, releases, and operational history; and
- keeps its authoritative state current.

Projects MAY tailor implementation details, including tools, repository layout below the governance root, branching workflow, test suites, evidence systems, and project-management views. Tailoring MUST document how the implementation satisfies the SGK control and MUST NOT silently remove an applicable requirement.

A deviation requires the exception record defined by `GOVERNANCE.md`: affected rule, reason, risk, owner, approval, scope, compensating controls, duration, and review or expiration date.

## External obligations and City overlays

During discovery and before architecture approval, each project MUST identify the external obligations that apply to its users, data, technology, procurement, operation, and public service. Applicable obligations become controlled project inputs.

The assessment MUST consider, as applicable:

- law and regulation;
- City policy and administrative instruction;
- cybersecurity and acceptable-use requirements;
- privacy and personal-data requirements;
- public-records, records-management, litigation-hold, and archival requirements;
- accessibility requirements;
- procurement, contracting, licensing, and vendor-management requirements;
- grant, funding, or intergovernmental obligations;
- data ownership, residency, sharing, and disposition requirements; and
- continuity, emergency, and public-safety obligations.

SGK MUST require identification and evidence of these obligations. It MUST reference the applicable City authority rather than invent a local standard, legal conclusion, retention period, or exception.

## Privacy and data governance

Projects MUST identify what data is collected, generated, inferred, transmitted, stored, logged, shared, retained, and deleted. They MUST record data classification, purpose, ownership, authorized users, system boundaries, and applicable privacy requirements before approving an architecture that processes the data.

Data minimization applies to product behavior, test data, logs, analytics, integrations, AI prompts, agent context, and support artifacts. Production personal or confidential information MUST NOT be supplied to an AI service unless the service, use, access, and data handling have been approved for that classification.

Privacy review and evidence are required when a change materially affects personal data, surveillance, automated decision support, identity, data sharing, retention, or user expectations.

## Accessibility and inclusive service delivery

Accessibility is a product requirement and acceptance concern, not a final visual check. Projects MUST identify the applicable City accessibility standard and include testable accessibility requirements in product definition, sprint acceptance criteria, specialist review, and production readiness.

Automated checks MAY support accessibility verification but MUST NOT be treated as complete evidence when manual evaluation or user-centered review is required.

The reusable SGK should cite the current City standard once supplied. WCAG 2.2 is an industry reference, but this proposal does not independently declare a City conformance level.

## Procurement, vendors, dependencies, and supply chain

Architecture and security review MUST evaluate material external services, acquired software, AI tools, libraries, build systems, hosting, and integrations for:

- business and technical ownership;
- security and privacy obligations;
- data handling and access;
- licensing and intellectual-property constraints;
- support and vulnerability practices;
- service continuity and recovery;
- dependency and update responsibilities;
- audit and evidence access;
- portability, exit, and data-return requirements; and
- contract or procurement approval when applicable.

Use of a publicly available tool, package, model, or service does not constitute City approval.

## Records and evidence

Required decisions, approvals, sprint contracts, test and review evidence, findings, exceptions, release records, and operational events are governance records. They MUST be stored or referenced in approved locations, protected according to classification, and retained according to the applicable City records schedule and legal-hold requirements.

SGK does not establish a retention period. The adopting authority MUST identify the controlling records schedule and official system of record.

Records MUST preserve attribution, timestamps, authoritative versions, superseded decisions, and links necessary to reconstruct how and why a capability entered production.

## Compliance review and accountability

The policy owner MUST establish a periodic review of SGK and a method for assessing project conformance proportionate to risk. Review MAY be performed through project gates, repository evidence, portfolio review, audit, or another approved process.

Nonconformance MUST be recorded as a finding or exception. A missing artifact, stale project state, or absent approval MUST NOT be interpreted as compliance.

Automated enforcement remains `FC-001 — FUTURE`. Manual governance is still required in SGK v1.0.

## Industry alignment

The proposed controls align SGK with established, tool-neutral practices without turning those references into unapproved City law:

- [NIST Secure Software Development Framework 1.1](https://csrc.nist.gov/pubs/sp/800/218/final) — organizational preparation, protected software, well-secured production, and vulnerability response practices integrated into an SDLC.
- [NIST Cybersecurity Framework 2.0](https://doi.org/10.6028/NIST.CSWP.29) — governance, defined responsibilities, enterprise-risk alignment, and supply-chain consideration.
- [NIST Privacy Framework](https://www.nist.gov/privacy-framework) — organizational privacy-risk identification and management.
- [NIST AI RMF Generative AI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) — governance and risk management for generative-AI use.
- [W3C Web Content Accessibility Guidelines 2.2](https://www.w3.org/TR/WCAG22/) — technology-neutral, testable web-accessibility criteria.
- [CISA Secure by Design joint guidance](https://www.cisa.gov/sites/default/files/2023-04/principles_approaches_for_security-by-design-default_508_0.pdf) — ownership of customer security outcomes, transparency, and leadership responsibility.
- [IETF BCP 14](https://www.rfc-editor.org/info/bcp14) — standard meanings for normative requirement terms.

## Proposed incorporation map

- `README.md`: add City adoption and applicability explanation.
- `GOVERNANCE.md`: add policy administration, conformance, external-obligation, and record-accountability clauses.
- `project.json`: add nullable policy, authority, compliance, records, and reference fields without creating a workflow engine.
- `10-architecture.md`: add vendor, data, portability, and procurement decision requirements.
- `20-product.md`: add privacy, accessibility, records, and legal-obligation discovery inputs.
- `30-development.md`: add approved-tool, provenance, licensing, and AI-use controls.
- `40-testing.md`: require evidence against applicable accessibility, privacy, security, and operational requirements.
- `50-security.md`: add approved-AI-service and external-data-transmission controls.
- `60-release.md`: require confirmation of applicable compliance evidence and production ownership.
- Bootstrap prompt: collect the required policy references and authority assignments without guessing.

## Owner decisions requested

1. Approve the proposed operational-standard language for later City adoption, without declaring SGK approved or effective City policy.
2. Approve the required policy-administration record.
3. Approve the proposed applicability boundary for City staff, contractors, vendors, and AI agents.
4. Approve the conformance and tailoring model.
5. Approve mandatory identification of applicable legal, records, privacy, accessibility, security, procurement, and operational obligations.
6. Approve mandatory project authority assignments.
7. Approve the records-and-evidence requirements without inventing a retention schedule.
8. Approve BCP 14 as the interpretation standard for uppercase normative terms.
9. Approve the distinction between SGK distribution release and formal City policy adoption.
10. Approve the proposed incorporation map.

## Incorporation record

- **Implemented in:** `README.md`, `GOVERNANCE.md`, `project.json`, governance, architecture, product, development, testing, security, and release rules, and the bootstrap prompt.
- **Implemented version:** `1.0.0-dev.4`
- **Approval authority:** The SGK owner is recorded as the SGK content approval authority.
- **Pre-adoption boundary:** Formal City policy owner, City adoption authority, effective/review dates, applicability, official publication location, and related controlled authorities remain explicit placeholders pending a separate City adoption decision.
- **Closeout state:** The owner accepted the implementation and validation evidence and closed Findings 8 and 11 for the approved pre-adoption distribution boundary. Formal City adoption remains separate.
