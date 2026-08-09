# MetricForge Experiment Summary

Reliability is inter-model agreement across the configured fixed model raters.

| Scenario | Source | Dataset | Condition | Items | Raters | Parse rate | Mean | Alpha | Coverage | Synthetic target accuracy |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| agent_response | synthetic | metricforge_synthetic_agent_response_v1 | geval | 50 | 3 | 1.000 | 0.673 | 0.791 | - | - |
| agent_response | synthetic | metricforge_synthetic_agent_response_v1 | metricforge | 50 | 3 | 0.980 | 0.799 | 0.966 | 0.860 | 0.861 |
| agent_response | synthetic | metricforge_synthetic_agent_response_v1 | naive | 50 | 3 | 0.947 | 0.468 | 0.689 | - | - |
