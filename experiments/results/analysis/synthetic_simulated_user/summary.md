# MetricForge Experiment Summary

Reliability is inter-model agreement across the configured fixed model raters.

| Scenario | Source | Dataset | Condition | Items | Raters | Parse rate | Mean | Alpha | Coverage | Synthetic target accuracy |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| simulated_user | synthetic | metricforge_synthetic_simulated_user_v1 | geval | 50 | 3 | 1.000 | 0.567 | 0.621 | - | - |
| simulated_user | synthetic | metricforge_synthetic_simulated_user_v1 | metricforge | 50 | 3 | 0.907 | 0.752 | 0.770 | 0.752 | 0.906 |
| simulated_user | synthetic | metricforge_synthetic_simulated_user_v1 | naive | 50 | 3 | 0.967 | 0.562 | 0.385 | - | - |
