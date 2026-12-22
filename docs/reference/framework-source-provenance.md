# Organizational SDLC Framework Source and Repository Derivative

## Authority

The authoritative conceptual source for SGK v1.0 is **AI-Assisted Software Development Lifecycle Framework v1.0**, referenced in `project.json` as controlled record `AI-ASSISTED-SDLC-FRAMEWORK-V1.0` at `controlled-record:AI-Assisted-SDLC-Framework-v1.0`.

The controlled source is not silently replaced by a repository file. At the Finding 20 audit, the source supplied by the SGK owner had SHA-256 digest:

`18fb3a12ef7558cd94cd1fa5954c408cf859a9b861879bdece20f95092260ac6`

Access to the controlled source is obtained from the organizational SDLC authority as recorded in `project.json`.

## Repository Word derivative

`SDLC & Deliverance Governance Framework.docx` is retained as a **non-authoritative repository derivative**. It was committed with the initial SGK repository and is produced by the repository's document-formatting scripts. It broadly follows the authoritative framework's chapter structure, but its title, formatting, content organization, and bytes differ from the controlled source.

Its SHA-256 digest at Finding 20 remediation was:

`123c8d5f99aae49e18ddd2336b7d2831d5e72c5d14eabdf701a761e676a0b086`

The derivative:

- MUST NOT be treated as the organizational SDLC authority;
- MUST NOT override the controlled source, `GOVERNANCE.md`, or the approved artifact hierarchy;
- MUST NOT be edited, replaced, published as authoritative, or used to change City policy without explicit authorization and provenance review; and
- MAY be used only as a clearly labeled reference or formatting work product until an accountable authority assigns another controlled disposition.

The repository scripts `build_sdlc_framework.py` and `build_sdlc_framework_revised.py` are historical local formatting utilities for this derivative. They contain original-developer absolute paths, are nonportable, and are not supported SGK build tools. They are not governance authority, required developer onboarding steps, workflow enforcement, or the source of current SGK rules.

The Word derivative and both historical scripts are excluded from the governed SGK adoption baseline. A future distribution artifact MUST exclude them unless the release authority separately authorizes their inclusion as clearly labeled reference evidence. Cloning or templating this repository does not make them part of an adopting project's authority or required toolchain.

## Finding 20 disposition

The owner approved the Finding 20 NOW remediation and directed all approved changes. The safe, non-destructive disposition is to retain the existing Word file as the explicitly labeled non-authoritative derivative above while excluding it and its historical scripts from the governed adoption baseline and default SGK distribution. No Word bytes were edited, replaced, renamed, or removed.

Any later decision to replace it with a controlled copy, rename it, remove it from the distribution, or revise the authoritative framework requires a separate recorded authorization.
