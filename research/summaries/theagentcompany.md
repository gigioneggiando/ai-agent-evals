# TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks

`xu2025` · Frank F. Xu; Yufan Song; Boxuan Li; Yuxuan Tang; Kritanjali Jain; Mengxue Bao; Zora Z. Wang; Xuhui Zhou; Zhitong Guo; Murong Cao; Mingyang Yang; Hao Yang Lu; Amaad Martin; Zhe Su; Leander Maben; Raj Mehta; Wayne Chi; Lawrence Jang; Yiqing Xie; Shuyan Zhou; Graham Neubig · 2025 · NeurIPS 2025

Workplace benchmark. Relevant full-text sections reviewed on 2026-12-14. The pinned arXiv record describes its own text as a preprint. The proceedings establish publication of the work.
[2412.14161v3](https://arxiv.org/abs/2412.14161v3) · [Reviewed full text](https://arxiv.org/html/2412.14161v3) · [Publication status](https://papers.neurips.cc/paper_files/paper/2025/hash/0d744742f6fac4d1134c019b7cef3c8a-Abstract-Datasets_and_Benchmarks_Track.html)

**Design and measurement.** §§3–6 describe a simulated software company with workplace services, configured starting states and hand-authored checkpoints. The 175-task evaluation reports complete success, checkpoint credit, steps and cost. The compared unit is an agent configuration under a task and environment.

**Findings and limits.** §§7.1–7.3 and Table 1 show that the full-completion score and progress score differ. Qualitative failure examples highlight interface and collaboration friction. The company is simulated, checkpoints are authored for this environment, and run-level uncertainty across repeated samples is not established by Table 1.

**Implications for this lab.** Keep progress and cost visible, while preserving non-compensable authorization and evidence gates. Map to the v0.4 protocol's task and resource reporting rather than extrapolating across jobs.

**Artifacts and rights.** Initialization and evaluation scripts are described in §5.3. See the paper's artifact links for environment requirements. Paper rights. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#xu2025).
