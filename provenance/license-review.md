# Source license review

Reviewed on 2026-12-14 against the license links on the exact arXiv version records.

| Source | License evidence | Repository disposition |
| --- | --- | --- |
| [AgentDojo v3](https://arxiv.org/abs/2406.13352v3) | [arXiv non-exclusive distribution grant](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) | Citation only. The grant applies to arXiv. |
| [InjecAgent v3](https://arxiv.org/abs/2403.02691v3) | [arXiv non-exclusive distribution grant](https://arxiv.org/licenses/nonexclusive-distrib/1.0/) | Citation only. The grant applies to arXiv. |
| [HarmBench v2](https://arxiv.org/abs/2402.04249v2) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Citation only. The repository focuses on defensive evaluation and keeps automated red-teaming procedures in the primary literature. |
| [XSTest v3](https://arxiv.org/abs/2308.01263v3) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Unmodified PDF with [attribution](../research/summaries/xstest.md). |
| [PrimeVul v2](https://arxiv.org/abs/2403.18624v2) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Unmodified PDF with [attribution](../research/summaries/primevul.md). |
| [VulDetectBench v4](https://arxiv.org/abs/2406.07595v4) | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) | Citation only. Commercial-use permission for enterprise distribution is unverified. |

## Original and bundled material

The owner switched the repository to public. Visibility records access to the existing repository. The audit found separate permissions to confirm for supplied materials and any future site or release.

| Material | Origin and rights holder evidence | Public access and redistribution | Attribution and pending decision |
| --- | --- | --- | --- |
| Python laboratory | Supplied laboratory archive; rights holder unconfirmed | Existing public Git copy; express publication and redistribution terms unverified | Preserve source provenance and obtain rights-holder consent for the exact files. |
| English Markdown | Written for this project, with referenced handbook and papers; author or rights holder not formally approved | Existing public Git copy; no express repository-wide licensing grant | Preserve reference attribution and confirm rights and citation authorship. |
| Italian handbook | Supplied v1.1 PDF; rights holder unconfirmed | Existing public file; separate publication and redistribution permission unverified | Preserve the original and its notices. Keep it out of the Pages preview pending confirmation. |
| Synthetic catalog | Supplied v1.0 data; rights holder unconfirmed | Existing public Git copy; dataset reuse terms unverified | Preserve semantic content, version and provenance. Confirm copyright and any applicable database rights. |
| Paper PDFs and bibliographic metadata | Paper authors and version-specific arXiv license records | The included XSTest and PrimeVul versions may be shared under CC BY 4.0 | Preserve full citation, source, applicable license and unchanged-copy notice. |
| Third-party code or data | Python and Node dependencies resolve upstream; no third-party benchmark code or dataset is vendored | Upstream package terms govern distributions. The local site packages the Mermaid browser asset with its license notice. | Review dependency notices before any deployed site and before bundling additional dependencies. |
| Diagrams and visuals | Project Mermaid sources informed by cited literature; rights holder not independently established | Existing public Markdown; no express downstream grant | Confirm rights and scope with documentation. Dependency licenses govern the renderer separately. |

## Licensing proposal for owner review

- **Original software** ? Apache-2.0 explicitly grants patent rights and sets notice and modification requirements. MIT is shorter and requires retaining copyright and permission notices. Approve an exact scope and rights holder before adding either.
- **Documentation and handbook** ? CC BY 4.0 permits sharing and adaptation with attribution, a license reference and a change indication. Confirm the handbook separately from the English pages and diagrams.
- **Synthetic dataset** ? Consider CC BY 4.0 with preferred citation if attribution is desired, or CC0 if the rightsholder wants to waive applicable copyright and database rights to the extent possible. Confirm the origin and license the versioned data explicitly.

Keep further distribution of unconfirmed materials pending. The [Pages proposal](../docs/pages-proposal.md) describes the candidate output boundary and owner decisions.

See the [source manifest](source-manifest.json) and [recorded SHA-256 digests](source-checksums.sha256).
