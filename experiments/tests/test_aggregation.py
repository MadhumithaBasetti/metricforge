import json
from pathlib import Path

import pytest

from metricforge_exp.aggregation import aggregate_metricforge
from metricforge_exp.config import load_prompt_set


PROMPTS = Path(__file__).resolve().parents[1] / "prompts"


def _manifest(name: str) -> dict:
    return json.loads((PROMPTS / name / "judge_manifest.json").read_text(encoding="utf-8"))


def _parsed(manifest: dict, overrides: dict[str, float | None]) -> dict:
    return {
        "observables": {
            observable["id"]: {
                "applicable": overrides.get(observable["id"], 1.0) is not None,
                "reasoning": "test",
                "score": overrides.get(observable["id"], 1.0),
            }
            for observable in manifest["observables"]
        }
    }


def test_simulated_user_uses_applicable_only_means() -> None:
    manifest = _manifest("simulated_user_conversation_quality")
    prompt_set = load_prompt_set(PROMPTS / "simulated_user_conversation_quality")
    result = aggregate_metricforge(
        manifest,
        _parsed(manifest, {"CC1.P1.O1": 0.0, "CC1.P1.O2": None}),
        prompt_set.aggregation,
    )
    assert result["patterns"]["CC1.P1"] == 0.0
    assert result["applicable_observables"] == 24


def test_agent_response_applies_cc_and_cc4_weights() -> None:
    manifest = _manifest("agent_response")
    prompt_set = load_prompt_set(PROMPTS / "agent_response")
    overrides = {
        observable["id"]: (0.0 if observable["cc_id"] in {"CC1", "CC2"} else 1.0)
        for observable in manifest["observables"]
    }
    result = aggregate_metricforge(manifest, _parsed(manifest, overrides), prompt_set.aggregation)
    assert result["concept_score"] == pytest.approx(3 / 7)

    overrides = {
        observable["id"]: (0.0 if observable["pattern_id"] == "CC4.P1" else 1.0)
        for observable in manifest["observables"]
    }
    result = aggregate_metricforge(manifest, _parsed(manifest, overrides), prompt_set.aggregation)
    assert result["ccs"]["CC4"] == pytest.approx(3 / 5)