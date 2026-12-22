# Security Rules

## Security authority

Approved security requirements and the Project Constitution control identity, authorization, data protection, secrets, validation, logging, dependencies, configuration, and trust boundaries. Security applies throughout the lifecycle, not only at final review.

For SGK itself, the Enterprise AI Manager owns the combined security/privacy gate and retains final SGK security/privacy disposition, exception, and risk-decision authority within the Enterprise AI Manager's assigned authority. The Enterprise AI Manager MUST consult the CISO on material cybersecurity matters, Legal on material privacy, legal, records, regulatory, or disclosure matters, and other City subject-matter authorities when materially implicated, and MUST record material consultation and its disposition. Consultation is evidence informing the decision; it does not by itself satisfy or waive the gate, accept risk, or transfer final SGK authorization authority. Applicable law or formally adopted City policy requiring concurrence or assigning a decision elsewhere remains controlling.

For the SGK v1.0 publication, the distribution-specific consultation sequencing decision in `GOVERNANCE.md` applies. Pending consultation must remain visible and must not be described as a completed review.

An adopting project MUST identify its own accountable security/privacy authority and required consultation or concurrence in controlled project state. It MUST NOT inherit the SGK distribution's authority assignment, gate decision, exception, or risk acceptance merely by copying the repository.

## Controlled NIST baseline and applicability

The complete controlled publications, edition status, provenance, and SHA-256 digests are in `docs/appendices/nist/`. Every adopting project MUST begin with this profile:

- NIST Cybersecurity Framework 2.0 as the cybersecurity governance and risk-outcome reference;
- NIST SP 800-218, SSDF 1.1 as the secure-software-development reference;
- NIST Privacy Framework 1.0 as the privacy-risk reference;
- a mandatory NIST SP 800-218A applicability assessment, with applicable practices required when the delivered project develops, integrates, or acquires an applicable AI model or AI system; and
- a mandatory NIST SP 800-204D applicability assessment, with applicable practices required when the project uses software components, repositories, build services, artifact systems, dependencies, or CI/CD.

AI assistance used to develop conventional software does not by itself make the delivered product an AI system. It remains governed by SGK's AI-assistance, tool, data, provenance, review, and authorization controls.

The project MUST record the assessed editions, project/system/data/change classifications, applicable profile or crosswalk, applicable outcomes and practices, tailored controls, control and evidence owners, evidence locations, review dates, equivalent or stricter controls, exceptions, and residual-risk decisions. `not-required` requires rationale and a decision by the accountable security/privacy function. Compliance with the controlled baseline MUST NOT be inferred from repository adoption, schema validation, tool output, a passing pipeline, or the absence of findings.

The NIST publications are reference sources; applicable law and formally adopted City policy remain controlling. A newer final edition does not silently change the project baseline. Updating an edition requires a controlled change, currency and impact review, accountable approval, updated appendix copy and digest, and a migration or no-impact decision. Draft publications MAY inform planning but are not binding unless separately adopted by proper authority.

## Required outcome coverage

Security and privacy work MUST preserve coverage of these outcomes throughout the lifecycle:

- **Govern:** context, risk strategy, roles, policy, oversight, and cybersecurity supply-chain risk;
- **Identify:** assets, data processing, dependencies, vulnerabilities, threats, privacy problems, and risk;
- **Protect:** identity and access, awareness, data security, platform and environment security, resilience, and secure development;
- **Detect:** monitoring and analysis capable of identifying material adverse events;
- **Respond:** incident, vulnerability, communication, analysis, mitigation, and improvement actions;
- **Recover:** restoration, validation, communications, and lessons incorporated into future controls;
- **Control-P and Communicate-P:** proportionate management of data processing and meaningful transparency or participation where applicable; and
- **SSDF:** Prepare the Organization, Protect the Software, Produce Well-Secured Software, and Respond to Vulnerabilities.

The project MAY implement these outcomes through existing requirements, controls, reviews, and evidence. It MUST NOT create duplicate paperwork solely to restate the framework.

## Risk analysis and privacy engineering

Before architecture approval and before a material trust-boundary, identity, data-processing, AI, dependency, build, or deployment change, the project MUST complete or reference proportionate security and privacy risk analysis. C4 and material C3 work MUST use a documented threat model. The record MUST cover assets and adverse impacts, actors and privileges, data flows and purposes, trust boundaries, threats and misuse, foreseeable privacy problems for individuals, third parties and suppliers, attack surface, detection, response, recovery, mitigations, assumptions, residual risk, and decision authority.

When personal or sensitive information is collected, generated, inferred, linked, monitored, shared, retained, deleted, or used to make decisions, the project MUST record a privacy impact-assessment decision. When applicable, it MUST address purpose and authority, minimization, accuracy, inference/linkage, retention and deletion authority, third parties, AI services, external transmission, secondary use, notices, consent or choice, access, correction, appeal or redress, technical and administrative mitigations, residual risk, validation, and review date. The proper privacy, Legal, records, data, and security functions determine the actual legal and City obligations; SGK does not invent them.

## Secure development environment and software protection

- Establish named secure-development responsibilities, role-appropriate training, approved toolchains, and evidence criteria before material implementation.
- Use attributable accounts, strong authentication, least privilege, periodic access review, timely revocation, and separation appropriate to source, build, artifact, deployment, administrative, model, and data systems.
- Separate and harden development, build, test, and delivery environments proportionately; monitor material events and protect credentials, configuration, data, source, models, weights, build instructions, artifacts, and governance evidence.
- Protect source and configuration from unauthorized access or tampering, preserve release integrity and provenance, and retain released source, artifacts, dependency/component records, and evidence under approved retention controls.
- Apply the same review and verification requirements to human-written and AI-generated code. Unreviewed generated output is not trusted implementation evidence.
- Define security checks and severity thresholds that stop affected integration, build, promotion, or release when unacceptable risk is present. A bypass requires the proper exception authority and remains traceable.

