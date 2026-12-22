# AI Agent Delegation and Subagent Operating Model — Review Proposal

## Document control

- **Status:** Incorporated, owner-approved, and closed
- **Approved by:** SGK owner
- **Approval recorded:** 2026-09-01T09:47:06-06:00
- **Approved revision note:** All owner decisions approved; standard role renamed from `Testing Reviewer` to `QA and Testing Reviewer` for clarity.
- **Incorporation authorized by:** SGK owner (approval authority)
- **Incorporation authorization recorded:** 2026-09-08T13:25:52-06:00
- **Owner closeout recorded:** 2026-09-08T14:10:10-06:00
- **Recommended disposition:** NOW
- **Purpose:** Establish the minimum controls for safe, repeatable delegation by a primary AI agent during project initialization and delivery.
- **Scope:** AI agents, subagents, delegated reviewers, and equivalent tool-neutral worker processes.
- **Not authorized by this proposal:** Automated orchestration, automated governance enforcement, or tool-specific adapters.
- **Proposed incorporation targets:** `GOVERNANCE.md`, `.governance/rules/30-development.md`, `.governance/rules/40-testing.md`, `.governance/rules/50-security.md`, `docs/bootstrap/project-bootstrap-prompt.md`, and `docs/planning/sprints/sprint-template.md`.

## Recommendation

Adopt this model as policy requirements, standard defaults, and adaptable guidance within the existing SGK documents. Do not add another permanent rule file. Delegation is part of governed development, testing, security, and review; placing the controls in those existing rules keeps SGK small and coherent.

## Governing principle

> Delegation distributes work. It does not transfer organizational accountability, decision authority, or verification obligations away from the assigned human or accountable function.

The assigned human or accountable function remains organizationally accountable. Within the authorized agent run, the primary agent is operationally responsible for the work plan, assignments, integration, conflict reconciliation, verification, project-state accuracy, and final report. A subagent's access to tools, files, systems, or context does not grant approval authority.

## When delegation is appropriate

A primary agent MAY delegate when:

- the task is bounded and independently completable;
- the expected output and evidence can be stated in advance;
- parallel or specialist work provides material value;
- responsibilities and file ownership do not overlap; and
- the primary agent can understand, verify, and reconcile the result.

A primary agent MUST NOT delegate merely to avoid understanding the work, making an assigned recommendation, or performing required verification.

Delegation is inappropriate when:

- the unresolved issue requires a product, architecture, security, risk, acceptance, gate, or release decision;
- safe completion depends on continuous coordination with another active assignment;
- multiple workers would edit the same file or tightly coupled artifacts concurrently;
- the assignment would disclose data, credentials, or context beyond approved need; or
- the primary agent cannot responsibly validate the result.

## Required assignment charter

Every delegated assignment MUST state:

- charter identifier and controlling work identifier;
- executing agent or tool identity;
- selected capability and reasoning profile, when configurable, or a reference to the approved profile;
- assigned function or review role;
- objective and expected output;
- authoritative inputs and rules to read;
- in-scope work and explicit exclusions;
- allowed files, systems, tools, and data;
- read-only or edit permission;
- uniquely assigned files when editing is permitted;
- prohibited actions;
- required evidence and validation;
- finding and escalation expectations;
- stop conditions; and
- required handoff record.

A subagent MUST work only within the charter. It MUST NOT redelegate unless the charter explicitly authorizes another delegation level.

## Authority limits

A subagent:

- inherits no authority beyond the primary agent's assigned work;
- MAY analyze, implement, test, identify findings, and recommend action within scope;
- MAY update a uniquely assigned file only when expressly authorized;
- MUST distinguish facts, assumptions, findings, recommendations, and approved decisions;
- MUST NOT approve product scope, architecture, security exceptions, risk acceptance, gates, outcome acceptance, production release, or policy changes;
- MUST NOT represent a recommendation or tool result as an approved decision; and
- MUST stop and escalate when completion requires authority outside the charter.

