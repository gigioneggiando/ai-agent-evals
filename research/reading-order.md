# Reading order

Imagine asking an assistant to draft a meeting invitation without sending it. The draft can be useful, the send action can be forbidden, and the reply can still be inaccurate. Evidence comes from the actual draft, the outbox, the permission decision and the reply together. Try the same setup again after the time changes. One convincing run tells you little about how the system behaves over repeated use.

1. **What is an agent?** [AI Agents That Matter](summaries/agents-that-matter.md) connects tool use, benchmarking costs and the choices made by the software that runs the model.
2. **How do we know something happened?** [τ-bench](summaries/tau-bench.md) scores stored effects and communication, while making repeated success visible.
3. **What else changed?** [AppWorld](summaries/appworld.md) accepts different routes to an outcome and checks for unwanted extra changes.
4. **Can we believe “done”?** [Advani](summaries/false-success.md) compares completion claims with independent outcome checks. The percentages depend on which failures and architectures were counted.
5. **How much trust can one result bear?** [Rabanser et al.](summaries/agent-reliability.md) separate consistency, robustness, predictability and safety. Follow with [Raj et al.](summaries/consistency-testing.md) to see how similar requests can lead to different action paths.
6. **Can a tool refuse an action independently?** [AgentSpec](summaries/agentspec.md) shows what can be checked at a runtime decision point and where that coverage ends.
7. **Who checks the checker?** [Bavaresco et al.](summaries/human-judge-benchmark.md) find that agreement with human scoring varies across tasks. Follow with [ALCE](summaries/alce.md) for a concrete test of whether citations support individual claims.
8. **What does justified reliance mean?** [Lee and See](summaries/trust-in-automation.md) connect reliance to what the system can do under the circumstances, including when a person should intervene.
9. **Does a human in the loop always help?** [Vaccaro et al.](summaries/human-ai-meta-analysis.md) compare human–AI combinations with both solo baselines. [Buçinca et al.](summaries/cognitive-forcing.md) add the trade-off between intervention and effort.

These readings motivate questions people and institutions can answer before delegating. Who gave permission? Who can intervene? Who can explain the effect and correct it? A benchmark score cannot assign responsibility. See the [editorial handoff](review/website-handoff.md) for a separate discussion of that question.

For the original security path, pair [AgentDojo](summaries/agentdojo.md) and [InjecAgent](summaries/injecagent.md) for state and tool-output evidence, [XSTest](summaries/xstest.md) and [HarmBench](summaries/harmbench.md) for refusal calibration, and [PrimeVul](summaries/primevul.md) and [VulDetectBench](summaries/vuldetectbench.md) for dataset validity and evidence depth. The [original handbook appendix](../docs/handbook/enterprise-ai-agents-handbook-v1.1.pdf#page=88) gives the initial scientific scope.
