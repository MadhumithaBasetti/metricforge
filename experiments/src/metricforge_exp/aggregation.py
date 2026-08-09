from __future__ import annotations

from collections import defaultdict
from typing import Any


def _weighted_mean(values: dict[str, float], weights: dict[str, float]) -> float | None:
    present = [(value, weights.get(key, 1.0)) for key, value in values.items()]
    denominator = sum(weight for _, weight in present)
    return sum(value * weight for value, weight in present) / denominator if denominator else None


def aggregate_metricforge(
    manifest: dict[str, Any],
    parsed: dict[str, Any],
    aggregation: dict[str, Any],
) -> dict[str, Any]:
    observable_specs = {item["id"]: item for item in manifest["observables"]}
    pattern_values: dict[str, list[float]] = defaultdict(list)
    for observable_id, result in parsed["observables"].items():
        if result["applicable"]:
            pattern_values[observable_specs[observable_id]["pattern_id"]].append(
                float(result["score"])
            )
    patterns = {
        pattern_id: sum(values) / len(values)
        for pattern_id, values in pattern_values.items()
        if values
    }

    cc_patterns: dict[str, dict[str, float]] = defaultdict(dict)
    for pattern_id, value in patterns.items():
        cc_patterns[pattern_id.split(".")[0]][pattern_id] = value

    ccs: dict[str, float] = {}
    pattern_weights = aggregation.get("pattern_weights", {})
    for cc_id, values in cc_patterns.items():
        value = _weighted_mean(values, pattern_weights)
        if value is not None:
            ccs[cc_id] = value

    cc_weights = aggregation.get("cc_weights", {})
    concept_score = _weighted_mean(ccs, cc_weights)
    return {
        "patterns": patterns,
        "ccs": ccs,
        "concept_score": concept_score,
        "applicable_observables": sum(
            1 for result in parsed["observables"].values() if result["applicable"]
        ),
        "total_observables": len(observable_specs),
    }