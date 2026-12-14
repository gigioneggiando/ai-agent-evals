# Why Do Multi-Agent LLM Systems Fail?

`cemri2025` · Mert Cemri; Melissa Z. Pan; Shuyi Yang; Lakshya A. Agrawal; Bhavya Chopra; Rishabh Tiwari; Kurt Keutzer; Aditya Parameswaran; Dan Klein; Kannan Ramchandran; Matei Zaharia; Joseph E. Gonzalez; Ion Stoica · 2025 · NeurIPS 2025

Failure taxonomy and empirical traces. Relevant full-text sections reviewed on 2026-12-14. No withdrawal or correction notice found in the records inspected.
[2503.13657v3](https://arxiv.org/abs/2503.13657v3) · [Reviewed full text](https://arxiv.org/html/2503.13657v3) · [Publication status](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b1041e52d3be19f0a9bc491657488e4a-Abstract-Datasets_and_Benchmarks_Track.html) · [DOI](https://doi.org/10.52202/085713-4082)

**Design and measurement.** §§3–4 develop the Multi-Agent System Failure Taxonomy from a human-reviewed subset of traces and extend it with a validated LM-based annotation pipeline. The released collection has over 1,600 annotated traces across seven sampled frameworks. The coded unit is a failure observation in trace context.

**Findings and limits.** §§5.1–5.3 analyze system design, inter-agent misalignment and task verification, including reasoning–action mismatch and premature termination. Taxonomy agreement concerns the selected label scheme. Qualitative diagnosis and small interventions cannot attribute every effect independently of system or task selection.

**Implications for this lab.** Use the taxonomy as an initial codebook for phase-level divergence and non-exclusive causes, with blinding and a separate adjudication set. Relate to P05 and S03.

**Artifacts and rights.** MAST-Data and annotation tooling are linked in the paper. Model-derived annotation coverage differs from the original expert sample. Paper rights. [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) This entry is citation-only. See the [appraisal](../review/quality-appraisal.md#cemri2025).
