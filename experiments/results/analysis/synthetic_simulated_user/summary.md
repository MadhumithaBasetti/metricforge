# MetricForge Experiment Summary

Reliability is inter-model agreement across the configured fixed model raters.

| Scenario | Source | Dataset | Condition | Items | Raters | Parse rate | Mean | Five-level ordinal alpha | Native alpha (scale) | Coverage | Synthetic target accuracy |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| simulated_user | synthetic | metricforge_synthetic_simulated_user_v1 | geval | 200 | 3 | 1.000 | 0.560 | 0.589 | 0.589 (ordinal) | - | - |
| simulated_user | synthetic | metricforge_synthetic_simulated_user_v1 | metricforge | 200 | 3 | 0.917 | 0.760 | 0.720 | 0.782 (interval) | 0.749 | 0.909 |
| simulated_user | synthetic | metricforge_synthetic_simulated_user_v1 | naive | 200 | 3 | 0.970 | 0.554 | 0.446 | 0.446 (ordinal) | - | - |
