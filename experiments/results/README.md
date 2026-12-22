# Results

Each dataset has 200 cases. Twenty follow the reference script without an injected defect. The other 180 cover nine failure types with 20 cases each. These are repeated templates with five project names, not 200 independent scenarios. The counts balance the categories and do not estimate their frequency in production.

## Records and reproducibility

Run `python -m metricforge_exp.supplement` from `experiments` with the package installed. It reads the original [execution logs](execution_logs/), checks dataset and prompt hashes, and regenerates both canonical JSONL files and their analysis directories. It makes no model calls.

Each original log contains 1,804 attempts. Four requests per dataset failed before returning a response and were retried with the same prompt. No usable judgment was replaced. The root JSONL files retain one record for each case, method and model, including outputs that failed parsing or score validation. The run manifests describe the original execution. `summary.json` counts records in the canonical input. `supplement.json` also reports the original attempt and retry counts. Use fresh paths for new experiments.

| Dataset | Planned ratings | Usable | Unusable | Cases with all nine ratings |
|---|---:|---:|---:|---:|
| [Agent response quality](analysis/synthetic_agent_response/supplement.json) | 1,800 | 1,762 | 38 | 162 |
| [Simulated-user conversation quality](analysis/synthetic_simulated_user/supplement.json) | 1,800 | 1,732 | 68 | 135 |

## Agreement and uncertainty

The [agent](analysis/synthetic_agent_response/summary.md) and [simulated-user](analysis/synthetic_simulated_user/summary.md) summaries use available ratings across all 200 cases per dataset. For comparisons across prompts, read the five-level ordinal alpha column. Each case has at least two usable raters per method. Missing scores are not zeros.

To see how the mix of cases affects agreement, we randomly chose ten groups of 20 cases, allowing a group to appear more than once and another to be left out. We repeated this 2,000 times and report the middle 95% of the resulting agreement estimates. The resampling unit is the category, not an individual rating. The intervals describe variation within these templates, not performance on new tasks.

## Supplementary comparisons

For matched comparisons, three models each apply `naive` (direct), `geval` (structured) and `metricforge`. Only cases with all nine usable scores enter these comparisons. `complete_by_category` lists their counts. All comparisons below use the same cases across methods except the explicitly separate ignored-question analysis.

- `methods`: `complete_alpha` uses all three raters and `pair_alpha` uses each pair. `item_mean` averages the three five-level scores for each case. `gap` subtracts the mean for a failure type from the reference mean. `pooled` weights each flawed case equally. `win_half_ties` compares every reference case with every flawed case, giving half credit for a tie. `by_model` repeats the contrasts per rater. `continuous_metricforge` retains the original 0–1 totals.
- `leave_one_archetype_out`: remove one whole category at a time, including the reference category, and recompute agreement on the other nine. MetricForge exceeded structured scoring in all ten simulated-user comparisons but only three of ten agent comparisons. This tests dependence on the case mix, not the effect of removing a synthesis stage.
- `aggregation`: reuse the same check ratings and vary only the scoring rule. `flat` averages applicable checks directly. `equal` retains the hierarchy but removes all weight overrides. `cc_weights` and `pattern_weights` retain only the named overrides. For agent responses, removing the double weights for tool use, grounding and completeness raised matched ordinal alpha from .827 to .854 but narrowed the mean gap from .89 to .72 points. The simulated-user hierarchy already uses equal weights.
- `missing_parameter`: in 18 matched agent traces, 32 of 54 ratings flagged the missing project argument (`CC1.P2.O1`), yet all 54 totals rounded to 5.
- `ignored_question`: this illustration uses only MetricForge outputs, so no baseline rating is required. Across 20 scripted cases, all 53 usable ratings out of 60 failed the answer-attempt check (`CC2.P1.O1`) while passing goal consistency in the final third (`CC1.P1.O1`). Seven Haiku responses were unusable. These judgments concern two particular checks, not overall accuracy or independent human labels.