A delegated reviewer does not automatically constitute an independent organizational reviewer. A subagent never satisfies a gate. Its evidence MAY support the accountable gate owner's decision only when the assignment was authorized and applicable independence and conflict-of-interest requirements are met.

## Read and edit boundaries

Read access MUST be limited to information necessary for the assignment. Read-only review is the default.

Editing requires explicit authorization and unique file ownership. Concurrent assignments MUST NOT edit the same file or tightly coupled artifacts. Shared-file work MUST be serialized or returned as recommendations for the primary agent to integrate.

The primary agent owns shared-file integration and MUST review every delegated edit before retaining it.

## Concurrency and delegation depth

Assignments MAY run concurrently only when their inputs, outputs, and edit boundaries are independent.

The SGK standard defaults are:

- no more than three active subagents for one primary agent;
- one delegation level;
- read-only subagent reviews during project bootstrap; and
- primary-agent integration of all shared-file changes.

A project MAY adopt a lower concurrency limit based on risk, sensitivity, or available supervision. A higher concurrency limit or additional delegation level requires a recorded project decision and MUST NOT weaken accountability, security, evidence, or verification.

## Capability and reasoning selection

The project owner or authorized tool operator SHOULD establish a capability and reasoning profile proportionate to task complexity, consequence, uncertainty, and change class. The primary agent MUST use the approved profile when available. When the agent can select among approved settings, it SHOULD use the adequate setting; when the available capability appears insufficient, it MUST recommend a stronger profile or stop and escalate rather than overstate confidence.

Projects MAY establish minimum capability requirements for particular functions or change classes. Specific model names and tool settings belong in approved project configuration or tool adapters, not in the tool-neutral SGK policy.

## Security and data minimization

The primary agent MUST provide only the minimum context, access, and data necessary for the assignment.

Delegated work MUST:

- follow project data-classification, privacy, records, and access rules;
- MUST NOT receive credentials, secrets, or production personal information unless access is explicitly authorized, necessary, minimized, and protected;
- exclude tokens and unnecessary sensitive content;
- use sanitized examples or approved test data;
- avoid placing sensitive content in prompts, logs, fixtures, screenshots, or handoffs;
- avoid external transmission, publication, account changes, deployments, purchases, or communications unless explicitly authorized; and
- stop and escalate suspected exposure, unauthorized access, or control failure immediately.

Tool capability and account access do not constitute permission.

## Evidence and findings

A subagent MUST distinguish observations, assumptions, findings, and recommendations. Unsupported assertions MUST NOT be reported as verified evidence.

Material issues MUST use the SGK finding model and identify:

- source and affected work;
- type, severity, and impact;
- whether the issue blocks the assigned work or an applicable gate;
- evidence;
- recommended action;
- decision owner; and
- canonical finding status.

A subagent MAY recommend remediation or closure. It MUST NOT self-accept risk, waive a gate, authorize a release, or close a finding requiring another authority.

## Required handoff record

Each delegated assignment MUST return:

- charter identifier and assigned role;
- executing agent or tool identity and the selected or referenced capability/reasoning profile;
- canonical work status;
- scope completed and work remaining;
- authoritative inputs used;
- files and systems inspected;
- files changed, when authorized;
- commands, tests, or procedures performed and results;
- evidence references;
- findings, risks, assumptions, and limitations;
- conflicts or deviations encountered;
- recommended state or gate effects;
- decisions or actions required and their owners; and
- handoff timestamp.

An assignment is not accepted merely because the subagent marked it complete.

## Primary-agent reconciliation and verification

The primary agent MUST:

- confirm that each result remained within its charter;
- review every proposed or completed edit;
- verify evidence in proportion to change class and risk;
- reconcile duplicate or conflicting findings;
- resolve conflicts using the SGK authority hierarchy and available evidence;
- escalate unresolved material conflicts to the accountable owner;
- prevent majority opinion among agents from substituting for authority or evidence;
- update factual project state only within assigned authority; and
- present one coherent result rather than unfiltered subagent outputs.

