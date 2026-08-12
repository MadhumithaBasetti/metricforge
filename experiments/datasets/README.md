# Synthetic Datasets

This release contains two synthetic evaluation datasets with 200 instances each:

- `synthetic/agent_response.jsonl`
- `synthetic/simulated_user.jsonl`

Each dataset has a sidecar manifest recording its scenario, sample count, seed, and content hash. Dataset items separate the evidence rendered to model raters from hidden fields used only by the analysis code.

Regenerate both datasets with:

```powershell
metricforge-exp prepare --samples 200 --seed 42
```

The checked-in files are the exact datasets used for the reported experiment.
