# Results

The two canonical raw result files, their run manifests, and their consolidated analysis directories are retained for reproducibility. Each canonical result contains 200 items judged under `naive`, `geval`, and `metricforge` by three model raters, for 1,800 logical judgments per dataset. Raw JSONL files may include superseded retry attempts; analysis uses the latest attempt for each item, condition, and model tuple.

Temporary runs and nested result folders remain ignored. Use a new raw result filename whenever the model, dataset sample, prompt condition, or MetricForge artifact version changes.