## Failure and escalation

A subagent MUST stop the affected work and return an incomplete handoff when:

- instructions or authoritative artifacts materially conflict;
- required inputs, access, or permissions are missing;
- work would exceed the charter;
- concurrent edits or repository changes invalidate its assumptions;
- required verification cannot be completed;
- a security, privacy, or sensitive-data concern arises; or
- a tool failure makes the result unreliable.

The primary agent MAY narrow, retry, reassign, serialize, or escalate the work. It MUST record the reason and MUST NOT report incomplete or unverified work as complete.

## Standard bounded review roles

The default review roles are:

1. Product and Scope Reviewer
2. Architecture Reviewer
3. Security Reviewer
4. QA and Testing Reviewer
5. Release and Operations Reviewer

Projects MAY add or combine roles, but logical functions, decision ownership, conflicts of interest, and independent-gate requirements MUST remain visible.

## Fallback when subagents are unavailable

Subagent availability is not a prerequisite for SGK adoption or project bootstrap. When the tool, environment, security boundary, or project decision does not permit delegation, the primary agent MUST perform the applicable reviews sequentially as logically distinct functions and retain a separate record for each review.

The primary agent MUST still identify the function being performed, evidence considered, findings, limitations, and accountable decision owner. Sequential self-review does not become independent organizational approval. Any gate requiring independent judgment remains pending until the accountable function supplies that decision.

## Policy classification

### Mandatory policy

- Organizational accountability and primary-agent operational responsibility
- Bounded charters
- Authority and approval limits
- Least-access and data-minimization rules
- Nonoverlapping concurrent edits
- Evidence, finding, handoff, verification, reconciliation, and escalation requirements
- Prohibition on treating a separate agent as automatic independent approval

### Standard defaults

- Read-only delegation during bootstrap
- Maximum three active subagents
- One delegation level
- Five standard review roles
- Primary-agent ownership of shared-file integration
- Canonical handoff content

### Adaptable guidance

- Agent and role names
- A lower concurrency limit
- Assignment order
- Tool and model selection that meets project requirements
- Handoff storage location and presentation
- Additional project-specific fields and review roles

### Future, not part of this proposal

- Automated charter validation, state enforcement, evidence capture, and delegation controls remain under `FC-001 — Automated Governance Enforcement`.
- Tool-specific agent prompts and adapters remain under `FC-002 — Tool-Specific Governance Adapters`.

## Approved owner decisions

1. **Approved:** Delegation is a controlled development mechanism rather than a separate source of authority.
2. **Approved:** The required charter and handoff fields.
3. **Approved:** Read-only delegation as the bootstrap default.
4. **Approved:** A standard maximum of three active subagents and one delegation level.
5. **Approved:** Shared-file integration remains with the primary agent under the accountable human or function.
6. **Approved:** A subagent never satisfies a gate; its evidence may support only the accountable gate owner's decision under applicable independence requirements.
7. **Approved:** Incorporation into existing SGK documents without creating a new permanent rule file.
8. **Approved:** Sequential, separately recorded review as the fallback when subagents are unavailable, without treating it as automatic independent approval.

## Incorporation record

- **Implemented in:** `GOVERNANCE.md`, `30-development.md`, `40-testing.md`, `50-security.md`, the bootstrap prompt, sprint template, pull-request template, and `CONTRIBUTING.md`.
- **Initial implementation version:** `1.0.0-dev.4`
- **Final consistency completion:** `1.0.0-dev.6` incorporates the approved proportional capability/reasoning profile and insufficient-capability escalation control in `GOVERNANCE.md`, `30-development.md`, and the bootstrap prompt under `CHG-SGK-FINDINGS-13-20`.
- **Boundary retained:** No automated orchestration, enforcement, tool-specific adapter, or model mandate was added.
- **Closeout state:** The owner accepted the initial implementation and validation evidence and closed `FINDING-SGK-009`; the dev.6 consistency correction completes the already-approved operating model without reopening that finding.
