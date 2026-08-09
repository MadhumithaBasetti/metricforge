import json
from pathlib import Path

import pytest

from metricforge_exp.config import ConditionConfig, load_prompt_set
from metricforge_exp.prompts import parse_response, render_prompt

PROMPTS = Path(__file__).resolve().parents[1] / "prompts"


def test_hidden_targets_cannot_enter_prompt(tmp_path: Path) -> None:
    evidence = {"visible": "evidence"}
    condition = load_prompt_set(PROMPTS / "simulated_user_conversation_quality").conditions["naive"]
    prompt = render_prompt(condition, evidence)
    assert "visible" in prompt
    assert "hidden_targets" not in prompt


def test_holistic_parser_normalizes_score() -> None:
    condition = load_prompt_set(PROMPTS / "simulated_user_conversation_quality").conditions["naive"]
    parsed = parse_response(condition, '```json\n{"score": 3, "brief_evidence": []}\n```')
    assert parsed["normalized_score"] == 0.5


def test_metricforge_parser_enforces_na_and_domains() -> None:
    condition = ConditionConfig(
        name="custom_observable_judge",
        template=Path("unused.md"),
        parser="metricforge",
    )
    manifest = {
        "observables": [
            {"id": "CC1.P1.O1", "pattern_id": "CC1.P1", "scale": "binary"},
            {"id": "CC2.P1.O1", "pattern_id": "CC2.P1", "scale": "three_point"},
        ]
    }
    raw = json.dumps(
        {
            "observables": {
                "CC1.P1.O1": {"applicable": False, "reasoning": "absent", "score": None},
                "CC2.P1.O1": {"applicable": True, "reasoning": "borderline", "score": 0.5},
            }
        }
    )
    assert parse_response(condition, raw, manifest)["observables"]["CC2.P1.O1"]["score"] == 0.5
    invalid = raw.replace('"score": null', '"score": 0')
    with pytest.raises(ValueError, match="null score"):
        parse_response(condition, invalid, manifest)


def test_all_prompt_set_templates_render_exactly_one_evidence_packet() -> None:
    for prompt_set_name in ("simulated_user_conversation_quality", "agent_response"):
        prompt_set = load_prompt_set(PROMPTS / prompt_set_name)
        for condition in prompt_set.conditions.values():
            prompt = render_prompt(condition, {"sentinel": prompt_set_name})
            assert prompt.count('"sentinel"') == 1
            assert "{{EVIDENCE_JSON}}" not in prompt