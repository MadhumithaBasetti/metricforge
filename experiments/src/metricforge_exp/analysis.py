from __future__ import annotations

import math
from collections import defaultdict
from pathlib import Path
from statistics import mean
from typing import Any

import krippendorff
import numpy as np

from .io import read_jsonl, write_json


def _rank(values: list[float]) -> list[float]:
    order = sorted(range(len(values)), key=values.__getitem__)
    ranks = [0.0] * len(values)
    index = 0
    while index < len(order):
        end = index + 1
        while end < len(order) and values[order[end]] == values[order[index]]:
            end += 1
        rank_value = (index + end - 1) / 2.0 + 1.0
        for position in order[index:end]:
            ranks[position] = rank_value
        index = end
    return ranks


def _pearson(left: list[float], right: list[float]) -> float | None:
    if len(left) < 3 or len(set(left)) < 2 or len(set(right)) < 2:
        return None
    left_mean, right_mean = mean(left), mean(right)
    numerator = sum((a - left_mean) * (b - right_mean) for a, b in zip(left, right))
    denominator = math.sqrt(
        sum((a - left_mean) ** 2 for a in left) * sum((b - right_mean) ** 2 for b in right)
    )
    return numerator / denominator if denominator else None


def _spearman(left: list[float], right: list[float]) -> float | None:
    return _pearson(_rank(left), _rank(right))


def _alpha(matrix: list[list[float]], level: str) -> float | None:
    array = np.asarray(matrix, dtype=float)
    if (
        array.ndim != 2
        or array.shape[0] < 2
        or array.size == 0
        or np.sum(~np.isnan(array)) < 2
    ):
        return None
    # A case with fewer than two ratings contributes no pairs to alpha.
    paired = array[:, np.sum(~np.isnan(array), axis=0) >= 2]
    if len(np.unique(paired[~np.isnan(paired)])) < 2:
        return None
    try:
        value = float(krippendorff.alpha(reliability_data=array, level_of_measurement=level))
        return value if math.isfinite(value) else None
    except (ValueError, ZeroDivisionError):
        return None


def _bootstrap_alpha_ci(
    matrix: list[list[float]],
    level: str,
    seed: int = 42,
    replicates: int = 2000,
) -> list[float] | None:
    array = np.asarray(matrix, dtype=float)
    if array.ndim != 2 or array.shape[1] < 2:
        return None
    rng = np.random.default_rng(seed)
    values: list[float] = []
    for _ in range(replicates):
        indexes = rng.integers(0, array.shape[1], size=array.shape[1])
        value = _alpha(array[:, indexes].tolist(), level)
        if value is not None and math.isfinite(value):
            values.append(value)
    if len(values) < replicates // 2:
        return None
    lower, upper = np.percentile(values, [2.5, 97.5])
    return [float(lower), float(upper)]


def _cluster_bootstrap_alpha_ci(
    matrix: list[list[float]],
    clusters: list[str],
    level: str,
    seed: int = 42,
    replicates: int = 2000,
) -> list[float] | None:
    array = np.asarray(matrix, dtype=float)
    if array.ndim != 2 or array.shape[1] != len(clusters):
        return None
    unique_clusters = sorted(set(clusters))
    if len(unique_clusters) < 2:
        return None
    cluster_indexes = {
        cluster: [index for index, value in enumerate(clusters) if value == cluster]
        for cluster in unique_clusters
    }
    rng = np.random.default_rng(seed)
    values: list[float] = []
    for _ in range(replicates):
        sampled = rng.choice(unique_clusters, size=len(unique_clusters), replace=True)
        indexes = [index for cluster in sampled for index in cluster_indexes[str(cluster)]]
        value = _alpha(array[:, indexes].tolist(), level)
        if value is not None and math.isfinite(value):
            values.append(value)
    if len(values) < replicates // 2:
        return None
    lower, upper = np.percentile(values, [2.5, 97.5])
    return [float(lower), float(upper)]


def _score(row: dict[str, Any]) -> float | None:
    if row.get("status") != "ok":
        return None
    if row.get("response_kind") == "metricforge":
        return row.get("aggregate", {}).get("concept_score")
    return row.get("parsed", {}).get("normalized_score")


