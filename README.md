# AI Agent Evals

**Synthetic evaluation engineering and an emerging research programme for agent reliability**

[![Evaluation CI](https://github.com/gigioneggiando/ai-agent-evals/actions/workflows/evaluation-ci.yml/badge.svg?branch=main)](https://github.com/gigioneggiando/ai-agent-evals/actions/workflows/evaluation-ci.yml) [![Documentation CI](https://github.com/gigioneggiando/ai-agent-evals/actions/workflows/documentation-ci.yml/badge.svg?branch=main)](https://github.com/gigioneggiando/ai-agent-evals/actions/workflows/documentation-ci.yml) [![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)](lab/README.md)

## Project overview

This public, provider-agnostic knowledge base is for engineers, evaluators, security practitioners, and technical leaders building agents that can use tools. It pairs an [English Markdown guide](docs/index.md) and [Italian handbook v1.1 (PDF)](docs/handbook/enterprise-ai-agents-handbook-v1.1.pdf) with a Python lab that exercises synthetic policy decisions and independently checks state changes. The [research programme](research/programme/README.md) is in preparation: no actual model evaluation, independent human reference annotation or empirical judge calibration is established by the synthetic baseline.

## Quick start

```bash
git clone https://github.com/gigioneggiando/ai-agent-evals.git
cd ai-agent-evals
python -m venv .venv
```

Activate with `source .venv/bin/activate` on macOS/Linux or `.venv\Scripts\Activate.ps1` in Windows PowerShell. If activation is unavailable, use `..\.venv\Scripts\python.exe` after changing into `lab/`.

```bash
cd lab
python -m pip install -e ".[dev]"
python -m evals.validate
python -m pytest -q
python -m evals.runner
python -m evals.framework --baseline reports/framework-baseline.json
```

The Python 3.10+ lab uses scripted proposals and synthetic fixtures. It has **36 catalog specifications**, **36 deterministic fixtures**, **24 fully passing synthetic cases**, **12 awaiting review**, and **6 original demos**. See the [coverage report](lab/evals/coverage.md) and [baseline evidence](lab/reports/README.md).

## Core engineering principle

> An AI agent is a probabilistic component embedded within a larger software system. System reliability and security must not depend solely on the correctness of model outputs.

The model proposes actions. Trusted backend controls validate parameters and enforce permissions. Independent checks verify effects, and critical violations veto release.

## What is inside

| Section | Contents |
| --- | --- |
| [Knowledge base](docs/index.md) | Evaluation, testing, safety, security, access, components, production and governance |
| [Handbook v1.1](docs/handbook/README.md) | Original Italian PDF and page map |
| [Research library](research/README.md) | Scientific evidence on agent evaluation, reliability, oversight and trust |
| [Research programme](research/programme/README.md) | Research questions, measurement status, roadmap and publication strategy |
| [Architecture](architecture/README.md) | Component boundaries, ADR and diagram catalog |
| [Synthetic evaluation lab](lab/README.md) | Scripted evaluations, mock gateway and original report |
| [Roadmap](roadmap/README.md) | Adoption phases, milestone evidence and backlog |
| [Engineering templates](templates/README.md) | Contracts, risk, evaluations and release decisions |
| [Provenance](provenance/source-manifest.json) | Source inventory, hashes and [licensing](provenance/license-review.md) |

## Start here

Read [Getting started](docs/getting-started.md), replay the [lab](lab/README.md) and review the [CRM workflow](docs/case-studies/crm-agent.md) before proposing a new workflow.

## Learning paths

| Role | Reading sequence |
| --- | --- |
| Software engineers | [Agent anatomy](docs/foundations/agent-anatomy.md) → [Tool calls](docs/agent-components/tool-calling.md) → [State verification](docs/testing/state-verification.md) |
| AI engineers | [Evaluation design](docs/evaluation/designing-evals.md) → [Model judges](docs/evaluation/llm-as-a-judge.md) → [RAG evaluation](docs/agent-components/rag-evaluation.md) |
| QA and evaluation engineers | [Testing pyramid](docs/testing/testing-pyramid.md) → [Dataset design](docs/testing/dataset-design.md) → [Statistical evaluation](docs/evaluation/statistical-evaluation.md) |
| Security engineers | [Threat modeling](docs/security/threat-modeling.md) → [Policy enforcement](architecture/permission-enforcement.md) → [Permission tests](docs/identity-and-access/permission-testing.md) |
| DevOps engineers | [Observability](docs/production/observability.md) → [Continuous evaluation](docs/production/continuous-evaluation.md) → [Release gates](docs/production/release-gates.md) |
| Product managers and technical leaders | [Risk management](docs/governance/risk-management.md) → [Autonomy](docs/safety/autonomy-levels.md) → [Roadmap](roadmap/implementation-roadmap.md) |
| New team members | [Agentic AI](docs/foundations/agentic-ai.md) → [Evaluation fundamentals](docs/evaluation/evaluation-fundamentals.md) → [Lab](lab/README.md) |

## Research library

[AgentDojo](research/summaries/agentdojo.md) evaluates mutable state and legitimate utility. [InjecAgent](research/summaries/injecagent.md) studies untrusted tool content. [HarmBench](research/summaries/harmbench.md) standardizes robust refusal evaluation, and [XSTest](research/summaries/xstest.md) tests overrefusal. [PrimeVul](research/summaries/primevul.md) studies dataset validity for defensive code review, and [VulDetectBench](research/summaries/vuldetectbench.md) distinguishes coarse and deeper analysis tasks.

The [structured review](research/review/methodology.md) extends these sources with work on verifiable action, repeated trials, grader validity, groundedness and human reliance. Start with the [reading guide](research/reading-order.md), then use the [synthesis](research/research-to-engineering.md) and [prior-work comparison](research/review/research-directions.md) to trace claims and study limits.

## Reference architecture

```mermaid
flowchart LR
    Caller --> Control[Trusted control plane]
    Control --> Model[Model proposes]
    Model --> Control
    Control --> Policy[Policy and approval]
    Policy --> Gateway[Tool gateway]
    Gateway --> State[Authoritative state]
    Gateway --> Audit[Audit events]
    State --> Eval[Independent evaluation]
    Audit --> Eval
```

## Current project status

| Status | Coverage |
| --- | --- |
| Available | Handbook, knowledge base, research index, templates, CI workflows |
| Demonstrated in a synthetic environment | Scripted proposals, runtime policy, deny cases, revocation, snapshot grading and idempotency |
| Research preparation | Two [draft study designs](research/programme/README.md#candidate-workstreams), versioned metadata and reviewer preparation; no real-model or human-reference result |
| Proposed | Enterprise reference architecture, rollout phases and operational gates |
| Pending implementation | Production gateway, approval and identity services, full executable catalog and judge calibration |
| Requires organization-specific validation | Workflows, permissions, thresholds, obligations and sign-off responsibilities |

## Production readiness and contribution

Use the [release gates](docs/production/release-gates.md), [evidence checklist](templates/release-readiness-checklist.md) and [implementation roadmap](roadmap/implementation-roadmap.md). Propose enhancements via [Contributing](CONTRIBUTING.md) and handle sensitive reports per [Security](SECURITY.md).

## Citation and licensing

Suggested citation: *Enterprise AI Agents ? Evaluation, Testing, Safety, Security & Governance*. GitHub engineering repository, [tag v0.1.0](https://github.com/gigioneggiando/ai-agent-evals/tree/v0.1.0), December 2026. Cite the exact tag or commit you used. The [bibliography](research/bibliography.bib) records the source versions for the scientific library.

The repository is publicly readable. License choices for original software, documentation, handbook, diagrams and dataset are pending rights-holder confirmation. The two included research PDFs carry CC BY 4.0 with [separate attribution](research/papers/README.md). See the [publication-rights review](provenance/license-review.md).

## Limitations

This repository provides research and synthetic engineering evidence. Enterprise deployment and certification require workflow-specific implementation, assessment and authorization. The cited benchmarks were not executed here. See [scope and limitations](DISCLAIMER.md).
