# Appendix — NIST Security, Privacy, AI, and Software Supply-Chain References

## Status and purpose

This appendix contains complete, unchanged copies of the five official NIST publications adopted as the SGK v1.0 security and privacy reference baseline. The local PDFs are included so developers, reviewers, managers, vendors, and AI agents begin from the same controlled source material even when external access is unavailable.

SGK translates the publications' applicable principles into the Constitution and operational rules. The PDFs provide the complete reference context; they do not replace SGK's explicit authority, applicability, evidence, gate, exception, or release requirements. Applicable law and formally adopted City policy remain controlling.

## Controlled publications

### Appendix A — NIST Cybersecurity Framework 2.0

- **Publication:** NIST CSWP 29, *The NIST Cybersecurity Framework (CSF) 2.0*
- **Status:** Final
- **Published:** February 26, 2024
- **SGK use:** Required organization- and project-level cybersecurity governance and risk-outcome reference using Govern, Identify, Protect, Detect, Respond, and Recover.
- **Included document:** [`NIST.CSWP.29.pdf`](NIST.CSWP.29.pdf)
- **Official publication page:** <https://csrc.nist.gov/pubs/cswp/29/the-nist-cybersecurity-framework-csf-20/final>
- **Official PDF:** <https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf>
- **DOI:** <https://doi.org/10.6028/NIST.CSWP.29>
- **Pages:** 32
- **SHA-256:** `3c31f46fee98cac0c4323453e5109291a213b4de7fef8c058af9bf67f717433c`

### Appendix B — NIST Secure Software Development Framework 1.1

- **Publication:** NIST SP 800-218, *Secure Software Development Framework (SSDF) Version 1.1: Recommendations for Mitigating the Risk of Software Vulnerabilities*
- **Status:** Final
- **Published:** February 2022
- **SGK use:** Required secure-software-development reference organized around Prepare the Organization, Protect the Software, Produce Well-Secured Software, and Respond to Vulnerabilities.
- **Included document:** [`NIST.SP.800-218.pdf`](NIST.SP.800-218.pdf)
- **Official publication page:** <https://csrc.nist.gov/pubs/sp/800/218/final>
- **Official PDF:** <https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf>
- **DOI:** <https://doi.org/10.6028/NIST.SP.800-218>
- **Pages:** 36
- **SHA-256:** `617746e553a9e2da49bfbd4eef0dfc3094758a39b869314e4173ac36605cde22`

### Appendix C — NIST Privacy Framework 1.0

- **Publication:** NIST CSWP 10, *NIST Privacy Framework: A Tool for Improving Privacy Through Enterprise Risk Management, Version 1.0*
- **Status:** Final
- **Published:** January 16, 2020
- **SGK use:** Required privacy-risk reference using Identify-P, Govern-P, Control-P, Communicate-P, and Protect-P.
- **Included document:** [`NIST.CSWP.01162020.pdf`](NIST.CSWP.01162020.pdf)
- **Official publication page:** <https://csrc.nist.gov/pubs/cswp/10/nist-privacy-framework-version-10/final>
- **Official PDF:** <https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.01162020.pdf>
- **DOI:** <https://doi.org/10.6028/NIST.CSWP.10>
- **Pages:** 43
- **SHA-256:** `58e1f2373e1c8a5782f7ddfce677fa9fc15e2d920ec0ab97ee754697e91bc2f0`

### Appendix D — NIST SSDF Community Profile for Generative AI

- **Publication:** NIST SP 800-218A, *Secure Software Development Practices for Generative AI and Dual-Use Foundation Models: An SSDF Community Profile*
- **Status:** Final
- **Published:** July 2024
- **SGK use:** Required applicability assessment for every project. When a project develops, integrates, or acquires an applicable AI model or AI system, its applicable practices become required project controls used with SSDF 1.1. AI-assisted coding alone does not automatically make the delivered project an AI system.
- **Included document:** [`NIST.SP.800-218A.pdf`](NIST.SP.800-218A.pdf)
- **Official publication page:** <https://csrc.nist.gov/pubs/sp/800/218/a/final>
- **Official PDF:** <https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218A.pdf>
- **DOI:** <https://doi.org/10.6028/NIST.SP.800-218A>
- **Pages:** 30
- **SHA-256:** `e088c8bc75716824dae7c36a987f408364638561d381ed001b5c12254a7b10d8`

### Appendix E — NIST Software Supply-Chain Security in DevSecOps CI/CD

- **Publication:** NIST SP 800-204D, *Strategies for the Integration of Software Supply Chain Security in DevSecOps CI/CD Pipelines*
- **Status:** Final
- **Published:** February 2024
- **SGK use:** Required applicability assessment for every project. When software components, repositories, build services, artifact systems, dependencies, or CI/CD pipelines are used, applicable supply-chain protections, provenance, integrity, inventory, and pipeline controls become required project controls.
- **Included document:** [`NIST.SP.800-204D.pdf`](NIST.SP.800-204D.pdf)
- **Official publication page:** <https://csrc.nist.gov/pubs/sp/800/204/d/final>
- **Official PDF:** <https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-204D.pdf>
- **DOI:** <https://doi.org/10.6028/NIST.SP.800-204D>
- **Pages:** 41
- **SHA-256:** `74e404d98c9dd74722b678246e5127ffeede71c4b80d0c631c995650128174e8`

## Currency decision

The Enterprise AI Manager adopts the most current **final** edition of each publication identified above for SGK v1.0. As verified on September 10, 2026:

- CSF 2.0 is the current final Cybersecurity Framework.
- SSDF 1.1 is the current final SSDF; SSDF 1.2 is a draft and is not binding in this SGK baseline.
- Privacy Framework 1.0 is the current final Privacy Framework; Privacy Framework 1.1 is an initial public draft and is not binding in this SGK baseline.
- SP 800-218A is the current final NIST SSDF community profile for generative AI and dual-use foundation models.
- SP 800-204D is the current final NIST publication for the identified DevSecOps CI/CD software-supply-chain scope.

Drafts MAY be monitored for future planning but MUST NOT silently replace the controlled final baseline. A newer final edition requires an SGK change record, impact assessment, accountable approval, updated local appendix copy, updated digest, and applicable migration plan.

## Integrity and update verification

The [`SHA256SUMS`](SHA256SUMS) file records the controlled local PDF digests. Verify the appendix from this directory with:

```sh
shasum -a 256 -c SHA256SUMS
```

The review record must compare the official NIST publication page, edition, status, DOI, and local digest before approving a baseline update. A changed external file, redirect, publication status, or final edition is a review trigger; it is not automatic authorization to replace the controlled appendix.
