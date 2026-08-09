from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .io import read_json, stable_hash


@dataclass(frozen=True)
class ConditionConfig:
    name: str
    template: Path
    parser: str
    score_key: str | None = None
    manifest: Path | None = None


@dataclass(frozen=True)
class PromptSetConfig:
    prompt_set_id: str
    scenario: str
    root: Path
    system_template: Path
    conditions: dict[str, ConditionConfig]
    aggregation: dict[str, Any]
    raw: dict[str, Any]

    @property
    def hash(self) -> str:
        files = {
            "config": self.raw,
            "system": self.system_template.read_text(encoding="utf-8"),
            "conditions": {
                name: {
                    "template": condition.template.read_text(encoding="utf-8"),
                    "manifest": read_json(condition.manifest) if condition.manifest else None,
                }
                for name, condition in self.conditions.items()
            },
        }
        return stable_hash(files)


def load_prompt_set(root: Path) -> PromptSetConfig:
    root = root.resolve()
    config_path = root / "experiment.json"
    if not config_path.exists():
        raise FileNotFoundError(f"prompt set is missing {config_path}")
    raw = read_json(config_path)
    if not isinstance(raw, dict):
        raise ValueError("experiment.json must contain a JSON object")
    prompt_set_id = raw.get("id")
    scenario = raw.get("scenario")
    system_file = raw.get("system_template")
    condition_values = raw.get("conditions")
    if not all(isinstance(value, str) and value for value in (prompt_set_id, scenario, system_file)):
        raise ValueError("experiment.json requires non-empty id, scenario, and system_template")
    if not isinstance(condition_values, dict) or not condition_values:
        raise ValueError("experiment.json requires at least one condition")

    system_template = root / system_file
    if not system_template.exists():
        raise FileNotFoundError(system_template)
    conditions: dict[str, ConditionConfig] = {}
    for name, value in condition_values.items():
        if not isinstance(value, dict) or value.get("parser") not in {"holistic", "metricforge"}:
            raise ValueError(f"condition {name!r} requires parser holistic or metricforge")
        template = root / str(value.get("template", ""))
        if not template.exists():
            raise FileNotFoundError(template)
        manifest = root / value["manifest"] if value.get("manifest") else None
        if value["parser"] == "metricforge" and (manifest is None or not manifest.exists()):
            raise ValueError(f"condition {name!r} requires an existing manifest")
        score_key = value.get("score_key")
        if value["parser"] == "holistic" and not isinstance(score_key, str):
            raise ValueError(f"condition {name!r} requires score_key")
        conditions[name] = ConditionConfig(
            name=name,
            template=template,
            parser=value["parser"],
            score_key=score_key,
            manifest=manifest,
        )
    aggregation = raw.get("aggregation", {})
    if not isinstance(aggregation, dict):
        raise ValueError("aggregation must be a JSON object")
    return PromptSetConfig(
        prompt_set_id=prompt_set_id,
        scenario=scenario,
        root=root,
        system_template=system_template,
        conditions=conditions,
        aggregation=aggregation,
        raw=raw,
    )