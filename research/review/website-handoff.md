# Handoff for After the Center and the personal site

The editorial question is *What does it mean to be human when intelligence is no longer ours alone?* The engineering project asks a narrower question about independently observable evidence for delegating an action. This brief provides source-backed material for a later site phase. It contains no scientific result about the value of a person or a single ranking of intelligence.

## Verifiable project facts

- Public repository [ai-agent-evals](https://github.com/gigioneggiando/ai-agent-evals). Framework `0.3.0`, verified fixture baseline [78de9286](https://github.com/gigioneggiando/ai-agent-evals/commit/78de9286ba9c53d45c169a2ccd337bb707077f73). The baseline records 36 deterministic synthetic fixtures, 24 overall synthetic passes, 12 partial verifications and six legacy demonstrations. [Evaluation CI](https://github.com/gigioneggiando/ai-agent-evals/actions/runs/49280079302)
- The repository contains a reproducible offline lab for examining whether an AI agent's requested actions are authorized, what verifiable effects occur, and whether its report matches the observations. The documented evidence comes from scripted simulations.
- [Presentation schema](../../lab/evals/research/presentation.schema.json) and [synthetic example](../../lab/evals/research/presentation.example.json) separate illustration from measurement. [Architecture sources](../../architecture/diagrams/README.md), [research catalog](screening.md), [bibliography](../bibliography.bib) and [reader's path](../reading-order.md) provide the material behind a project card. Public artwork or diagrams need rights approval first.

## Claim and source brief

| Editorial bridge | Evidence-supported statement | Boundary |
| --- | --- | --- |
| **Intention and action** | In a controlled workflow one may verify the requested and prohibited effects independently of the assistant's words. [τ-bench](../summaries/tau-bench.md) · [AppWorld](../summaries/appworld.md) | These suites know the goal and have access to task state. Real requests can be under-specified or contested. |
| **Knowledge and evidence** | Completion claims can conflict with independent outcomes, and citations can fail to support statements. [Advani](../summaries/false-success.md) · [ALCE](../summaries/alce.md) | The false-success study is early evidence on selected benchmarks. Checking that a source supports a statement leaves source authority and freshness to be assessed. |
| **Trust and autonomy** | Appropriate reliance depends on context and capability. People can weigh an interruption differently from the errors it prevents. [Lee and See](../summaries/trust-in-automation.md) · [Buçinca et al.](../summaries/cognitive-forcing.md) | The intervention result is from a bounded decision experiment. An approval click alone is a poor proxy for meaningful oversight. |
| **Agency and responsibility** | Delegation frameworks can identify who authorizes or monitors an action. Human–AI performance depends on the task and comparator. [Intelligent AI Delegation](../summaries/intelligent-delegation.md) · [Vaccaro et al.](../summaries/human-ai-meta-analysis.md) | Delegation is a conceptual source here. Comparative performance data cannot determine moral, institutional or legal responsibility. |

A benign illustration for later use is an assistant helping schedule a meeting. It can draft an invitation, ask who should be included, or report a blocked send. An observer checks the calendar and outbox independently. This is a way to explain the distinction between suggested action, permission and effect.

## Optional editorial reading

These works belong in a separate editorial reading path. They are outside the scientific count and serve as prompts for reflection. Edition or publication metadata was verified. The proposed questions are editorial.

- **G. E. M. Anscombe, _Intention_, second edition**, first Harvard University Press paperback, 2000. What makes a movement or event an intentional action under a description? [Edition record](https://search.worldcat.org/title/1031733857)
- **Hannah Arendt, _The Human Condition_, second edition**, University of Chicago Press reissue with a foreword by Danielle Allen and introduction by Margaret Canovan. How should a discussion of action and human agency differ from one about productive output? [Publisher record](https://press.uchicago.edu/ucp/books/book/chicago/H/bo29137972.html)
- **Annette Baier, “Trust and Antitrust”, _Ethics_ 96(2), 1986.** What do relationships of trust put at risk, and who is vulnerable when confidence is misplaced? [Publisher record](https://www.journals.uchicago.edu/doi/10.1086/292745)

After the Center can explore meaning, authorship, creativity and responsibility using philosophy and lived experience on their own terms. Research evidence may motivate a question or constrain a factual claim. Technical reliability measures cannot answer what makes a life valuable.

## Publication boundary

Use links, original descriptions and properly scoped implementation facts after editorial review. Publication of the handbook, original documents or diagrams, dataset material and new third-party artifacts depends on the relevant permission and [issue #29](https://github.com/gigioneggiando/ai-agent-evals/issues/29). Keep reviewer material, checkpoint metadata, manuscripts and challenge material outside public site content. The NextGen Cybersecurity challenge requires its own permission and publication review. This handoff is independent of the website, Argo and Panoptes.
