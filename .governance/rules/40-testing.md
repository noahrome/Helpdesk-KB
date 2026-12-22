# Testing Rules

## Purpose

Testing provides evidence that the authorized capability works, existing behavior remains protected, and material failure conditions are understood. Tests must trace to requirements, acceptance criteria, risks, or defects.

## Test planning

- Define required tests in the sprint or authorized change record before completion.
- Scale test depth to change class, affected boundaries, risk, and production impact.
- Select the lowest practical test level that proves each behavior, while adding integration or end-to-end coverage where boundaries or workflows require it.
- Include security, accessibility, migration, performance, resilience, or operational validation when the change makes those concerns relevant.
- Identify the applicable QA, security/privacy, UX/accessibility, architecture, documentation, release/DevOps, operations, records, and governance reviews and their scoped gates. `not-required` is an accountable gate decision, not an omission by the implementer.

## Required coverage

As applicable, test:

- approved acceptance criteria and primary workflows;
- boundary values, empty states, invalid input, and failure paths;
- permissions and data isolation;
- integrations and contract behavior;
- regression risk in affected behavior;
- migrations, backward compatibility, and rollback assumptions;
- production-critical monitoring or recovery behavior; and
- applicable accessibility, privacy, security, records, policy, and operational requirements.

## Security and privacy verification profile

For every change, the sprint or change record MUST mark each of the following categories `required` or `not-required` with accountable rationale. Applicable verification is scaled to the change class, attack surface, data processing, deployment model, and controlled NIST profile:

- secure-design and threat-model assumptions, including abuse and misuse cases;
- code review and static analysis;
- authentication, authorization, privilege, session, and data-isolation behavior;
- untrusted input, output handling, error behavior, logging, secrets, and sensitive-data exposure;
- dependency, component, license, known-vulnerability, source-integrity, and configuration or infrastructure analysis;
- build, repository, pipeline, artifact, provenance, signature, attestation, and promotion integrity;
- executable security testing such as dynamic analysis, fuzzing, penetration testing, or adversarial testing where risk warrants it;
- privacy purpose, minimization, inference/linkage, sharing, retention/deletion, notice or participation, and foreseeable-problem controls where applicable;
- AI-model/system data provenance, model and configuration lineage, access, evaluation, misuse, adversarial behavior, and monitoring where NIST SP 800-218A applies; and
- detection, incident handling, rollback, restoration, and recovery behavior.

Each required category MUST identify the method or tool, version when material, environment, scope, thresholds or criteria, limitations, result, findings, evidence, and responsible function. Automated results are evidence, not self-executing gate decisions. A software bill of materials or component inventory supports supply-chain review but does not by itself establish vulnerability management or release readiness.

## Validation state and specialist evidence

Use only the validation execution states defined by `05-project-state.md`: `not-planned`, `planned`, `not-run`, `running`, `passed`, `failed`, and `blocked`. A waiver is a gate or exception decision, never a test result.

Each validation record MUST identify a stable ID, requirement or risk covered, responsible function, state, environment, procedure or command, evidence, result timestamp, limitations, and controlling gate. Each applicable specialist review MUST identify its owner, scope, evidence, findings, gate state, decision, and date.

Automated accessibility checks do not replace required manual or user-centered evaluation. A test result covers only its recorded scope and environment.

## Prototype evaluation evidence

Prototype evaluation MUST test the integrated questions and assumptions defined by the Product Definition. As applicable, it covers the primary user workflow, component and integration behavior, error and recovery paths, accessibility, architecture and security assumptions, representative data behavior, performance, and operational feasibility.

Record the evaluated source or version, environment, participants and functions, procedures, observations, results, limitations, findings, and decisions. A failed or uncertain prototype result returns the affected work through a visible finding or lifecycle transition. Passing prototype checks are evidence only; they do not satisfy production readiness, candidate acceptance, or release authorization.

## Evidence and integrity

- Record the test scope, environment, commands or procedure, result, and relevant limitations.
- A validation that has not executed is `not-run`, never `passed`. Its controlling gate may remain `pending`; do not use gate state as a test result.
- A failing or flaky test must be investigated and documented as a finding, then corrected or covered by a separately recorded requirement/gate exception from the accountable authority. Preserve the actual execution result; a waiver never changes a failed result into a pass.
- Do not delete, skip, weaken, or rewrite a valid test merely to make a change pass.
- Keep fixtures and test data free of unauthorized secrets and sensitive production data.
- Distinguish observation, assumption, finding, recommendation, and approved decision. Unsupported assertions are not verified evidence.

## Continuous integration

- Each adopting project must define the automated checks appropriate to its technology, change classes, and risks.
- Continuous integration should run required automated checks for pull requests and designated-primary-branch changes.
- Required checks may include formatting, static analysis, unit tests, integration tests, security checks, build verification, and artifact validation as applicable.
- A CI result is evidence for review; it does not replace required human or specialist judgment.
- SGK v1.0 does not automatically interpret `project.json`, block merges based on governance gates, or authorize release.

## Completion

Development test completion does not replace independent QA when QA is required. The standard delegated role is **QA and Testing Reviewer**, but a delegated reviewer or separate AI agent does not automatically constitute independent organizational review and never satisfies the QA gate by itself. QA gate state remains `pending` until evidence is ready, `in-review` while evaluated, and `satisfied` only after the accountable QA function determines the requirements are met. Required failures and unresolved material findings set the applicable gate to `blocked` until resolved or formally waived by the accountable authority. Test success does not imply product acceptance or release authorization.
