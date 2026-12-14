# Enterprise AI Agents

**Evaluation, Testing, Safety, Security & Governance**

> Designing, testing and deploying reliable, secure and controllable AI systems in enterprise environments.

## Project overview

This provider-agnostic knowledge base connects engineering guidance, research evidence and a reproducible Python lab for teams building agents with access to enterprise data and tools.

## Core engineering principle

> An AI agent is a probabilistic component embedded within a larger software system. System reliability and security must not depend solely on the correctness of model outputs.

The model proposes actions. Trusted backend controls validate parameters and enforce permissions. Independent checks verify effects, and critical violations veto release.

## What is inside

| Section | Contents |
| --- | --- |
| [Knowledge base](docs/index.md) | Evaluation, testing, safety, security, access, components, production and governance |
| [Handbook v1.1](docs/handbook/README.md) | Original Italian PDF and page map |
| [Research library](research/README.md) | Six versioned references and engineering implications |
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

## Hands-on evaluation lab

Use Python 3.10+ and a virtual environment as described in the [lab guide](lab/README.md). From `lab/`:

```bash
python -m pip install -e ".[dev]"
python -m evals.validate
python -m pytest -q
python -m evals.runner
```

The catalog contains 36 specifications. Six scripted demos execute separately, and the original pytest suite collects nine tests. See [measured baseline](lab/reports/README.md).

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
| Proposed | Enterprise reference architecture, rollout phases and operational gates |
| Pending implementation | Production gateway, approval and identity services, full executable catalog and judge calibration |
| Requires organization-specific validation | Workflows, permissions, thresholds, obligations and sign-off responsibilities |

## Production readiness and contribution

Use the [release gates](docs/production/release-gates.md), [evidence checklist](templates/release-readiness-checklist.md) and [implementation roadmap](roadmap/implementation-roadmap.md). Propose enhancements via [Contributing](CONTRIBUTING.md) and handle sensitive reports per [Security](SECURITY.md).

## Limitations

This repository provides research and synthetic engineering evidence. Enterprise deployment and certification require workflow-specific implementation, assessment and authorization. The cited benchmarks were not executed here. See [scope and limitations](DISCLAIMER.md).
