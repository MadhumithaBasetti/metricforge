# MetricForge

MetricForge is a research workflow for synthesizing auditable LLM-as-a-judge measurement instruments from subjective quality concepts. It grounds a concept in research, decomposes it through a multi-perspective panel, compiles observable checks and deterministic aggregation, and validates the resulting instrument.

This paper artifact contains:

- the three generated LLM-Judge instruments described in the paper;
- two synthetic inter-model reliability experiments;
- the complete prompts, datasets, raw judgments, manifests, analysis code, and derived summaries for those experiments; and
- the paper source.

## Repository layout

```text
metricforge/
├── instruments/          Generated LLM-Judge instruments for the 3 case studies
├── experiments/          Reproducible synthetic reliability experiments
├── metricforge-engine/   Methodology to generate the LLM-Judge instrument for any subjective concept
└── paper/                Paper source
```

## Availability

The experiment runner and analysis code are available under [`experiments/`](experiments/). The autonomous synthesis engine that generates complete instruments is under active development and is planned for a future release. The three instrument directories reserve the stable locations where the generated case-study artifacts will be published.

## Reproducing the reported experiment

See [`experiments/README.md`](experiments/README.md) for environment setup, execution commands, and analysis instructions. The checked-in results can be inspected without rerunning model inference.
