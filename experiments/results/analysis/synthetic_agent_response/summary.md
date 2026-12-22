# MetricForge Experiment Summary

Reliability is inter-model agreement across the configured fixed model raters.

| Scenario | Source | Dataset | Condition | Items | Raters | Parse rate | Mean | Five-level ordinal alpha | Native alpha (scale) | Coverage | Synthetic target accuracy |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| agent_response | synthetic | metricforge_synthetic_agent_response_v1 | geval | 200 | 3 | 1.000 | 0.680 | 0.835 | 0.835 (ordinal) | - | - |
| agent_response | synthetic | metricforge_synthetic_agent_response_v1 | metricforge | 200 | 3 | 0.960 | 0.800 | 0.820 | 0.968 (interval) | 0.861 | 0.879 |
| agent_response | synthetic | metricforge_synthetic_agent_response_v1 | naive | 200 | 3 | 0.977 | 0.472 | 0.728 | 0.728 (ordinal) | - | - |