## Software supply chain and CI/CD

When NIST SP 800-204D applies, the project MUST proportionately:

- approve or evaluate source, component, container, action, model, data, and tool providers and document material unknown provenance;
- maintain a dependency and component inventory and produce an SBOM when required by project risk, policy, contract, or release decision;
- verify available signatures, digests, attestations, licenses, and vulnerability information before use and at appropriate recurring intervals;
- protect repository write access and require reviewed integration for governed changes;
- isolate or harden pipeline execution, authenticate actors, use granular least privilege, protect secrets, and monitor for tampering or exfiltration;
- verify inputs and outputs at material build steps and preserve traceable provenance across repository, build, test, artifact, and deployment handoffs;
- generate and retain risk-proportionate build evidence or attestations identifying relevant environment, process, materials, source revision, and artifact; and
- prevent an artifact with an unresolved unacceptable finding from advancing.

An SBOM or signed artifact is evidence for a control; neither replaces vulnerability management, source review, testing, risk assessment, or authorization.

## AI model and system security

When NIST SP 800-218A applies, use it with SSDF 1.1. The project MUST proportionately:

- identify producer, acquirer, supplier, operator, security, privacy, data, and model responsibilities and shared-responsibility boundaries;
- preserve lineage and provenance for material model versions, data, weights, configuration, prompts or system instructions when governed, evaluation, pipelines, external services, and deployment state;
- protect models, data, weights, configuration, pipelines, and evaluation artifacts with approved access, integrity, confidentiality, and change controls;
- document data and model provenance, quality, consent or use restrictions, and material unknowns;
- evaluate misuse, abuse, adversarial behavior, data leakage, insecure output handling, supply-chain compromise, and other risks relevant to the intended context; and
- monitor applicable production behavior and feed incidents, vulnerabilities, drift, supplier changes, and new findings back into controlled assessment and remediation.

## Required behavior

- Use least privilege and deny by default where authorization decisions exist.
- Enforce authorization at the trusted system boundary; do not rely only on client behavior.
- Validate untrusted input and encode output for its destination.
- Protect sensitive data in collection, transit, storage, processing, logging, backup, and deletion.
- Keep secrets out of source, prompts, tests, logs, screenshots, examples, and release artifacts; use approved secret-management mechanisms.
- Avoid logging credentials, tokens, sensitive content, or unnecessary personal data.
- Use approved dependencies and versions; evaluate material supply-chain and licensing risk.
- Fail safely without exposing internal details or weakening controls.
- Preserve required auditability for security-relevant actions without creating sensitive-data leakage.
- Use AI services, hosted tools, accounts, models, plugins, connectors, and external systems only when their use is approved for the applicable data classification and purpose.
- Provide every human, agent, tool, and delegated reviewer only the minimum context, data, permissions, and duration necessary for its assignment.
- Do not transmit source, data, prompts, logs, findings, screenshots, or artifacts outside approved boundaries merely because a tool can access or publish them.
- Use sanitized examples or approved test data whenever production, personal, confidential, or regulated information is unnecessary.

## AI and delegated-work controls

The primary agent MUST classify and minimize delegated context before assignment. Credentials, secrets, or production personal information MUST NOT be delegated unless access is explicitly authorized, necessary, minimized, and protected. Tool capability and account access are not permission.

Each delegated charter MUST identify allowed systems, data, tools, and actions. External transmission, publication, account changes, deployments, purchases, and communications require separately established organizational authority plus a charter naming the exact action, system, data, and scope. A suspected exposure, unauthorized access, or control failure requires the affected work to stop and be escalated immediately.

Subagents and implementation authors may identify and investigate findings within authorization, but implementation activity does not confer risk or exception authority. An AI agent or subagent MUST NOT accept material security/privacy risk or approve a security/privacy exception. A human who contributed the affected implementation MAY make that decision only when a controlled authority assignment and applicable organizational policy explicitly permit the dual role; the decision record MUST disclose the dual role, basis, evidence, scope, and any required independent review. Security-sensitive handoffs MUST avoid reproducing secret or unnecessary sensitive content.

## Change classification and review

Authentication, authorization, sensitive-data handling, major security controls, trust-boundary changes, or material attack-surface changes are C4 unless an authorized security function determines otherwise.

Security review must be proportionate to risk and completed before release when required. Implementation authors may provide evidence. Only the accountable human security or risk authority identified in controlled project state may accept material security/privacy risk or approve an exception, subject to the dual-role restriction above and any stricter organizational separation-of-duties requirement.

## Findings and incidents

- Record suspected vulnerabilities, control failures, exposed secrets, and material dependency risk as findings.
- Maintain an approved vulnerability intake and reporting path, a severity and prioritization method, remediation or mitigation expectations, recurring monitoring for affected components, coordinated-disclosure responsibilities, and notification authority for affected users, vendors, or officials when applicable.
- Escalate immediately when containment, credential rotation, disclosure, or incident response may be required.
- Do not exploit beyond what is necessary and authorized to verify the issue.
- Do not disclose sensitive finding details outside approved channels.
- Security exceptions must record scope, risk, owner, approval, compensating controls, and expiry or review date.
- Assess root and contributing causes for material vulnerabilities and incidents, look for the same weakness across related components, and update requirements, design, tests, training, tooling, or process when evidence warrants it.

Unresolved unacceptable security findings block the applicable distribution or production release.
