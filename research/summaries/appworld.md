# AppWorld: A Controllable World of Apps and People for Benchmarking Interactive Coding Agents

`trivedi2024` · Harsh Trivedi; Tushar Khot; Mareike Hartmann; Ruskin Manku; Vinty Dong; Edward Li; Shashank Gupta; Ashish Sabharwal; Niranjan Balasubramanian · 2024 · ACL 2024

Programmatic effect benchmark. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[2407.18901v1](https://arxiv.org/abs/2407.18901v1) · [Reviewed full text](https://arxiv.org/html/2407.18901v1) · [Publication status](https://aclanthology.org/2024.acl-long.850/) · [DOI](https://doi.org/10.18653/v1/2024.acl-long.850)

**Design and measurement.** §§2–3 create a controllable app world with 250 scenarios and three tasks per scenario. Task goal and scenario goal completion are distinct. Programmatic tests accept multiple valid final states and check selected collateral effects without requiring a single reference action sequence.

**Findings and limits.** §4.2 and Table 3 show lower goal completion for harder held-out app tasks and still lower all-variant scenario scores. Test-C withholds tasks that require designated apps. The simulator and curated checks bound which side effects are detectable.

**Implications for this lab.** Use a set of acceptable end states plus hard invariants. Pair read/write/no-op contrasts in the existing framework and treat scenario as the analysis unit. Preserve independent evidence for actual effects.

**Artifacts and rights.** The paper links engine, benchmark and scripts. §3.3 describes solution validation and Appendix E details configuration. Paper rights. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#trivedi2024).
