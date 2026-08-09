from dataclasses import dataclass

import pytest

from metricforge_exp.io import write_jsonl
from metricforge_exp.runner import DEFAULT_RATER_MODELS, load_items, select_model, select_models


@dataclass
class Model:
    id: str
    name: str


def test_model_resolution_prefers_available_haiku() -> None:
    model_id, _ = select_model(
        [Model("claude-sonnet-4.5", "Claude Sonnet 4.5"), Model("claude-haiku-4.5", "Claude Haiku 4.5")],
        "haiku",
    )
    assert model_id == "claude-haiku-4.5"


def test_model_resolution_rejects_missing_model() -> None:
    with pytest.raises(ValueError, match="no available model"):
        select_model([Model("gpt-5", "GPT-5")], "haiku")


def test_default_raters_resolve_to_three_distinct_models() -> None:
    available = [
        Model("claude-haiku-4.5", "Claude Haiku 4.5"),
        Model("gpt-5-mini", "GPT-5 mini"),
        Model("mai-code-1-flash-picker", "MAI-Code-1-Flash"),
    ]
    resolved, _ = select_models(available, DEFAULT_RATER_MODELS)
    assert resolved == [model.id for model in available]


def test_dataset_must_match_explicit_prompt_set_scenario(tmp_path) -> None:
    path = tmp_path / "items.jsonl"
    write_jsonl(
        path,
        [
            {
                "item_id": "item-1",
                "scenario": "agent_response",
                "dataset": "test",
                "source": "synthetic",
                "evidence": {},
            }
        ],
    )
    with pytest.raises(ValueError, match="prompt set requires 'simulated_user'"):
        load_items(path, "simulated_user")