# Executive summary

The SDLC Governance Kit (SGK) is a common operating model for human developers and AI agents. It connects an approved need to the product, architecture, plan, implementation, tests, review, authorization, release, and continuing operation of a capability. Its purpose is traceable decisions and proportionate control—not more paperwork.

## What every project does

1. Establish the project identity, accountable people, Constitution, data classification, security baseline, and applicable obligations.
2. Define the product and architecture before authorizing implementation. Plan capability-based increments with explicit scope and acceptance criteria.
3. Start each development run with the work-identity preflight. Use the same rules for human-written and AI-generated work.
4. Retain test and specialist-review evidence. Record findings, exceptions, and required human decisions openly.
5. Release only the exact reviewed source and artifact, after candidate acceptance and separate final release authorization.
6. Preserve the operating baseline and return incidents, defects, maintenance, and enhancements through controlled work.

## Who decides

The Enterprise AI Manager owns and authorizes SGK itself, consulting the CISO, Legal, and other subject-matter authorities as needed. CISO/Legal consultation for this publication continues separately from the build; no completed consultation is claimed. Applicable law and formally adopted City policy remain controlling.

Each adopting project assigns its own accountable functions. Developers and AI agents execute approved work and provide evidence; neither tool access nor a role label grants policy, risk, gate, or release authority. A second AI agent is not an independent human approval.

## What a status report means

Lifecycle stage, work status, gate state, blocking state, health, plan comparison, progress, release state, and production state answer different questions. They remain distinct. Completed work is not necessarily accepted; accepted work is not necessarily released; a released system is not necessarily healthy.

Executives see outcomes, health, plan variance, baselines, and top decisions. Managers and PMs see scope, forecasts, dependencies, and owners. TPMs see cross-team gates and release coordination. Developers see authorized work, evidence, and remaining gates. End users see availability, supported versions, and known issues. Every view derives from the same controlled state.

## Standards and portability

SGK uses Semantic Versioning 2.0.0, Conventional Commits 1.0.0, BCP 14 requirement language, and JSON Schema Draft 2020-12. Its controlled NIST reference baseline includes CSF 2.0, SSDF 1.1, Privacy Framework 1.0, SP 800-218A, and SP 800-204D. Applicability and evidence matter: possessing a reference does not establish compliance.

The kit is tool-neutral. Git retains attributable history; reviewed integration and human release decisions remain required even when a hosting platform cannot enforce them. JSON provides portable project state and structural validation. Project-management tools may mirror that state without redefining its meanings.

## How to start

Create a project from the SGK repository, read the Constitution, and run the Project Bootstrap Prompt. Reset SGK's own development records rather than inheriting its approvals. Review and approve the initialized project and first ready sprint before product implementation starts.

## How to use this edition

Read the Constitution for authority and boundaries; use the numbered rules for daily decisions. The bootstrap prompt and sprint template are included in full. The standards reference guide links to official NIST and related publications. A subject index and source bibliography appear at the end.

Word and PDF contain the full SGK guidance, with hyperlinks to external publications instead of reproduced source documents. The website offers full-handbook search; external reference links open a new tab or window. The original standalone NIST PDFs and their checksums remain in the repository for traceability. This publication does not modify the authoritative organizational SDLC framework.

This is a controlled publication-review edition, not a declaration of effective City policy or an immutable final release. Formal City adoption details remain explicit in the Constitution. Web suggestions are proposals only; approved revisions follow normal change control and versioning.

Training/onboarding follows completion and approval of the full SGK. BuildTracker integration is separate. Automated governance enforcement remains FC-001 — FUTURE.
