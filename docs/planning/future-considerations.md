# Future Considerations

This file captures useful forks without expanding current scope. A consideration becomes current work only when an authorized decision changes its status to `NOW` and adds it to an approved plan or sprint.

Valid statuses are only `NOW`, `FUTURE`, and `DECLINED`.

## FC-001 — Automated Governance Enforcement

**Discovered during:** SGK v1.0 architecture and implementation planning.

**Opportunity:** CI/CD or repository automation could read `project.json` and prevent merges or production releases when required governance gates are incomplete, such as a pending security review, missing architecture approval, incomplete QA gate, or unauthorized production release.

**Current decision:** Do not implement automated enforcement in SGK v1.0.

**Reason:** SGK v1.0 is a lightweight kit of documents, rules, state, and process. Enforcement software would expand it into an SDLC platform before the manual operating model is proven.

**Revisit:** After SGK has been used across enough real projects to identify stable, tool-neutral enforcement requirements.

**Status:** FUTURE

## FC-002 — Tool-Specific Governance Adapters

**Discovered during:** Reconciliation of Career Intelligence Cursor rules with SGK's tool-neutral architecture.

**Opportunity:** Thin adapters could help Cursor, Claude, Gemini, ChatGPT, Codex, and other tools locate and consume the authoritative SGK files automatically.

**Current decision:** Keep adapters out of the SGK v1.0 foundational build.

**Reason:** The locked architecture anticipates adapters, but creating and maintaining platform-specific files now would expand scope and risk competing copies of governance before the core rules are validated.

**Revisit:** When an adopting project has a demonstrated tool-integration need; each adapter should point to `.governance/` rather than duplicate its content.

**Status:** FUTURE

## FC-003 — Enforced Protection of the SGK Primary Branch

**Discovered during:** Creation of the private SGK GitHub template repository.

**Opportunity:** GitHub branch protection could mechanically require a pull request, one approval, resolved review conversations, and protection from force-pushes or branch deletion on `main`.

**Current decision:** Keep the repository private and retain pull-request review as policy without changing the GitHub account plan.

**Reason:** GitHub rejected branch protection for this private repository under the current account plan. Making SGK public or upgrading the account is a separate visibility or purchasing decision and is not required to establish the repository.

**Revisit:** When the account supports protection for private repositories or the repository owner explicitly approves public visibility.

**Status:** FUTURE

## FC-004 — AI-Assisted Development Training and Onboarding

**Discovered during:** Addition of the SGK project bootstrap process and preparation for citywide adoption.

**Opportunity:** Establish a repeatable, role-based onboarding process that teaches employees and contractors how to use SGK when performing AI-assisted software development and coding. The training should cover governance authority, repository initialization, approved AI-agent use, change classification, security, testing evidence, pull requests, release authority, escalation, and practical completion exercises.

**Current decision:** Preserve this as a required follow-on task, but do not begin training or onboarding development until the full SGK has been completed and approved.

**Reason:** A policy is not operationally effective unless developers, reviewers, product owners, security staff, and release authorities can apply it consistently. Training content must follow the finalized SGK controls so it does not teach an incomplete or changing process.

**Required outcome:** A repeatable onboarding path with defined audiences, prerequisites, learning objectives, instructor or self-service materials, a governed practice exercise, completion criteria, and a process for recording acknowledgment or completion.

**Activation condition:** Change this item to `NOW` only after the complete SGK has received final approval. Then produce and validate the training package before citywide rollout.

**Status:** FUTURE

## FC-005 — BuildTracker SGK Operating-Model Integration

**Discovered during:** Standardization of SGK versioning, lifecycle state, delivery status, and management visibility.

**Opportunity:** Incorporate the finalized SGK operating model into the separate BuildTracker application so executives, managers, PMs, TPMs, developers, reviewers, release authorities, and end users can see how a project, release, sprint, or work item compares with its approved plan.

**Current decision:** Do not implement or design the BuildTracker changes as part of SGK. Preserve this as a required downstream task and reminder.

**Required outcome:** Translate SGK's canonical identifiers, hierarchy, lifecycle stages, work statuses, change classes, gate states, versions, planned and actual dates, health, blockers, evidence links, approvals, and release baselines into BuildTracker fields and views. BuildTracker may display and operationalize SGK state, but it must not become a competing policy authority.

**Activation condition:** Change this item to `NOW` only after the complete SGK has received final approval. At that time, create a separate BuildTracker implementation prompt and plan using the approved SGK schema as the source.

