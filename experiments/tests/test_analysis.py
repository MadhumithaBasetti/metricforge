from pathlib import Path

import numpy as np
import pytest

from metricforge_exp.analysis import _alpha, analyze_results, canonical_rows
from metricforge_exp.io import write_jsonl
from metricforge_exp.supplement import contrasts, observable_counts


def test_retry_with_invalid_response_is_retained_as_missing() -> None:
    key = {"item_id": "case", "condition": "metricforge", "model": "m"}
    failed = {**key, "status": "request_error"}
    invalid = {**key, "status": "parse_error"}
    other = {**key, "model": "other", "status": "ok"}
    assert canonical_rows([failed, other, invalid]) == [invalid, other]


def test_joint_observable_match_keeps_unusable_ratings_in_planned_count() -> None:
    def judgment(answer, goal):
        return {"status": "ok", "parsed": {"observables": {
            "answer": {"applicable": answer is not None, "score": answer},
            "goal": {"applicable": True, "score": goal},
        }}}

    rows = [judgment(0, 1), judgment(0, 0), judgment(None, 1), {"status": "parse_error"}]
    assert observable_counts(rows, {"answer": 0, "goal": 1}) == {
        "planned": 4, "usable": 3, "matches": 1,
    }


def test_pooled_contrast_weights_cases_and_gives_half_credit_for_ties() -> None:
    report = contrasts(np.array([5, 4, 4, 1]), np.array(["high_quality", "a", "a", "b"]))
    assert report["pooled"]["gap"] == 2
    tied = contrasts(np.array([5, 4, 4]), np.array(["high_quality", "high_quality", "a"]))
    assert tied["a"]["win_half_ties"] == 0.75


def test_alpha_is_undefined_when_only_an_unpaired_rating_differs() -> None:
    assert _alpha([[1, 2], [1, np.nan]], "ordinal") is None


def test_analysis_reports_alpha_and_synthetic_separation(tmp_path: Path) -> None:
    data_path = tmp_path / "data.jsonl"
    result_path = tmp_path / "results.jsonl"
    items = [
        {
            "item_id": "clean",
            "scenario": "simulated_user",
            "source": "synthetic",
            "dataset": "test",
            "evidence": {},
            "hidden_targets": {"issue_tags": [], "expected_observables": {}},
        },
        {
            "item_id": "flawed",
            "scenario": "simulated_user",
            "source": "synthetic",
            "dataset": "test",
            "evidence": {},
            "hidden_targets": {"issue_tags": ["fault"], "expected_observables": {}},
        },
    ]
    rows = []
    for model in ("claude-haiku-4.5", "gpt-5-mini", "mai-code-1-flash-picker"):
        for item_id, score in (("clean", 5), ("flawed", 1)):
            rows.append(
                {
                    "item_id": item_id,
                    "scenario": "simulated_user",
                    "source": "synthetic",
                    "dataset": "test",
                    "condition": "naive",
                    "model": model,
                    "status": "ok",
                    "parsed": {"normalized_score": (score - 1) / 4},
                }
            )
    write_jsonl(data_path, items)
    write_jsonl(result_path, rows)
    report = analyze_results(result_path, [data_path], tmp_path / "analysis")
    group = report["groups"][0]
    assert group["krippendorff_alpha"] == 1.0
    assert group["common_ordinal_alpha"] == 1.0
    assert group["raters"] == 3
    assert set(group["per_model"]) == {
        "claude-haiku-4.5",
        "gpt-5-mini",
        "mai-code-1-flash-picker",
    }
    assert group["clean_minus_flawed"] == 1.0
    assert group["score_quantiles"]["median"] == 0.5
    assert group["pairwise_models"][
        "claude-haiku-4.5__gpt-5-mini"
    ]["exact_agreement"] == 1.0
    assert group["clean_flawed_by_model"]["claude-haiku-4.5"]["clean_minus_flawed"] == 1.0
    assert group["per_archetype"]["None"]["items"] == 2
    assert (tmp_path / "analysis" / "summary.md").exists()


def test_alpha_uses_raters_by_units_orientation() -> None:
    nan = float("nan")
    reliability_data = [
        [nan, nan, nan, nan, nan, 3, 4, 1, 2, 1, 1, 3, 3, nan, 3],
        [1, nan, 2, 1, 3, 3, 4, 3, nan, nan, nan, nan, nan, nan, nan],
        [nan, nan, 2, 1, 3, 4, 4, nan, 2, 1, 1, 3, 3, nan, 4],
    ]
    assert _alpha(reliability_data, "nominal") == pytest.approx(0.691358, abs=1e-6)


def test_analysis_uses_latest_retry_attempt(tmp_path: Path) -> None:
    data_path = tmp_path / "data.jsonl"
    result_path = tmp_path / "results.jsonl"
    write_jsonl(
        data_path,
        [
            {
                "item_id": "item-1",
                "scenario": "agent_response",
                "source": "public",
                "dataset": "test",
                "evidence": {},
                "hidden_targets": {},
            }
        ],
    )
    write_jsonl(
        result_path,
        [
            {
                "item_id": "item-1",
                "scenario": "agent_response",
                "source": "public",
                "dataset": "test",
                "condition": "naive",
                "model": "model-a",
                "response_kind": "holistic",
                "status": "request_error",
            },
            {
                "item_id": "item-1",
                "scenario": "agent_response",
                "source": "public",
                "dataset": "test",
                "condition": "naive",
                "model": "model-a",
                "response_kind": "holistic",
                "status": "ok",
                "parsed": {"normalized_score": 0.75},
            },
        ],
    )
    report = analyze_results(result_path, [data_path], tmp_path / "analysis-retry")
    assert report["attempts"] == 2
    assert report["canonical_responses"] == 1
    assert report["superseded_attempts"] == 1
    assert report["groups"][0]["parse_success_rate"] == 1.0