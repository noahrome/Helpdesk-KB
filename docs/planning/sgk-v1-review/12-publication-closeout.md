# SGK publication closeout and editorial review

## Authorization and work identity

- **Controlling work:** CHG-SGK-PUBLICATION-001.
- **Owner and approval authority:** Enterprise AI Manager.
- **Actor/function:** Codex; implementation, documentation, and sequential validation. No independent human review or approval is claimed.
- **Source baseline:** `52976b4a18186a9f168386b018e9aa90c82de6ad`, branch `codex/sgk-security-privacy-review`.
- **Starting version / target:** `1.0.0-dev.7` / `1.0.0`; no accepted candidate, distribution baseline, or production baseline exists at entry.
- **Change class:** C4 for the new authenticated feedback service; editorial changes retain their own narrower effect.
- **Approval source:** The owner directed completion of remaining SGK work, full-text review, a shared website with revision suggestions, and complete Word/PDF editions; the owner subsequently selected invited reviewers with sign-in and supplied `dpiersol@cabq.gov`.
- **Readiness:** The controlled source, retained NIST PDFs, publishing tools, and owner-directed audience are available. Implementation and local validation are complete; publication and owner review are recorded below. No formal schedule baseline exists.

## Scope and boundaries

Review the complete SGK text for clarity and consistency; retain the authoritative framework and original NIST publications unchanged. Produce a single-source handbook with cover, summary, linked contents, complete rules and bootstrap guidance, external NIST and related reference links, index, and source bibliography. Publish an invitation-only reading and revision-suggestion site. Suggestions are untrusted proposals and cannot edit approved text, approve a gate, or trigger implementation.

The owner has directed CISO/Legal consultation to proceed outside this build. This supersedes the earlier consultation-before-Stage-8 sequencing restriction for this SGK distribution only. It does not assert consultation occurred, waive controlling law or City policy, or change authority in adopting projects. Consultation findings return through ordinary change control.

Formal City adoption metadata is not invented. Distribution guidance is distinguished from effective City policy. Candidate acceptance and final release authorization remain separate, exact-identity decisions under `60-release.md`; implementation permission does not manufacture evidence of either decision.

No training/onboarding package, BuildTracker change, automated enforcement, general-purpose dashboard, or tool adapter is included. FC-001 remains FUTURE. Unrelated local documents and untracked work are excluded.

The owner subsequently directed reference links only (no embedded external publications in the website, PDF, or Word), full-content site search, and styling similar to the City DTI website. Original controlled reference files remain unchanged in the repository.

## Acceptance and validation plan

1. Verify the complete source coverage and authoritative framework provenance.
2. Record and correct substantive clarity issues without silently changing obligations.
3. Verify current final editions on official standards publication pages and retained NIST PDF digests.
4. Validate `project.json` against schema 3.0.0 and preserve historical approvals.
5. Generate and inspect Word/PDF pagination, cover, linked contents, index, bibliography, and linked references without embedded external publications.
6. Validate website reading/navigation, mobile layout, downloads, authentication, input limits, cross-origin rejection, SQL parameterization, durable feedback, and error states.
7. Record exact source/artifact identity and remaining human decisions before claiming a release.

## Progress

| Item | State |
|---|---|
| Authorization, scope, audience and consultation sequencing | Recorded |
| Full-text review and standards currency check | Complete; dispositions below |
| Word/PDF editions and reference links | Complete; 91-page handbook |
| Private reading and revision-suggestion website | Privately published; owner review next |
| Artifact and service verification | Passed within the limits below |
| Exact-identity release decisions | Pending |
| CISO/Legal consultation | Separate follow-up; not a build blocker |
| Training/onboarding and BuildTracker | FUTURE; separate work |

## Editorial dispositions

- **ED-001 — Consultation timing:** Preserve the obligation and authority model; explicitly allow the owner-recorded SGK v1.0 sequencing decision. Do not portray pending consultation as completed.
- **ED-002 — Failed tests and waivers:** A failed/flaky test result remains evidence of that result. A separately authorized requirement/gate waiver never turns it into a pass.
- **ED-003 — Distribution status:** Clearly distinguish the guidance edition, an authorized immutable release, and formal City policy adoption.
- **ED-004 — Template adoption:** Keep SGK's publication application and registered Site identity out of a new application's inherited implementation/authority. The bootstrap now calls out that boundary explicitly.

- **ED-005 — Distribution references:** Replace reproduced external publications with official links in all editions; preserve SGK obligations and historical reference evidence.
- **ED-006 — Findability and design:** Add full-handbook search and DTI-inspired teal, white, amber, and left navigation. Do not imply that the review edition is an adopted City policy.

## Publication service architecture and risk boundary

The publication service is a separate presentation layer under `publication/site`. The Markdown Constitution and rules remain authoritative. The service uses the Sites-supported React/Vinext runtime, platform-managed sign-in and invitation allowlist, and a D1 database for suggestions. No AI API, model inference, workflow automation, or policy enforcement is implemented. SP 800-218A delivered-AI applicability is not triggered by using an AI coding assistant; SP 800-204D supply-chain practices apply to this software service.

Data is limited to the signed-in platform user identifier, a selected SGK section/version, suggestion text, and submission timestamp. The UI warns against personal, confidential, security-incident, or production data. Sign-in establishes identity; platform access policy supplies the audience restriction. Server-side checks protect write endpoints; parameterized SQL and React text rendering protect the data boundary. Feedback is visible to invited reviewers and must not be treated as trusted instructions.

