# Search and citation-tracing record

Executed **2026-12-14**. Discovery used web search with scholarly domain filters where indicated, followed by direct primary records. Result counts from broad web search were unavailable. Queries were sent in batches and interleaved results did not make per-query counts reliable. The [screening register](screening.md) is the deduplicated decision log.

## Discovery queries

| ID | Exact search query | Material followed |
| --- | --- | --- |
| W1 | agent benchmark final state trajectory task completion self reported outcome agent evaluation AgentBoard AgentBench WorkArena OSWorld self report | OSWorld as an adjacent embodiment benchmark. |
| W2 | LLM agent evaluation repeated trials semantically equivalent instructions reliability variance Towards a Science of AI Agent Reliability Consistency as a Testable Property citations | Rabanser and Raj versions, follow-up survey and trajectory methods. |
| W3 | LLM agent harness model independent runtime enforcement authorization AgentSpec Intelligent AI Delegation citations reference monitor Agent Security Bench | AgentSpec proceedings and boundary checks, delegation and control scope. |
| W4 | LLM-as-judge bias validity calibration human agreement MT-Bench LLMBar JudgeBench Chatbot Arena limitations G-Eval | Preference versus objective labels, judge validity and withdrawal. |
| W5 | RAG evaluation grounded citation entailment human annotation ALCE RAGTruth citation faithfulness RAG source attribution | Citation precision and recall, response and span labels, shift evidence. |
| W6 | appropriate reliance human AI complementarity automation bias cognitive forcing delegation Lee See Buçinca Vaccaro Schemmer appropriate reliance | Foundational model, intervention study, synthesis and Schemmer. |
| W7 | agent benchmark contamination reproducibility cost AI Agents That Matter AgentHarm SWE-bench contamination realistic security vulnerability dataset Secure software engineering | Cost/holdouts and SWE-bench Verified reassessment. |
| W8 | AI agents task reliability language model fine tuning LoRA agent tool use generalization benchmark comparison matched base controlled | Specialization coverage remained limited, with no core LoRA performance claim. |
| W9 | agent false success silent failure AppWorld completion claims 75.8% arxiv 2026 | Direct false-success study, AppWorld and SecondChance. |
| W10 | Emerging Trends in AI Agent Evaluation Princeton arxiv citation 2026 Kapoor | Authors' October survey followed as a field map. |
| W11 | Vaccaro Almaatouq Malone When combinations humans AI useful PMC full text meta analysis | Published study, open copy and preregistration. |
| W12 | The Alternative Annotator Test for LLM-as-a-Judge statistical human reference primary ACL arxiv | ACL paper and subsequent resampling preprint. |
| W13 | Laban Schnabel Neville 2026 LLM unreliable delegates arxiv editing lost content | DELEGATE-52, then the related intent-mismatch preprint. |
| W14 | Why Succeeded Is Not Enough Four Axes for Measuring Production Agents DOI 3861055 | Crossref metadata and workshop schedule. |
| W15 | Policy Placement and Evidence Access in Multi-Agent EHR Workflows | Forward hit verified at the arXiv record and its methods. |
| W16 | SWE-bench ICLR 2024 OpenReview SWE-bench Verified task tests human validation official benchmark contamination | Original design located. Vendor reassessment retained as secondary methodological context. |

Exact-title and identifier verification queries combined each work's title or arXiv ID with its claimed venue, author or DOI. In particular, venue searches included `site:proceedings.mlr.press Rabanser Kirgis Towards a Science of AI Agent Reliability 306`, `site:openreview.net "AI Agents That Matter" Kapoor Stroebl forum`, `site:aclanthology.org InjecAgent Zhan 2024 findings XSTest Rottger NAACL` and `"Evaluating Conversational Agents in a Dual-Control Environment" proceedings Barres conference 2026`. Direct publisher and archive opens superseded snippets for citations. Browser challenges at some publisher URLs were handled with proceedings versions, author-hosted copies or the indexed original PDF pages.

## Sources and bounded citation checks

- **Primary records and full text.** arXiv exact versions and HTML, ACL Anthology, PMLR, ICLR and NeurIPS proceedings, NeurIPS program, OpenReview, ICSE Research Track, ACM and SAGE DOI records, Harvard and Iowa author-hosted texts, and the Nature Human Behaviour article and open manuscript. Crossref was consulted for the sampled workshop DOI. No Google Scholar or Scopus query is represented here. The Semantic Scholar API availability probe returned HTTP 429 and supplied no results.
- **Backward.** Rabanser's reference list and §§3/F link τ-bench evaluation to the reliability profile. Kapoor §4 and references point to τ-bench and reproducible evaluation practice. τ²-Bench §2 points to the original τ-bench setup. Tomašev §2.3 cites prior work on delegation in hybrid teams and §4 discusses permission and verifiable completion. JudgeBench §§2–3 compare preference judging and correctness, with Zheng as a predecessor. Bavaresco's appendix identifies LLMBar reuse. The Vaccaro article and preregistration trace complementarity and appropriate reliance antecedents. These checks connect concepts and study designs. They do not prove independent replications.
- **Forward.** OpenAlex `works?search=<exact title>&per_page=5` was used once per seed below. After matching a title in the first page, `works?filter=cites:<ID>&sort=publication_date:desc&per_page=6` retrieved a bounded recent sample. The index counts below describe query breadth only. Titles were triaged for overlap, dates and usable primary sources. The broader search located direct overlap not surfaced in every six-record sample.

| Exact OpenAlex search title | Matched work | Search hits | Indexed forward hits | Forward titles skimmed |
| --- | --- | ---: | ---: | ---: |
| Towards a Science of AI Agent Reliability | [W7130615426](https://openalex.org/W7130615426) | 199618 | 152 | 6 |
| Intelligent AI Delegation | [W7128811785](https://openalex.org/W7128811785) | 20063 | 76 | 6 |
| A Benchmark for Tool-Agent-User Interaction in Real-World Domains | [W4399836817](https://openalex.org/W4399836817) | 133779 | 2040 | 6 |
| AI Agents That Matter | [W4400337927](https://openalex.org/W4400337927) | 514463 | 555 | 6 |
| Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena | [W7133239970](https://openalex.org/W7133239970) | 15195 | 15747 | 6 |
| JudgeBench A Benchmark for Evaluating LLM-based Judges | [W4403583114](https://openalex.org/W4403583114) | 541 | 449 | 6 |
| When combinations of humans and AI are useful A systematic review and meta-analysis | [W4403839497](https://openalex.org/W4403839497) | 66937 | 1457 | 6 |

The τ-bench and Kapoor forward lists surfaced an EHR policy-placement study and the Four Axes workshop paper. The EHR preprint was retained as close supplementary overlap and the workshop paper as metadata only. Recent judge and human–AI hits were often domain-specific, indirect, or outside this review's date window. They were not promoted into the core set. The archived and venue versions of Bavaresco et al. were counted once. Full decisions and limits are in the [screening register](screening.md).
