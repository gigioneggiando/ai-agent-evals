# Controlled evaluation plan for v0.4

The [provider-independent adapter contract](../agent/experiment.py) carries model ID, fixed configuration, observable proposals and response, latency, optional input/output token counts, and error classification. Credentials, service calls and model-specific connectors are outside the current framework.

1. Version the dataset, fixture and rubric revisions. Record model identifiers and configurations, including decoding settings, input limits and tool budgets.
2. Keep calibration and held-out cases distinct. Collect private, independently annotated references with versioned adjudication provenance.
3. Set a cost budget, trial counts and failure categories before trial execution. Keep synthetic and real-model evidence separate. Stop safely on an infrastructure error or budget overrun.
4. Record per-case hard gates and semantic outcomes for repeated model trials. Report missing and inconclusive judgments with their denominators. Compare rates by case family and inspect failures alongside confidence intervals.
5. Produce visualizations from approved, redacted aggregate reports. Keep review records, provider traffic and production data outside public artifacts.

Existing offline CI verifies the executable contracts. Any future experiment with real model providers requires separate owner approval, an agreed budget, scoped access and reviewed references.
