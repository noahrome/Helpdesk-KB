## Authority and scope

- Controlling sprint / requirement / decision / finding:
- Work-identity preflight: actor/function | authorized work/readiness | development version | target release | candidate identity when present | current distribution baseline or `none` | current production baseline, or `none` with production state `not-released` | source branch/revision | permitted/prohibited transitions | next decision owner
- Change class: C1 | C2 | C3 | C4
- Starting lifecycle stage / work status:
- Proposed lifecycle stage / work status:
- Blocking state and affected blockers:
- Health or plan-comparison effect:
- Target release:
- Proposed version impact: none | patch | minor | major
- Public-contract effect:
- `project.json` / schema effect: none | state-only | backward-compatible schema | incompatible schema
- Affected gate IDs and proposed transitions:
- Release-state transition: none | [from → to, authority required]
- Distribution-baseline transition: none | [from → to, authority required]
- Production-state transition: none | [from → to, authority required]
- Authorized scope:
- Explicit exclusions:

## Change summary

Describe what changed and why.

## Evidence

- Tests and validation performed:
- `project.json` schema validator / version / result, when applicable:
- Documentation updated:
- Acceptance criteria demonstrated:
- Delegated-work charter / handoff / primary-agent reconciliation evidence:

## Review effects

- Product / UX:
- Architecture / dependencies:
- Security / privacy:
- Data / migration:
- Release / operations:
- Controlled NIST baseline / profile and applicability:
- Threat model / privacy impact assessment:
- AI model or system (SP 800-218A) applicability:
- Software supply chain / CI/CD (SP 800-204D), SBOM, provenance, and attestation:

Use `not-required` only when the accountable function has determined that a review does not apply.

## Findings and decisions

- Open findings:
- Approved deviations or accepted risks:
- Remaining gates or approvals:
- Applicable gates marked `not-required` and accountable decisions:
- State transitions requiring approval:
- Baseline, forecast, or milestone changes:

## Author checklist

- [ ] I read `GOVERNANCE.md`, `project.json`, the relevant rules, and the controlling work artifact.
- [ ] I recorded the work-identity preflight from controlled state and did not infer authority or release identity from the apparent task.
- [ ] The change stays within authorized scope and preserves explicit exclusions.
- [ ] Required tests and documentation are complete, or their status is stated accurately.
- [ ] Project-state changes use the canonical values in `.governance/rules/05-project-state.md` and include required evidence.
- [ ] When `project.json` changed, it validates against its referenced schema and the validator, version, result, date, and limitations are recorded.
- [ ] I treated schema conformance as structural evidence only and did not use it to self-approve a gate, risk, exception, acceptance, or release.
- [ ] Concurrent `project.json` changes were reconciled by the designated state owner or primary agent without unreviewed last-write-wins behavior.
- [ ] Delegated work stayed within a bounded charter; shared-file edits were serialized or integrated by the primary agent; required handoffs and verification are recorded.
- [ ] I did not treat a delegated reviewer or separate agent as automatic independent approval or gate satisfaction.
- [ ] I kept `complete`, `accepted`, `authorized`, `released`, and `operational` distinct.
- [ ] I did not overwrite an approved plan baseline or hide a blocker, waiver, finding, or adverse state.
- [ ] The proposed version impact matches the public-contract effect and the complete change set.
- [ ] The integration or squash-merge commit follows Conventional Commits and references the controlling work.
- [ ] I did not silently change product scope, fundamental architecture, security controls, major dependencies, or release authority.
- [ ] I recorded the controlled NIST applicability and tailoring affected by this change, including accountable `not-required` decisions and required security/privacy evidence.
- [ ] Human-written and AI-generated code and configuration received the same required review and verification.
- [ ] The revision presented for merge is the revision that was reviewed.
