"""Rebuild the paper's canonical results and supplementary comparisons offline."""
from __future__ import annotations

from collections import Counter
from itertools import combinations, product
from pathlib import Path
from typing import Any

import numpy as np

from .aggregation import aggregate_metricforge
from .analysis import _alpha, _score, analyze_results, canonical_rows, ordinal_scores
from .config import load_prompt_set
from .io import read_json, read_jsonl, stable_hash, write_json, write_jsonl

ROOT = Path(__file__).resolve().parents[2]
PROMPTS = {
    "agent_response": "agent_response",
    "simulated_user": "simulated_user_conversation_quality",
}


def contrasts(scores: np.ndarray, labels: np.ndarray) -> dict[str, Any]:
    """Compare reference cases with each failure category and all failures pooled."""
    reference = scores[labels == "high_quality"]
    if not len(reference) or len(reference) == len(scores):
        raise ValueError("Score contrasts require both reference and flawed cases")
    result: dict[str, Any] = {"reference_n": len(reference), "reference_mean": float(reference.mean())}
    for label in ["pooled", *sorted(set(labels) - {"high_quality"})]:
        flawed = scores[labels != "high_quality" if label == "pooled" else labels == label]
        differences = reference[:, None] - flawed
        result[label] = {
            "n": len(flawed),
            "gap": float(differences.mean()),
            "win_half_ties": float((differences > 0).mean() + 0.5 * (differences == 0).mean()),
        }
    return result


def observable_counts(rows: list[dict[str, Any]], expected: dict[str, int]) -> dict[str, int]:
    """Count joint matches only when all requested checks were applicable."""
    usable = [r["parsed"]["observables"] for r in rows if r["status"] == "ok"]
    matches = sum(
        all(obs[key]["applicable"] and obs[key]["score"] == score for key, score in expected.items())
        for obs in usable
    )
    return {"planned": len(rows), "usable": len(usable), "matches": matches}


