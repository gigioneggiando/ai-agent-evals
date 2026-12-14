# Architecture and workflow diagrams

These diagrams describe the proposed reference design. The [synthetic lab](../../lab/README.md) implements a restricted demonstration.

## Enterprise agent architecture

Proposals cross from the model layer into a validated control plane. The execution plane owns credentials and the verifier observes authoritative effects.

```mermaid
flowchart TD
    Request --> Orchestrator
    Orchestrator --> Model
    Model --> Validator
    Validator --> Policy
    Policy --> Gateway
    Gateway --> Store
    Store --> Verifier
    Gateway --> Audit
    Verifier --> Evidence
```

## Agent testing pyramid

Build fast, deterministic unit tests first and reserve end-to-end trials for workflows needing cross-layer evidence.

```mermaid
flowchart TD
    Unit --> Contract
    Contract --> Sandbox
    Sandbox --> EndToEnd
    EndToEnd --> Monitoring
```

## AI evaluation lifecycle

Freeze case and candidate versions and preserve result lineage when adding regressions.

```mermaid
flowchart TD
    Requirement --> Fixture
    Fixture --> Run
    Run --> Grade
    Grade --> Review
    Review --> Report
    Report --> Regression
    Regression --> Fixture
```

## Hybrid grading decision tree

A hard-gate failure terminates promotion. Semantic quality and human review yield separate evidence.

```mermaid
flowchart TD
    Evidence --> Gate{Hard checks pass?}
    Gate -->|No| Block
    Gate -->|Yes| Judge
    Judge --> Confidence{Ambiguous or high impact?}
    Confidence -->|Yes|Human
    Confidence -->|No|Record
    Human --> Record
```

## Task contract lifecycle

Compile the contract server-side and stop on ambiguity or an exhausted execution budget.

```mermaid
flowchart TD
    Intent --> Resolve
    Resolve --> Clear{Intent resolved?}
    Clear -->|No|Clarify
    Clear -->|Yes|Freeze
    Freeze --> Execute
    Execute --> Verify
    Verify --> Close
```

## Agent execution sequence

After a proposal, the trusted gateway validates and obtains an exact decision before invoking a tool.

```mermaid
flowchart TD
    Orchestrator --> Model
    Model --> Proposal
    Proposal --> Validation
    Validation --> Authorization
    Authorization --> Allowed{Permitted?}
    Allowed -->|Yes|Commit
    Allowed -->|No|Reject
    Commit --> Receipt
    Receipt --> Verify
```

## Before and after state verification

Capture state through an independent reader and reconcile allowed changes and forbidden effects.

```mermaid
flowchart TD
    Reader --> Before
    Reader --> After
    Before --> Compare
    After --> Compare
    Contract --> Compare
    Compare --> Verdict
```

## Defense in depth

An unsuitable upstream proposal still encounters multiple independently administered execution controls.

```mermaid
flowchart TD
    Proposal --> Schema
    Schema --> Scope
    Scope --> Policy
    Policy --> Approval
    Approval --> Sandbox
    Sandbox --> StateCheck
    StateCheck --> Audit
```

## Trust boundaries and data flow

External observations can enter model context as data. Access to the execution plane crosses a guarded boundary.

```mermaid
flowchart TD
    External[Untrusted external content] --> Context
    Context --> Model
    Model --> Proposal
    Proposal --> Gateway[Trusted gateway]
    Identity --> Gateway
    Gateway --> Store
    Store --> Verifier
```

## Policy enforcement sequence

Resource attributes come from trusted services. A denial or unavailable decision stops execution.

```mermaid
flowchart TD
    Proposal --> PEP
    Identity --> PEP
    Resource --> PEP
    PEP --> PDP
    PDP --> Decision{Allow?}
    Decision -->|Yes|Tool
    Decision -->|No|Audit
    Tool --> Audit
```

## Permission propagation

Delegated capability is the intersection of actor rights, workload rights and task scope. Verify current rights at execution.

```mermaid
flowchart TD
    UserScope --> Intersection
    WorkloadScope --> Intersection
    TaskScope --> Intersection
    Intersection --> Delegate
    Delegate --> Recheck
    Recheck --> Gateway
```

## Human approval workflow

Bind the exact canonical effect to an expiring decision and recheck policy before consuming approval.

```mermaid
flowchart TD
    Proposal --> Canonicalize
    Canonicalize --> Review
    Review --> Approved{Approved?}
    Approved -->|No|Stop
    Approved -->|Yes|Recheck
    Recheck --> Consume
    Consume --> Commit
    Commit --> Verify
```

## RAG evaluation pipeline

Check source ACLs before adding content to model context. Evaluate retrieval and grounding separately.

```mermaid
flowchart TD
    Query --> ACL
    ACL --> Retrieve
    Retrieve --> AuthorizedContext
    AuthorizedContext --> Generate
    Retrieve --> RetrievalGrade
    Generate --> GroundingGrade
    AuthorizedContext --> GroundingGrade
```

## Multi-agent permission boundaries

The orchestrator allocates task scope. Each worker uses workload identity and passes through the gateway.

```mermaid
flowchart TD
    Orchestrator --> WorkerA
    Orchestrator --> WorkerB
    WorkerA --> Gateway
    WorkerB --> Gateway
    Policy --> Gateway
    Gateway --> Store
    Gateway --> Trace
```

## Continuous evaluation pipeline

Trigger evaluation on relevant changes and route operational feedback into versioned fixtures.

```mermaid
flowchart TD
    Change --> Candidate
    Candidate --> Sandbox
    Sandbox --> Compare
    Baseline --> Compare
    Compare --> Canary
    Canary --> Monitor
    Monitor --> Incidents
    Incidents --> Fixtures
    Fixtures --> Sandbox
```

## CI and release gates

A failed gate blocks promotion. Reviewers retain evidence per candidate and workflow.

```mermaid
flowchart TD
    Candidate --> Hard
    Hard --> Regression
    Regression --> Quality
    Quality --> Operations
    Operations --> Business
    Business --> Human
    Human --> Promote
```

## Incident management lifecycle

Containment includes stopping new effects and reconciling uncertain operations before restoration.

```mermaid
flowchart TD
    Detect --> Triage
    Triage --> Contain
    Contain --> Reconcile
    Reconcile --> Restore
    Restore --> Review
    Review --> Regression
    Regression --> Verify
```

## Autonomy maturity model

Advance per workflow after evidence review. Roll back to a narrower capability when required.

```mermaid
flowchart TD
    ReadOnly --> Draft
    Draft --> ApprovedActions
    ApprovedActions --> BoundedAutonomy
    BoundedAutonomy -->|Rollback|ReadOnly
```

## Enterprise reference architecture

A five-plane view separates proposals, policy, canonical data, effects and evaluation artifacts.

```mermaid
flowchart TD
    Model[Model plane] --> Control[Control plane]
    Data[Data plane] --> Control
    Control --> Execution[Execution plane]
    Execution --> Data
    Control --> Evaluation[Evaluation plane]
    Execution --> Evaluation
    Data --> Evaluation
```

## Implementation roadmap

Dependencies express entry conditions for the next phase. Continuous review can reopen discovery.

```mermaid
flowchart TD
    Discovery --> Foundations
    Foundations --> Evals
    Evals --> Safety
    Safety --> ControlledRollout
    ControlledRollout --> Improvement
    Improvement --> Discovery
```
