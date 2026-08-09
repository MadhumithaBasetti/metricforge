# MetricForge Engine

The MetricForge synthesis engine is under active development and is planned for a future release. The current artifact release includes generated judge prompts and manifests, synthetic evaluation datasets, the experiment runner, raw judgments, and analysis outputs, but not the autonomous synthesis implementation.

At a high level, the engine follows this process:

```mermaid
flowchart LR
    A[Concept description] --> B[Research grounding]
    B --> C[Multi-perspective panel]
    C --> D[Delphi synthesis]
    D --> E[Concept and observable tree]
    E --> F[Judge prompt and aggregation]
    F --> G[Probe-based validation]
    G -->|failed checks| B
    G --> H[Versioned measurement instrument]
```

The engine is responsible for research collection, panel construction, isolated synthesis, observable generation, prompt compilation, deterministic aggregation design, validation routing, and bounded regeneration. The released [`../experiments/`](../experiments/) package begins after instrument generation and applies the resulting prompts to evaluation datasets.
