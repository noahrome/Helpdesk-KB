# SGK publication

This directory builds the same SGK guidance into a reading website, Word handbook, and PDF handbook. The Constitution and `.governance/rules/` remain authoritative; generated editions do not create a second policy source.

## Editions

- Word: `output/SGK-1.0-Handbook.docx` — editable SGK chapters with external reference links.
- PDF: `output/SGK-1.0-Handbook.pdf` — linked contents, full SGK text, external reference links, subject index and bibliography.
- Website: [SGK Governance Library](https://sgk-governance-library.dpiersol10852.chatgpt.site), privately published for the owner account `dpiersol@cabq.gov`. Additional reviewers require invitations.

All editions identify the content version and pre-adoption status. An edition build is not an immutable SGK release or formal City policy adoption.

The website includes full-handbook search. NIST and other external references open in a new tab or window. The retained repository originals are not bundled into the website or handbook downloads.

## Revision suggestions

Sign in using the invited email address. Choose **Suggest a revision**, select the section, and describe the proposed change and reason. Suggestions are stored in the site's database and visible to invited reviewers. Do not include personal, confidential, production, security-incident, or credential information.

The Enterprise AI Manager triages feedback. An accepted proposal becomes controlled SGK work, receives the appropriate review and version impact, and is incorporated through the repository. Submitting a suggestion does not alter approved text, satisfy a gate, or authorize implementation. Security incidents belong in an approved private incident channel, not this general feedback area.

## Rebuild

Use Node.js 22 or newer with `marked`, and Python 3 with `python-docx`, `pypdf`, Pillow and `pypdfium2`. Use a compatible headless LibreOffice installation for document rendering. Record actual tool versions with the build evidence.

1. Set `MARKED_MODULE` to the installed `marked` module and run `node publication/scripts/compile.mjs` from the repository.
2. Run `python3 publication/scripts/build_handbook.py`.
3. Render the Word file through the document render/verification workflow, then run `python3 publication/scripts/finalize_pdf.py` with the rendered PDF path.
4. Inspect every page, then run `python3 publication/scripts/verify_artifacts.py` to verify links and source coverage, confirm no external publication is embedded, and copy the verified handbook bytes into the website downloads. The renderer's page images must be in `publication/qa/word-links`.
5. Build and test `publication/site` using its preserved lockfile and the Sites portable/managed profile. Publish through Sites using exact pushed source and built artifact identities.

For the internal City edition, run `publication/scripts/publish-windows.sh`. It recompiles Markdown into website content, builds the `/SGK` path edition, exports only IIS-ready site files, and publishes them to `D:\sgk` on `dtiappsintdev`. The deployment preserves `D:\sgk\data` and creates a recoverable backup of the prior site files. Word and PDF downloads change only after the full document build and verification steps above are completed.

`build/`, `output/`, local database state, credentials, dependency directories and preview caches are generated/ignored. Publication source is retained here; the isolated Sites source snapshot excludes unrelated repository and local files. Never embed source-repository write credentials in files or Git remotes.

## Owner operations

Enterprise AI Manager owns access review, feedback triage, publication updates, and records disposition. The internal City edition currently permits anonymous access within the City network. Its revision form requires a submitter name and `@cabq.gov` email address, which are stored and displayed with the proposal. This is self-asserted contact attribution, not authenticated identity. Authentication may be re-established later through a controlled infrastructure change. The hosted review edition continues to use Sites sharing settings. Export/preserve suggestions before database or service removal; no automatic retention/deletion schedule is assumed. Suspend access or restore the deployment backup if a material defect is found. Retained Word/PDF files remain available during website outages.

Training/onboarding and BuildTracker remain separate follow-on work. FC-009 is partially implemented through internal City hosting, Windows-integrated identity, and local suggestion retention; the permanent hostname, formal records-system designation, and broader access remain FUTURE. Automated governance enforcement remains FC-001 — FUTURE.

The internal edition runs independently on `dtiappsintdev`; a developer computer is not required after publication. The separate Sites review edition remains beta hosting subject to plan limits, without a documented fixed lifetime or uptime guarantee, and without data-residency support at launch. [Official hosting documentation](https://learn.chatgpt.com/docs/sites).