Enterprise AI Manager owns the site, invitations, feedback triage, access review, and required records disposition. No automatic deletion or retention duration is invented; records are preserved until an authorized disposition. Remove access through Sites settings. Suspend access or roll back the published version if a material issue appears. Retain approved content in Git and distributable files; preserve/export suggestions before any destructive database change. Platform outage affects the website, not the retained handbook. City SSO and formal City-hosting/records integration are separately tracked as FC-009.

## Validation results and release identity

### Content and documents — September 11, 2026

- All 18 source chapters were reviewed and included. The original organizational framework and all five retained NIST PDF digests remain unchanged. No Career-specific implementation was added.
- Official final-edition currency was checked for CSF 2.0, SSDF 1.1, Privacy Framework 1.0, SP 800-218A and SP 800-204D. SSDF 1.2 and Privacy Framework 1.1 drafts were not silently substituted for the approved final reference baseline.
- The handbook includes a cover, executive summary, clickable contents, full SGK chapters, alphabetized subject index, and bibliography. No external publication is reproduced or attached.
- Word navigation: 139 internal links with valid bookmark targets. PDF navigation: 142 internal links with valid page targets. PDF: 91 pages, no embedded attachments and no off-page text detected.
- Every page was visually inspected. Duplicate checkbox paragraphs in the sprint template were corrected; affected pagination and index pages were re-inspected. The website download copies are synchronized to the verified document bytes.

| Artifact | SHA-256 |
|---|---|
| `SGK-1.0-Handbook.docx` | `b397f526d61af8afcd14ce472b2656d553a080323ea3d21b3a38c1c5faa1acb7` |
| `SGK-1.0-Handbook.pdf` | `cc854d24f0b3d91a745524fdf9207dcd4c72467346b9d65bfe08f43403c3ea11` |

### Website and security checks

- Scoped application lint, TypeScript and the production build passed. The production dependency audit reported zero known vulnerabilities at check time; this is not a security guarantee or a penetration test. Native anchors are intentional in this Sites/Vinext reading application; the Next-specific client-link lint prescription is disabled only for application pages, with the runtime-compatibility reason recorded in the lint configuration. Feedback state updates occur in asynchronous response callbacks.
- Thirty local HTTP checks cover reading routes, anchored search results and empty results, separate-window reference links, missing resources, exact handbook downloads, anonymous request rejection, cross-origin rejection, input limits, parameterized storage, idempotent retry, identity minimization, cache controls and pagination.
- Browser inspection covered desktop and 390-pixel mobile layouts, mobile navigation, search, the anonymous sign-in boundary, section selection, and actual local suggestion submission/readback. A stored script-like test string rendered as text. One main landmark and a single page-level heading are retained.
- Test submissions are local only. Local database files, development cookies, credentials and preview state are excluded from the source snapshot and deployment archive. Production identity and invitation enforcement are supplied by Sites, not by the local mock identity.
- These are implementation and sequential validation results from the same primary agent. No independent human security, legal, accessibility certification, or full NIST-compliance assessment is claimed.

### Hosting and remaining decisions

Private publication is restricted to the supplied owner account, `dpiersol@cabq.gov`, with no groups or other invited viewers at the access check. Additional named viewers can be invited through Sites sharing controls. The review website is not public access merely because the SGK content classification is Public.

Sites is managed beta hosting that persists beyond this task; the computer need not remain on. Its documentation does not promise a fixed lifetime or uptime guarantee and says data residency is not supported at launch. The recommendation is to use this restricted review site now and evaluate a City-approved permanent policy home separately under FC-009. See [official Sites documentation](https://learn.chatgpt.com/docs/sites).

This publication does not create an SGK `1.0.0` candidate, tag, immutable final release, distribution baseline or effective City policy. The Enterprise AI Manager reviews the completed edition and exact evidence before the remaining candidate/gate/release decisions. CISO and Legal consultation continues separately, not as a build blocker. Training/onboarding follows final SGK approval; BuildTracker remains a separate effort.

### Confirmed publication identity

- **Website:** [SGK Governance Library](https://sgk-governance-library.dpiersol10852.chatgpt.site).
- **Hosting confirmation:** `succeeded`, September 11, 2026 at `18:50:21.909325 UTC`.
- **Sites project:** `appgprj_6aa43d66c2208191973e2aeb0edb1303`.
- **Sites publication:** version 3; `appgprj_6aa43d66c2208191973e2aeb0edb1303~appgver_7a689e78a24481918f2c69471f3c854e`.
- **Deployment:** `appgdep_6aa44d6110fc8191a721e7e29fcb1144`.
- **Exact pushed website source:** `273888a21732ade58d256dc9d00b1b667306fb74`.
- **Saved hosting archive content hash:** `sha256:cc7f9e2b921b2b8f8d08437eedac8677ff8c3c800da84185be09611f82c2648e`.
- **Handbook edition:** `1.0.0-dev.8`; the document hashes above are identical to the site's downloadable files. Sites publication numbers are platform revisions, not SGK semantic versions.
- **Validation tools:** Node.js 25.9.0; TypeScript 5.9.3; Ajv 8.20.0 with ajv-formats 2.1.1, strict Draft 2020-12 validation and union types enabled. `project.json` conforms to schema 3.0.0.

Earlier platform revisions were superseded during this build; version 3 is the final delivered review-site revision. The publication uses an isolated Sites source repository. It does not merge the SGK governance review branch into `main`.
