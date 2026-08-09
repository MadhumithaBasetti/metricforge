import json
from pathlib import Path

from metricforge_exp.synthetic import generate_synthetic


def test_generators_create_balanced_unique_sets(tmp_path: Path) -> None:
    for scenario in ("simulated_user", "agent_response"):
        first = generate_synthetic(scenario, tmp_path / f"{scenario}-1.jsonl", 50, 42)
        second = generate_synthetic(scenario, tmp_path / f"{scenario}-2.jsonl", 50, 42)
        assert first == second
        assert len(first) == len({item["item_id"] for item in first}) == 50
        counts: dict[str, int] = {}
        for item in first:
            archetype = item["metadata"]["archetype"]
            counts[archetype] = counts.get(archetype, 0) + 1
            assert item["hidden_targets"]["expected_observables"]
        assert set(counts.values()) == {5}


def test_expected_observables_exist_in_authoritative_manifests(tmp_path: Path) -> None:
    prompts = Path(__file__).resolve().parents[1] / "prompts"
    for scenario, artifact_name in (
        ("simulated_user", "simulated_user_conversation_quality"),
        ("agent_response", "agent_response"),
    ):
        manifest = json.loads(
            (prompts / artifact_name / "judge_manifest.json").read_text(encoding="utf-8")
        )
        valid_ids = {observable["id"] for observable in manifest["observables"]}
        rows = generate_synthetic(scenario, tmp_path / f"{scenario}.jsonl", 50, 42)
        expected_ids = {
            observable_id
            for row in rows
            for observable_id in row["hidden_targets"]["expected_observables"]
        }
        assert expected_ids <= valid_ids