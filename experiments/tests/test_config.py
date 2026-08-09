from pathlib import Path

from metricforge_exp.config import load_prompt_set


PROMPTS = Path(__file__).resolve().parents[1] / "prompts"


def test_prompt_sets_are_self_contained_and_dynamic() -> None:
    for name, scenario in (
        ("simulated_user_conversation_quality", "simulated_user"),
        ("agent_response", "agent_response"),
    ):
        prompt_set = load_prompt_set(PROMPTS / name)
        assert prompt_set.scenario == scenario
        assert set(prompt_set.conditions) == {"naive", "geval", "metricforge"}
        assert prompt_set.conditions["metricforge"].manifest is not None
        assert len(prompt_set.hash) == 64