def canonical_rows(attempts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Keep the last attempt, including failures, in first-seen key order."""
    latest: dict[tuple[str, str, str], dict[str, Any]] = {}
    for row in attempts:
        latest[(str(row["item_id"]), str(row["condition"]), str(row["model"]))] = row
    return list(latest.values())


def ordinal_scores(scores: np.ndarray) -> np.ndarray:
    """Round normalized scores to five levels, preserving missing values."""
    return np.clip(np.floor(scores * 4.0 + 1.5), 1.0, 5.0)


def analyze_results(result_path: Path, dataset_paths: list[Path], output_dir: Path) -> dict[str, Any]:
    items = {
        row["item_id"]: row for path in dataset_paths for row in read_jsonl(path)
    }
    attempts = list(read_jsonl(result_path))
    rows = canonical_rows(attempts)
    grouped: dict[tuple[str, str, str, str], list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        grouped[(row["scenario"], row["source"], row["dataset"], row["condition"])].append(row)

    summaries: list[dict[str, Any]] = []
    for (scenario, source, dataset, condition), group in sorted(grouped.items()):
        response_kind = group[0].get("response_kind", "holistic")
        raters = sorted({str(row["model"]) for row in group})
        item_ids = sorted({str(row["item_id"]) for row in group})
        lookup = {(str(row["item_id"]), str(row["model"])): row for row in group}
        matrix = [
            [
                float(value) if (value := _score(lookup.get((item_id, rater), {}))) is not None else np.nan
                for item_id in item_ids
            ]
            for rater in raters
        ]
        common_ordinal_matrix = ordinal_scores(np.asarray(matrix)).tolist()
        alpha_level = "interval" if response_kind == "metricforge" else "ordinal"
        bootstrap_clusters = [
            str(items[item_id].get("metadata", {}).get("archetype"))
            for item_id in item_ids
        ]
        alpha_ci = (
            _cluster_bootstrap_alpha_ci(matrix, bootstrap_clusters, alpha_level)
            if source == "synthetic"
            else _bootstrap_alpha_ci(matrix, alpha_level)
        )
        common_ordinal_ci = (
            _cluster_bootstrap_alpha_ci(
                common_ordinal_matrix, bootstrap_clusters, "ordinal"
            )
            if source == "synthetic"
            else _bootstrap_alpha_ci(common_ordinal_matrix, "ordinal")
        )
        valid_scores = [value for row in group if (value := _score(row)) is not None]
        pairwise_models: dict[str, Any] = {}
        for left_index, left in enumerate(raters):
            for right in raters[left_index + 1 :]:
                pairs = [
                    (left_score, right_score)
                    for item_id in item_ids
                    if (left_score := _score(lookup.get((item_id, left), {}))) is not None
                    and (right_score := _score(lookup.get((item_id, right), {}))) is not None
                ]
                pairwise_models[f"{left}__{right}"] = {
                    "pairs": len(pairs),
                    "spearman": (
                        _spearman(
                            [pair[0] for pair in pairs],
                            [pair[1] for pair in pairs],
                        )
                        if pairs
                        else None
                    ),
                    "mean_absolute_difference": (
                        mean(abs(pair[0] - pair[1]) for pair in pairs)
                        if pairs
                        else None
                    ),
                    "exact_agreement": (
                        sum(pair[0] == pair[1] for pair in pairs) / len(pairs)
                        if pairs
                        else None
                    ),
                }
        summary: dict[str, Any] = {
            "scenario": scenario,
            "source": source,
            "dataset": dataset,
            "condition": condition,
            "items": len(item_ids),
            "raters": len(raters),
            "rater_models": raters,
            "responses": len(group),
            "response_kind": response_kind,
            "parse_success_rate": sum(row.get("status") == "ok" for row in group) / len(group),
            "mean_score": mean(valid_scores) if valid_scores else None,
            "score_quantiles": (
                {
                    "p10": float(np.percentile(valid_scores, 10)),
                    "p25": float(np.percentile(valid_scores, 25)),
                    "median": float(np.percentile(valid_scores, 50)),
                    "p75": float(np.percentile(valid_scores, 75)),
                    "p90": float(np.percentile(valid_scores, 90)),
                }
                if valid_scores
                else None
            ),
            "pairwise_models": pairwise_models,
            "krippendorff_alpha": _alpha(matrix, alpha_level),
            "krippendorff_alpha_bootstrap_95_ci": alpha_ci,
            "common_ordinal_alpha": _alpha(common_ordinal_matrix, "ordinal"),
            "common_ordinal_alpha_bootstrap_95_ci": common_ordinal_ci,
            "common_ordinal_mapping": "round(1 + 4 * normalized_score) to bins 1..5",
            "bootstrap_unit": "archetype" if source == "synthetic" else "item",
            "alpha_level": alpha_level,
            "reliability_design": "inter-model agreement",
            "per_model": {
                rater: {
                    "responses": sum(row["model"] == rater for row in group),
                    "parse_success_rate": (
                        sum(row["model"] == rater and row.get("status") == "ok" for row in group)
                        / sum(row["model"] == rater for row in group)
                    ),
                    "mean_score": (
                        mean(scores)
                        if (
                            scores := [
                                score
                                for row in group
                                if row["model"] == rater and (score := _score(row)) is not None
                            ]
                        )
                        else None
                    ),
                }
                for rater in raters
            },
        }
        if response_kind == "metricforge":
            coverages = [
                row["aggregate"]["applicable_observables"] / row["aggregate"]["total_observables"]
                for row in group
                if row.get("status") == "ok" and row.get("aggregate")
            ]
            summary["mean_observable_coverage"] = mean(coverages) if coverages else None
            comparisons = 0
            correct = 0
            for row in group:
                if row.get("status") != "ok" or row["item_id"] not in items:
                    continue
                expected = items[row["item_id"]].get("hidden_targets", {}).get(
                    "expected_observables", {}
                )
                observed = row["parsed"]["observables"]
                for observable_id, expected_score in expected.items():
                    comparisons += 1
                    result = observed.get(observable_id, {})
                    correct += bool(
                        result.get("applicable") and result.get("score") == expected_score
                    )
            summary["synthetic_target_accuracy"] = correct / comparisons if comparisons else None
            summary["synthetic_target_comparisons"] = comparisons
            per_model_targets: dict[str, dict[str, float | int | None]] = {}
            for rater in raters:
                model_comparisons = 0
                model_correct = 0
                for row in group:
                    if row["model"] != rater or row.get("status") != "ok":
                        continue
                    expected = items[row["item_id"]].get("hidden_targets", {}).get(
                        "expected_observables", {}
                    )
                    observed = row["parsed"]["observables"]
                    for observable_id, expected_score in expected.items():
                        model_comparisons += 1
                        result = observed.get(observable_id, {})
                        model_correct += bool(
                            result.get("applicable") and result.get("score") == expected_score
                        )
                per_model_targets[rater] = {
                    "accuracy": (
                        model_correct / model_comparisons if model_comparisons else None
                    ),
                    "comparisons": model_comparisons,
                }
            summary["synthetic_target_accuracy_by_model"] = per_model_targets
            observable_ids = sorted(
                {
                    observable_id
                    for row in group
                    if row.get("status") == "ok"
                    for observable_id in row["parsed"]["observables"]
                }
            )
            observable_alphas: dict[str, float | None] = {}
            applicability_alphas: dict[str, float | None] = {}
            observable_coverage: dict[str, float] = {}
            observable_pass_rates: dict[str, float | None] = {}
            for observable_id in observable_ids:
                observable_matrix = [
                    [
                        (
                            float(result["score"])
                            if (row := lookup.get((item_id, rater)))
                            and row.get("status") == "ok"
                            and (result := row["parsed"]["observables"].get(observable_id))
                            and result.get("applicable")
                            else np.nan
                        )
                        for item_id in item_ids
                    ]
                    for rater in raters
                ]
                observable_alphas[observable_id] = _alpha(observable_matrix, "nominal")
                applicability_matrix = [
                    [
                        (
                            1.0
                            if (row := lookup.get((item_id, rater)))
                            and row.get("status") == "ok"
                            and row["parsed"]["observables"].get(observable_id, {}).get(
                                "applicable"
                            )
                            else 0.0
                        )
                        for item_id in item_ids
                    ]
                    for rater in raters
                ]
                applicability_alphas[observable_id] = _alpha(
                    applicability_matrix, "nominal"
                )
                observable_results = [
                    row["parsed"]["observables"][observable_id]
                    for row in group
                    if row.get("status") == "ok"
                    and observable_id in row["parsed"]["observables"]
                ]
                applicable_results = [
                    result for result in observable_results if result.get("applicable")
                ]
                observable_coverage[observable_id] = (
                    len(applicable_results) / len(observable_results)
                    if observable_results
                    else 0.0
                )
                observable_pass_rates[observable_id] = (
                    mean(float(result["score"]) for result in applicable_results)
                    if applicable_results
                    else None
                )
            finite_alphas = [
                value
                for value in observable_alphas.values()
                if value is not None and math.isfinite(value)
            ]
            summary["per_observable_nominal_alpha"] = observable_alphas
            summary["per_observable_applicability_alpha"] = applicability_alphas
            summary["per_observable_coverage"] = observable_coverage
            summary["per_observable_pass_rate"] = observable_pass_rates
            cc_ids = sorted({observable_id.split(".")[0] for observable_id in observable_ids})
            summary["per_cc_diagnostics"] = {}
            for cc_id in cc_ids:
                cc_observables = [
                    observable_id
                    for observable_id in observable_ids
                    if observable_id.startswith(f"{cc_id}.")
                ]
                reliability_values = [
                    observable_alphas[observable_id]
                    for observable_id in cc_observables
                    if observable_alphas[observable_id] is not None
                ]
                applicability_values = [
                    applicability_alphas[observable_id]
                    for observable_id in cc_observables
                    if applicability_alphas[observable_id] is not None
                ]
                pass_values = [
                    observable_pass_rates[observable_id]
                    for observable_id in cc_observables
                    if observable_pass_rates[observable_id] is not None
                ]
                summary["per_cc_diagnostics"][cc_id] = {
                    "observables": len(cc_observables),
                    "median_score_alpha": (
                        float(np.median(reliability_values))
                        if reliability_values
                        else None
                    ),
                    "median_applicability_alpha": (
                        float(np.median(applicability_values))
                        if applicability_values
                        else None
                    ),
                    "mean_coverage": mean(
                        observable_coverage[observable_id]
                        for observable_id in cc_observables
                    ),
                    "mean_pass_rate": mean(pass_values) if pass_values else None,
                }
            summary["median_observable_alpha"] = (
                float(np.median(finite_alphas)) if finite_alphas else None
            )

        if source == "synthetic":
            per_item = {
                item_id: mean(
                    score
                    for rater in raters
                    if (score := _score(lookup.get((item_id, rater), {}))) is not None
                )
                for item_id in item_ids
                if any(_score(lookup.get((item_id, rater), {})) is not None for rater in raters)
            }
            clean = [score for item_id, score in per_item.items() if not items[item_id]["hidden_targets"]["issue_tags"]]
            flawed = [score for item_id, score in per_item.items() if items[item_id]["hidden_targets"]["issue_tags"]]
            summary["clean_mean_score"] = mean(clean) if clean else None
            summary["flawed_mean_score"] = mean(flawed) if flawed else None
            summary["clean_minus_flawed"] = (
                mean(clean) - mean(flawed) if clean and flawed else None
            )
            summary["clean_flawed_by_model"] = {}
            for rater in raters:
                model_clean: list[float] = []
                model_flawed: list[float] = []
                for item_id in item_ids:
                    score = _score(lookup.get((item_id, rater), {}))
                    if score is None:
                        continue
                    if items[item_id]["hidden_targets"]["issue_tags"]:
                        model_flawed.append(score)
                    else:
                        model_clean.append(score)
                summary["clean_flawed_by_model"][rater] = {
                    "clean_mean": mean(model_clean) if model_clean else None,
                    "flawed_mean": mean(model_flawed) if model_flawed else None,
                    "clean_minus_flawed": (
                        mean(model_clean) - mean(model_flawed)
                        if model_clean and model_flawed
                        else None
                    ),
                }

            archetypes = sorted(
                {
                    str(items[item_id].get("metadata", {}).get("archetype"))
                    for item_id in item_ids
                }
            )
            per_archetype: dict[str, Any] = {}
            for archetype in archetypes:
                archetype_ids = [
                    item_id
                    for item_id in item_ids
                    if str(items[item_id].get("metadata", {}).get("archetype"))
                    == archetype
                ]
                scores = [per_item[item_id] for item_id in archetype_ids if item_id in per_item]
                detail: dict[str, Any] = {
                    "items": len(archetype_ids),
                    "mean_score": mean(scores) if scores else None,
                    "per_model_mean": {
                        rater: (
                            mean(model_scores)
                            if (
                                model_scores := [
                                    score
                                    for item_id in archetype_ids
                                    if (score := _score(lookup.get((item_id, rater), {})))
                                    is not None
                                ]
                            )
                            else None
                        )
                        for rater in raters
                    },
                }
                if response_kind == "metricforge":
                    archetype_comparisons = 0
                    archetype_correct = 0
                    for item_id in archetype_ids:
                        expected = items[item_id]["hidden_targets"].get(
                            "expected_observables", {}
                        )
                        for rater in raters:
                            row = lookup.get((item_id, rater), {})
                            if row.get("status") != "ok":
                                continue
                            observed = row["parsed"]["observables"]
                            for observable_id, expected_score in expected.items():
                                archetype_comparisons += 1
                                result = observed.get(observable_id, {})
                                archetype_correct += bool(
                                    result.get("applicable")
                                    and result.get("score") == expected_score
                                )
                    detail["target_accuracy"] = (
                        archetype_correct / archetype_comparisons
                        if archetype_comparisons
                        else None
                    )
                    detail["target_comparisons"] = archetype_comparisons
                per_archetype[archetype] = detail
            summary["per_archetype"] = per_archetype

        external_associations: dict[str, Any] = {}
        for target_name in ("overall_score", "goal"):
            pooled_pairs: list[tuple[float, float]] = []
            per_model_pairs: dict[str, list[tuple[float, float]]] = {
                rater: [] for rater in raters
            }
            for item_id in item_ids:
                item = items.get(item_id, {})
                target = item.get("hidden_targets", {}).get(target_name)
                if not isinstance(target, (int, float)) or isinstance(target, bool):
                    continue
                scores = [
                    score
                    for rater in raters
                    if (score := _score(lookup.get((item_id, rater), {}))) is not None
                ]
                if scores:
                    pooled_pairs.append((mean(scores), float(target)))
                for rater in raters:
                    score = _score(lookup.get((item_id, rater), {}))
                    if score is not None:
                        per_model_pairs[rater].append((score, float(target)))
            external_associations[target_name] = {
                "pooled_spearman": (
                    _spearman(
                        [pair[0] for pair in pooled_pairs],
                        [pair[1] for pair in pooled_pairs],
                    )
                    if pooled_pairs
                    else None
                ),
                "pooled_pairs": len(pooled_pairs),
                "per_model": {
                    rater: {
                        "spearman": (
                            _spearman(
                                [pair[0] for pair in pairs],
                                [pair[1] for pair in pairs],
                            )
                            if pairs
                            else None
                        ),
                        "pairs": len(pairs),
                    }
                    for rater, pairs in per_model_pairs.items()
                },
            }
        summary["external_associations"] = external_associations
        summary["native_score_spearman"] = external_associations["overall_score"][
            "pooled_spearman"
        ]
        summary["native_score_pairs"] = external_associations["overall_score"][
            "pooled_pairs"
        ]
        summaries.append(summary)

    report = {
        "result_file": result_path.name,
        "attempts": len(attempts),
        "canonical_responses": len(rows),
        "superseded_attempts": len(attempts) - len(rows),
        "groups": summaries,
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    write_json(output_dir / "summary.json", report)
    lines = [
        "# MetricForge Experiment Summary",
        "",
        "Reliability is inter-model agreement across the configured fixed model raters.",
        "",
        "| Scenario | Source | Dataset | Condition | Items | Raters | Parse rate | Mean | Five-level ordinal alpha | Native alpha (scale) | Coverage | Synthetic target accuracy |",
        "|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for summary in summaries:
        display = lambda value: "-" if value is None else f"{value:.3f}"
        lines.append(
            f"| {summary['scenario']} | {summary['source']} | {summary['dataset']} | {summary['condition']} | {summary['items']} | {summary['raters']} | {display(summary['parse_success_rate'])} | {display(summary['mean_score'])} | {display(summary['common_ordinal_alpha'])} | {display(summary['krippendorff_alpha'])} ({summary['alpha_level']}) | {display(summary.get('mean_observable_coverage'))} | {display(summary.get('synthetic_target_accuracy'))} |"
        )
    (output_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return report