def rebuild(scenario: str) -> None:
    results = ROOT / "results"
    dataset = ROOT / "datasets" / "synthetic" / f"{scenario}.jsonl"
    items = list(read_jsonl(dataset))
    ids = [item["item_id"] for item in items]
    labels = np.array([item["metadata"]["archetype"] for item in items])
    categories = sorted(set(labels))
    if len(set(ids)) != 200 or len(categories) != 10 or set(Counter(labels).values()) != {20}:
        raise ValueError(f"{scenario}: expected ten categories with 20 distinct IDs each")

    output = results / f"synthetic_{scenario}.jsonl"
    run = read_json(output.with_suffix(".manifest.json"))
    prompts = load_prompt_set(ROOT / "prompts" / PROMPTS[scenario])
    if stable_hash(items) != run["dataset_sha256"] or prompts.hash != run["prompt_set_sha256"]:
        raise ValueError(f"{scenario}: dataset or prompt set differs from the saved run")
    models = run["rater_models"]
    methods = run["conditions"]
    attempts = list(read_jsonl(results / "execution_logs" / output.name))
    rows = canonical_rows(attempts)
    lookup = {(r["item_id"], r["condition"], r["model"]): r for r in rows}
    if len(rows) != 1800 or set(lookup) != set(product(ids, methods, models)):
        raise ValueError(f"{scenario}: incomplete or unexpected case/method/model grid")
    for row in attempts:
        final = lookup[row["item_id"], row["condition"], row["model"]]
        if row["prompt_set_sha256"] != run["prompt_set_sha256"] or row["prompt_sha256"] != final["prompt_sha256"]:
            raise ValueError(f"{scenario}: inconsistent prompts in execution log")
        if row is not final and row["status"] != "request_error":
            raise ValueError(f"{scenario}: a returned judgment would be superseded")

    scores = {
        method: np.array([[_score(lookup[i, method, model]) for i in ids] for model in models], dtype=float)
        for method in methods
    }
    complete = np.isfinite(list(scores.values())).all(axis=(0, 1))
    kept = labels[complete]
    if set(kept) != set(categories):
        raise ValueError(f"{scenario}: at least one category has no complete cases")
    matrices = {method: ordinal_scores(raw[:, complete]) for method, raw in scores.items()}
    report: dict[str, Any] = {
        "scenario": scenario,
        "attempts": len(attempts),
        "superseded_request_errors": len(attempts) - len(rows),
        "canonical_statuses": dict(Counter(r["status"] for r in rows)),
        "complete_items": len(kept),
        "complete_by_category": dict(Counter(kept)),
        "methods": {},
        "leave_one_archetype_out": {
            label: {method: _alpha(matrix[:, kept != label], "ordinal")
                    for method, matrix in matrices.items()}
            for label in categories
        },
        "aggregation": {},
    }
    for method, matrix in matrices.items():
        report["methods"][method] = {
            "complete_alpha": _alpha(matrix, "ordinal"),
            "pair_alpha": {f"{models[a]} / {models[b]}": _alpha(matrix[[a, b]], "ordinal")
                           for a, b in combinations(range(len(models)), 2)},
            "item_mean": contrasts(matrix.mean(axis=0), kept),
            "by_model": {model: contrasts(values, kept) for model, values in zip(models, matrix)},
        }

    # The simulator illustration concerns MetricForge alone, so do not require baseline ratings.
    if scenario == "simulated_user":
        expected = {"CC2.P1.O1": 0, "CC1.P1.O1": 1}
        selected = [i for i, label in zip(ids, labels) if label == "ignores_question"]
        report["ignored_question"] = {
            "cases": len(selected),
            "expected": expected,
            "all_models": observable_counts(
                [lookup[i, "metricforge", m] for i in selected for m in models], expected
            ),
            "by_model": {m: observable_counts([lookup[i, "metricforge", m] for i in selected], expected)
                         for m in models},
        }
    else:
        selected = [i for i, label, keep in zip(ids, labels, complete) if keep and label == "missing_parameter"]
        report["missing_parameter"] = {
            "cases": len(selected),
            "top_bin": int((matrices["metricforge"][:, kept == "missing_parameter"] == 5).sum()),
            **observable_counts([lookup[i, "metricforge", m] for i in selected for m in models],
                                {"CC1.P2.O1": 0}),
        }

    report["continuous_metricforge"] = contrasts(scores["metricforge"][:, complete].mean(axis=0), kept)
    manifest_path = prompts.conditions["metricforge"].manifest
    if manifest_path is None:
        raise ValueError(f"{scenario}: missing MetricForge aggregation manifest")
    manifest = read_json(manifest_path)
    matched_ids = [i for i, keep in zip(ids, complete) if keep]
    for variant in ("equal", "flat", "cc_weights", "pattern_weights"):
        values = np.empty((len(models), len(kept)))
        for a, model in enumerate(models):
            for b, item_id in enumerate(matched_ids):
                parsed = lookup[item_id, "metricforge", model]["parsed"]
                if variant == "flat":
                    values[a, b] = np.mean([o["score"] for o in parsed["observables"].values()
                                            if o["applicable"]])
                else:
                    weights = {} if variant == "equal" else {variant: prompts.aggregation[variant]}
                    values[a, b] = aggregate_metricforge(manifest, parsed, weights)["concept_score"]
        ordinal = ordinal_scores(values)
        report["aggregation"][variant] = {
            "alpha": _alpha(ordinal, "ordinal"),
            "pooled": contrasts(ordinal.mean(axis=0), kept)["pooled"],
        }

    folder = results / "analysis" / output.stem
    write_jsonl(output, rows)
    analyze_results(output, [dataset], folder)
    write_json(folder / "supplement.json", report)


if __name__ == "__main__":
    for scenario in PROMPTS:
        rebuild(scenario)
