from __future__ import annotations

import json
import re
from typing import Any

from .config import ConditionConfig


def render_prompt(
    condition: ConditionConfig,
    evidence: dict[str, Any],
) -> str:
    packet = json.dumps(evidence, indent=2, ensure_ascii=True)
    template = condition.template.read_text(encoding="utf-8")
    placeholder = "{{EVIDENCE_JSON}}"
    if template.count(placeholder) != 1:
        raise ValueError(f"{condition.template} must contain {placeholder} exactly once")
    return template.replace(placeholder, packet)


def extract_json(text: str) -> dict[str, Any]:
    stripped = text.strip()
    fenced = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", stripped, re.DOTALL)
    candidate = fenced.group(1) if fenced else stripped
    if not candidate.startswith("{"):
        start, end = candidate.find("{"), candidate.rfind("}")
        if start < 0 or end <= start:
            raise ValueError("response contains no JSON object")
        candidate = candidate[start : end + 1]
    value = json.loads(candidate)
    if not isinstance(value, dict):
        raise ValueError("response JSON must be an object")
    return value


def parse_response(
    condition: ConditionConfig,
    text: str,
    manifest: dict[str, Any] | None = None,
) -> dict[str, Any]:
    value = extract_json(text)
    if condition.parser == "holistic":
        key = condition.score_key
        assert key is not None
        score = value.get(key)
        if isinstance(score, bool) or not isinstance(score, (int, float)) or not 1 <= score <= 5:
            raise ValueError(f"{key} must be numeric and in [1, 5]")
        value["normalized_score"] = (float(score) - 1.0) / 4.0
        return value

    if condition.parser != "metricforge" or manifest is None:
        raise ValueError("MetricForge parsing requires a judge manifest")
    observables = value.get("observables")
    if not isinstance(observables, dict):
        raise ValueError("MetricForge response must contain an observables object")
    specs = {item["id"]: item for item in manifest["observables"]}
    missing = sorted(set(specs) - set(observables))
    unknown = sorted(set(observables) - set(specs))
    if missing or unknown:
        raise ValueError(f"observable mismatch: missing={missing}, unknown={unknown}")
    for observable_id, result in observables.items():
        if not isinstance(result, dict) or not isinstance(result.get("applicable"), bool):
            raise ValueError(f"{observable_id} must provide boolean applicable")
        score = result.get("score")
        if not result["applicable"]:
            if score is not None:
                raise ValueError(f"{observable_id} must use null score when not applicable")
            continue
        domain = {0.0, 0.5, 1.0} if specs[observable_id]["scale"] == "three_point" else {0.0, 1.0}
        if isinstance(score, bool) or not isinstance(score, (int, float)) or float(score) not in domain:
            raise ValueError(f"{observable_id} score {score!r} is outside {sorted(domain)}")
    return value