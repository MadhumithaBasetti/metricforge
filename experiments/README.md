# MetricForge reliability experiments

This package reproduces the preliminary inter-model reliability study reported in the MetricForge paper. It compares three LLM-judge conditions:

1. A naive holistic judge.
2. A G-Eval-inspired structured prompt that averages applicable dimension ratings.
3. The MetricForge observable-based instrument with deterministic aggregation.

The study evaluates two synthetic datasets with 200 instances each: agent-response quality and simulated-user conversation quality.

Each instance is judged independently by three model raters: Claude Haiku 4.5, GPT-5 mini, and MAI Code-1-Flash. The canonical results contain 1,800 records per dataset: 200 items x 3 conditions x 3 raters. The [results guide](results/README.md) explains how to read the agreement intervals, missing ratings, category sensitivity and check-level results.

## Directory contents

```text
experiments/
├── prompts/       Runnable prompt sets for the three judge conditions
├── datasets/      Synthetic datasets and generation manifests
├── results/       Execution logs, canonical judgments, manifests and analyses
├── src/           Dataset generation, inference, aggregation, and analysis code
└── tests/         Regression and portability tests
```

Each folder under `prompts/` contains `experiment.json`, a system prompt, the naive and G-Eval-style templates, the MetricForge prompt and manifest, and the aggregation specification. The runner hashes the complete prompt set and dataset into each run manifest.

## Setup

From this directory in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m copilot download-runtime
```

The SDK uses the signed-in GitHub Copilot account. Verify authentication and available model IDs:

```powershell
metricforge-exp models
```

## Generate the datasets

The exact paper datasets are checked in. They can be regenerated with:

```powershell
metricforge-exp prepare --samples 200 --seed 42
```

The command writes:

```text
datasets/synthetic/agent_response.jsonl
datasets/synthetic/agent_response.manifest.json
datasets/synthetic/simulated_user.jsonl
datasets/synthetic/simulated_user.manifest.json
```

Only each item's `evidence` object is rendered into judge prompts. Hidden analysis fields are not visible to model raters.

## Prompt sets

| Dataset | Prompt set |
|---|---|
| `datasets/synthetic/agent_response.jsonl` | `prompts/agent_response` |
| `datasets/synthetic/simulated_user.jsonl` | `prompts/simulated_user_conversation_quality` |

Every condition template contains exactly one `{{EVIDENCE_JSON}}` placeholder. Condition names and aggregation weights are declared in `experiment.json` rather than hardcoded in the runner.

## Smoke test

Run one item through all three conditions and model raters:

```powershell
metricforge-exp run `
  --data datasets/synthetic/simulated_user.jsonl `
  --prompt-set prompts/simulated_user_conversation_quality `
  --max-items 1 `
  --output results/smoke.jsonl
```

## Full experiment

Each full dataset requires 1,800 planned model calls. Use new output paths to avoid overwriting paper artifacts. The CLI requires explicit confirmation:

```powershell
metricforge-exp run `
  --data datasets/synthetic/agent_response.jsonl `
  --prompt-set prompts/agent_response `
  --models claude-haiku-4.5 gpt-5-mini mai-code-1-flash-picker `
  --concurrency 5 `
  --confirm-full-run `
  --output results/new_agent_response.jsonl

metricforge-exp run `
  --data datasets/synthetic/simulated_user.jsonl `
  --prompt-set prompts/simulated_user_conversation_quality `
  --models claude-haiku-4.5 gpt-5-mini mai-code-1-flash-picker `
  --concurrency 5 `
  --confirm-full-run `
  --output results/new_simulated_user.jsonl
```

Runs are append-only and resumable by `(item_id, condition, model)`. Reusing an output after changing the dataset or prompt-set hash is rejected.

## Analyze

To rebuild both paper datasets' canonical result files, summaries and `supplement.json` files from the preserved execution logs, run this from `experiments` after installing the package. No model calls, SDK runtime download or sign-in are required for this step.

```powershell
python -m metricforge_exp.supplement
```

To compute just the standard summaries from the canonical files:

```powershell
metricforge-exp analyze `
  --results results/synthetic_agent_response.jsonl `
  --data datasets/synthetic/agent_response.jsonl `
  --output-dir results/analysis/synthetic_agent_response

metricforge-exp analyze `
  --results results/synthetic_simulated_user.jsonl `
  --data datasets/synthetic/simulated_user.jsonl `
  --output-dir results/analysis/synthetic_simulated_user
```

The analyzer reports inter-model Krippendorff's alpha, bootstrap confidence intervals, parse rates, per-model behavior, pairwise agreement, observable-level diagnostics, and synthetic target accuracy. For cross-condition comparisons use `common_ordinal_alpha` and `common_ordinal_alpha_bootstrap_95_ci`. Native MetricForge totals use interval distance, unlike the two ordinal baselines.

## Validate locally

```powershell
pytest
```

Tests do not invoke model inference.

## Interpretation boundary

These experiments measure agreement across three model raters and accuracy against synthetic targets. They do not measure agreement with human judgments or establish external validity. The raw judgments and complete summaries are retained so readers can inspect results beyond the paper's compact table.
