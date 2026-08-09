import json
import re
from pathlib import Path

from metricforge_exp.config import load_prompt_set
from metricforge_exp.prompts import render_prompt


PROMPTS = Path(__file__).resolve().parents[1] / "prompts"


def _contract_section(prompt: str) -> str:
    return re.split(r"^## Item To Evaluate$", prompt, maxsplit=1, flags=re.MULTILINE)[0].split(
        "## Output Contract", maxsplit=1
    )[1]


def test_canonical_prompts_are_neutral_binary_and_source_free() -> None:
    cases = (
        ("agent_response", 29),
        ("simulated_user_conversation_quality", 25),
    )
    for folder_name, observable_count in cases:
        folder = PROMPTS / folder_name
        prompt_set = load_prompt_set(folder)
        assert set(prompt_set.conditions) == {"naive", "geval", "metricforge"}

        condition = prompt_set.conditions["metricforge"]
        prompt = condition.template.read_text(encoding="utf-8")
        manifest = json.loads(condition.manifest.read_text(encoding="utf-8"))

        assert prompt.splitlines()[1].startswith("**Instrument version:** 1.1")
        assert not any(marker in prompt for marker in ("Â", "â", "Ã", "�"))
        assert len(re.findall(r"^\| Fail \(0\) \| Pass \(1\) \|$", prompt, re.MULTILINE)) == observable_count
        assert not re.search(r"^\| Example", prompt, re.MULTILINE)
        assert not re.search(r"^## Sources$", prompt, re.MULTILINE | re.IGNORECASE)
        assert "three_point" not in prompt
        assert "0.5" not in prompt
        assert all(observable["scale"] == "binary" for observable in manifest["observables"])

        contract = _contract_section(prompt)
        assert not re.search(r'"applicable"\s*:\s*(true|false)', contract)
        assert not re.search(r'"score"\s*:\s*(0|1|null)', contract)
        assert contract.count("<OBSERVABLE_ID>") == 1

        rendered = render_prompt(condition, {"sentinel": folder_name})
        assert rendered.count('"sentinel"') == 1


def test_only_canonical_prompt_sets_exist() -> None:
    prompt_sets = {path.name for path in PROMPTS.iterdir() if path.is_dir()}
    assert prompt_sets == {"agent_response", "simulated_user_conversation_quality"}