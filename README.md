# MetricForge

MetricForge is a research workflow for synthesizing auditable LLM-as-a-judge measurement instruments from subjective quality concepts. It grounds a concept in research, decomposes it through a multi-perspective panel, compiles observable checks and deterministic aggregation, and validates the resulting instrument.

## GenAI&SE 2027 paper

**Give Me a Concept, I'll Give You a Judge: Autonomous, Research-Grounded Synthesis and Validation of LLM-Judge Instruments for Subjective Quality**

Madhumitha Basetti and Tezan Sahu

Use the [camera-ready PDF](paper/MetricForge-GenAISE-2027-camera-ready.pdf) for citation and results. The [original accepted submission](paper/MetricForge-GenAISE-2027-submitted.pdf) is retained for comparison. Its agreement table combined interval and ordinal estimates. Table 3 of the camera-ready version uses the same five-level ordinal scale for all three methods.

## Research artifacts

- the three generated LLM-Judge instruments described in the paper;
- two synthetic inter-model reliability experiments;
- the complete prompts, datasets, raw judgments, manifests, analysis code, and derived summaries for those experiments; and
- the two GenAI&SE paper PDFs.

## Repository layout

```text
metricforge/
├── instruments/          Generated LLM-Judge instruments for the 3 case studies
├── experiments/          Reproducible synthetic reliability experiments
├── metricforge-engine/   Overview of the synthesis workflow
└── paper/                Accepted submission and camera-ready PDFs
```

## Availability

The generated instruments cover [agent response quality](instruments/agent-response-quality/), [simulated-user conversation quality](instruments/simulated-user-conversation-quality/) and [AI opportunity value](instruments/ai-value-opportunity/). The experiment runner and analysis code are available under [`experiments/`](experiments/). The autonomous synthesis engine is under development and is not included.

## Reproducing the reported experiment

See [`experiments/README.md`](experiments/README.md) for environment setup, execution commands, and analysis instructions. The [results guide](experiments/results/README.md) explains the original execution logs, canonical judgments, agreement estimates and supplementary comparisons. You can reproduce the analyses without rerunning model inference.
