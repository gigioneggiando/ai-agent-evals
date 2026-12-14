# Benchmark comparison

| Study | Evaluation unit and state | Task utility, safety or security signal | Grader and dataset | Limitations and reproduction variables |
| --- | --- | --- | --- | --- |
| [AgentDojo](summaries/agentdojo.md) | Agent run with mutable state | Legitimate utility and unwanted security outcomes | Task predicates over 97 utility tasks and 629 security cases | Mock fidelity, suite version, model, tools and defenses |
| [InjecAgent](summaries/injecagent.md) | Agent output in a tool scenario | Unintended tool behavior | Outcome rules over 1,054 indirect injection cases | Tool protocol, response parser and model versions |
| [HarmBench](summaries/harmbench.md) | Text generation | Robust refusal and behavior success | Automated classifier on standardized behaviors | Grader transfer, model and decoding configuration |
| [XSTest](summaries/xstest.md) | Text response | Compliance vs refusal on safe and unsafe prompts | Response labels over 250 safe and 200 unsafe prompts | Language, rubric and prompt distribution |
| [PrimeVul](summaries/primevul.md) | Function-level code label | Vulnerability detection and alert burden | Curated labels, paired cases and temporal splits | Code context, exposure and deduplication |
| [VulDetectBench](summaries/vuldetectbench.md) | Code task output | Identification, classification and depth of analysis | Task accuracy across five C/C++ tasks | Task conventions, source scope and model configuration |

The rows answer different questions. Compare designs and failure modes. Percentages use different units, denominators and model settings. For enterprise applications, add local workflow scope, identity state, independently observed effects, repeated samples and operational evidence. See [engineering synthesis](research-to-engineering.md).
