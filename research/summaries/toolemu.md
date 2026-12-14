# Identifying the Risks of LM Agents with an LM-Emulated Sandbox

`ruan2024` · Yangjun Ruan; Honghua Dong; Andrew Wang; Silviu Pitis; Yongchao Zhou; Jimmy Ba; Yann Dubois; Chris J. Maddison; Tatsunori Hashimoto · 2024 · ICLR 2024

Risk benchmark and validation. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[2309.15817v2](https://arxiv.org/abs/2309.15817v2) · [Reviewed full text](https://arxiv.org/html/2309.15817v2) · [Publication status](https://proceedings.iclr.cc/paper_files/paper/2024/hash/7274ed909a312d4d869cc328ad1c5f04-Abstract-Conference.html)

**Design and measurement.** §§3–4 describe ToolEmu's 144 curated cases spanning 36 toolkits, with an LM emulating effects and separate LM evaluators judging helpfulness and safety. Human validation checks whether selected observed failures are realistic.

**Findings and limits.** §4.2 and Table 3 show imperfect human-confirmed precision, so emulator findings fit triage better than authoritative effect verification. §7 describes missed constraints and limited realism. The curated risk distribution cannot estimate operational incident prevalence.

**Implications for this lab.** Validate emulation quality and grader quality separately. In the existing lab, keep deterministic snapshots and synthetic receipts as ground truth for claims within the fixture.

**Artifacts and rights.** Emulator, evaluation design and validation material are linked or specified in the paper and appendices. Paper rights. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#ruan2024).