**Reminder prompt:** “Using the approved SGK as the authoritative source, update BuildTracker to represent and report the SGK project hierarchy, lifecycle stages, normalized statuses, change classes, gates, version and release state, plan-versus-actual dates, health, blockers, approvals, and evidence. Keep this work in the BuildTracker repository and do not modify SGK policy to fit existing BuildTracker limitations.”

**Status:** FUTURE

## FC-006 — System Retirement and Decommissioning Lifecycle

**Discovered during:** Standardization of SGK lifecycle and project-management state.

**Opportunity:** Extend the authoritative lifecycle beyond Operations and Evolution to govern system retirement, data disposition, archival, dependency removal, user communication, contract closure, infrastructure shutdown, and preservation of the final operational record.

**Current decision:** Do not add a retirement phase while normalizing the existing authoritative lifecycle. The master SDLC framework currently ends with Operations and Evolution.

**Reason:** Retirement governance is valuable for a complete municipal technology lifecycle, but adding a new lifecycle phase would expand the authoritative framework rather than translate its existing stages. It requires a separate policy decision and review by records, security, privacy, legal, product, architecture, operations, and asset-management authorities as applicable.

**Revisit:** After SGK v1.0 is complete or when the City authorizes retirement and decommissioning as required v1.0 scope.

**Status:** FUTURE

## FC-007 — Executable `project.json` Schema and Validation

**Discovered during:** Alignment of the SGK v1.0 machine-readable project-state contract.

**Opportunity:** Publish an executable, tool-neutral JSON Schema that gives every adopting developer and AI agent the same `project.json` structure, canonical values, and structural validation contract.

**Current decision:** Implement the portable JSON Schema and require structural conformance validation during bootstrap and material state updates. The initial approved contract was schema 2.0.0; the owner-approved Finding 14 correction advances the current contract to schema 3.0.0 so the required candidate and final release identities are represented consistently.

**Boundary:** Schema conformance validates syntax, structure, data types, required fields, formats, and canonical values. It does not determine whether evidence is sufficient, a statement is true, an approver has authority, a gate should be satisfied, risk should be accepted, or a release should be authorized.

**Excluded scope:** CI/CD blocking, automated governance decisions, project-management synchronization, dashboards, and general-purpose migration tooling remain outside FC-007. Automated governance enforcement remains `FC-001 — FUTURE`.

**Status:** NOW

## FC-008 — Standard Alternative Versioning Schema Profiles

**Discovered during:** Final validation of the schema 3.0.0 release and baseline identity contract.

**Opportunity:** Supply additional governed schema profiles for projects whose approved release identity cannot use Semantic Versioning, while preserving ordering, compatibility meaning, immutable identity, and distribution or production baseline reporting.

**Current decision:** Keep the bundled schema 3.0.0 as the standardized Semantic Versioning 2.0.0 profile. A project with an approved alternative may create and govern its own versioned schema profile; SGK v1.0 will not ship a universal multi-scheme contract.

**Reason:** Conditionally validating arbitrary version schemes would add complexity without a demonstrated common requirement. The SemVer profile is portable for the current SGK and normal software use, while a separately approved profile provides an explicit escape path.

**Revisit:** After multiple governed projects demonstrate the same non-SemVer requirement and validation semantics.

**Status:** FUTURE

## FC-009 — City-hosted publication, SSO, and records integration

**Discovered during:** The authorized SGK web and document publication build.

**Opportunity:** Move or connect the reading and revision-suggestion service to an approved City publishing channel, identity provider, and records-management system.

**Current decision:** The owner authorized an internal City edition at `http://dtiappsintdev/SGK/`. It currently permits anonymous access within the City network, with website files in `D:\sgk` and suggestion records in `D:\sgk\data`. Suggestions require a self-identified name and `@cabq.gov` email address, providing contact attribution but not verified identity. The future public hostname is `sgk.cabq.gov`. Do not infer a formal records-system designation, public release, or unrestricted external access from this internal deployment.

**Reason:** Internal publication and identity are now available. A permanent hostname, production service ownership, backup/retention schedule, formal records integration, and broader reviewer access still require City-specific operational decisions.

**Revisit:** Before moving to `sgk.cabq.gov`, expanding access, or representing the site as the official effective-policy system of record.

**Status:** PARTIALLY IMPLEMENTED — remaining items FUTURE
