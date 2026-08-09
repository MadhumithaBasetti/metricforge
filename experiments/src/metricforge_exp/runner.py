from __future__ import annotations

import asyncio
import json
import time
from collections.abc import Iterable
from pathlib import Path
from typing import Any

from copilot import CopilotClient
from copilot.session_events import AssistantMessageData

from .aggregation import aggregate_metricforge
from .config import PromptSetConfig
from .io import append_jsonl, read_json, read_jsonl, stable_hash, write_json
from .prompts import parse_response, render_prompt

DEFAULT_RATER_MODELS = (
    "claude-haiku-4.5",
    "gpt-5-mini",
    "mai-code-1-flash-picker",
)


def select_model(models: Iterable[Any], requested: str) -> tuple[str, list[dict[str, str]]]:
    available = [{"id": model.id, "name": model.name} for model in models]
    exact = [model for model in available if model["id"].lower() == requested.lower()]
    if exact:
        return exact[0]["id"], available
    matches = [
        model
        for model in available
        if requested.lower() in model["id"].lower() or requested.lower() in model["name"].lower()
    ]
    if not matches:
        ids = ", ".join(model["id"] for model in available)
        raise ValueError(f"no available model matches {requested!r}; available models: {ids}")
    matches.sort(key=lambda model: ("haiku" not in model["id"].lower(), len(model["id"])))
    return matches[0]["id"], available


def select_models(models: Iterable[Any], requested: Iterable[str]) -> tuple[list[str], list[dict[str, str]]]:
    model_list = list(models)
    resolved: list[str] = []
    catalog: list[dict[str, str]] = []
    for model_match in requested:
        model_id, catalog = select_model(model_list, model_match)
        if model_id in resolved:
            raise ValueError(f"multiple requested model names resolve to {model_id!r}")
        resolved.append(model_id)
    return resolved, catalog


def load_items(path: Path, expected_scenario: str | None = None) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    seen: set[str] = set()
    for item in read_jsonl(path):
        item_id = str(item["item_id"])
        if item_id in seen:
            raise ValueError(f"duplicate item_id in dataset: {item_id}")
        if expected_scenario is not None and item.get("scenario") != expected_scenario:
            raise ValueError(
                f"dataset item {item_id} has scenario {item.get('scenario')!r}; "
                f"prompt set requires {expected_scenario!r}"
            )
        seen.add(item_id)
        items.append(item)
    return items


def _completed_keys(path: Path) -> set[tuple[str, str, str]]:
    if not path.exists():
        return set()
    return {
        (str(row["item_id"]), str(row["condition"]), str(row["model"]))
        for row in read_jsonl(path)
        if row.get("status") in {"ok", "parse_error"}
    }


async def list_available_models(base_directory: Path) -> list[dict[str, Any]]:
    base_directory.mkdir(parents=True, exist_ok=True)
    async with CopilotClient(mode="empty", base_directory=str(base_directory)) as client:
        return [model.to_dict() for model in await client.list_models()]


async def run_experiment(
    items: list[dict[str, Any]],
    prompt_set: PromptSetConfig,
    output_path: Path,
    model_matches: tuple[str, ...] = DEFAULT_RATER_MODELS,
    condition_names: tuple[str, ...] | None = None,
    concurrency: int = 4,
    timeout_seconds: float = 180.0,
    confirm_full_run: bool = False,
    confirmation_threshold: int = 100,
) -> dict[str, Any]:
    if not model_matches or concurrency < 1:
        raise ValueError("at least one model and concurrency >= 1 are required")
    selected_names = condition_names or tuple(prompt_set.conditions)
    unknown = sorted(set(selected_names) - set(prompt_set.conditions))
    if unknown:
        raise ValueError(
            f"conditions not present in prompt set {prompt_set.prompt_set_id!r}: {unknown}; "
            f"available: {list(prompt_set.conditions)}"
        )
    for item in items:
        if item.get("scenario") != prompt_set.scenario:
            raise ValueError(
                f"dataset item {item.get('item_id')} has scenario {item.get('scenario')!r}; "
                f"prompt set requires {prompt_set.scenario!r}"
            )
    if len(set(selected_names)) != len(selected_names):
        raise ValueError("condition names must be unique")
    dataset_hash = stable_hash(items)
    manifest_path = output_path.with_suffix(".manifest.json")
    if output_path.exists() and manifest_path.exists():
        previous = read_json(manifest_path)
        if previous.get("prompt_set_sha256") != prompt_set.hash:
            raise ValueError("output contains results from a different prompt-set version")
        if previous.get("dataset_sha256") != dataset_hash:
            raise ValueError("output contains results from a different dataset version")
    planned = len(items) * len(selected_names) * len(model_matches)
    if planned > confirmation_threshold and not confirm_full_run:
        raise ValueError(
            f"planned run requires {planned} Copilot requests; rerun with --confirm-full-run"
        )

    manifests = {
        name: read_json(condition.manifest)
        for name, condition in prompt_set.conditions.items()
        if condition.manifest is not None
    }
    system_message = prompt_set.system_template.read_text(encoding="utf-8").strip()
    completed = _completed_keys(output_path)
    base_directory = output_path.parent / ".copilot-runtime"
    base_directory.mkdir(parents=True, exist_ok=True)
    semaphore = asyncio.Semaphore(concurrency)
    write_lock = asyncio.Lock()

    async with CopilotClient(mode="empty", base_directory=str(base_directory)) as client:
        model_ids, model_catalog = select_models(await client.list_models(), model_matches)
        jobs = [
            (item, condition, model_id)
            for item in items
            for condition in selected_names
            for model_id in model_ids
            if (str(item["item_id"]), condition, model_id) not in completed
        ]

        async def execute(item: dict[str, Any], condition: str, model_id: str) -> None:
            scenario = str(item["scenario"])
            condition_config = prompt_set.conditions[condition]
            manifest = manifests.get(condition)
            prompt = render_prompt(condition_config, item["evidence"])
            record: dict[str, Any] = {
                "item_id": item["item_id"],
                "dataset": item["dataset"],
                "source": item["source"],
                "scenario": scenario,
                "condition": condition,
                "response_kind": condition_config.parser,
                "prompt_set": prompt_set.prompt_set_id,
                "prompt_set_sha256": prompt_set.hash,
                "model": model_id,
                "rater": model_id,
                "replicate_design": "one_fixed_call_per_model",
                "prompt_sha256": stable_hash({"system": system_message, "prompt": prompt}),
            }
            started = time.perf_counter()
            async with semaphore:
                try:
                    async with await client.create_session(
                        model=model_id,
                        available_tools=[],
                        system_message={"mode": "replace", "content": system_message},
                        infinite_sessions={"enabled": False},
                        memory={"enabled": False},
                        enable_session_store=False,
                        enable_session_telemetry=False,
                    ) as session:
                        response = await session.send_and_wait(prompt, timeout=timeout_seconds)
                    if response is None or not isinstance(response.data, AssistantMessageData):
                        raise RuntimeError("Copilot returned no final assistant message")
                    raw = response.data.content or ""
                    record["raw_response"] = raw
                    try:
                        parsed = parse_response(condition_config, raw, manifest)
                        record["parsed"] = parsed
                        if condition_config.parser == "metricforge":
                            assert manifest is not None
                            record["aggregate"] = aggregate_metricforge(
                                manifest, parsed, prompt_set.aggregation
                            )
                        record["status"] = "ok"
                    except Exception as error:
                        record["status"] = "parse_error"
                        record["error"] = f"{type(error).__name__}: {error}"
                except Exception as error:
                    record["status"] = "request_error"
                    record["error"] = f"{type(error).__name__}: {error}"
            record["elapsed_seconds"] = time.perf_counter() - started
            async with write_lock:
                append_jsonl(output_path, record)

        await asyncio.gather(*(execute(*job) for job in jobs))

    manifest = {
        "output_file": output_path.name,
        "prompt_set": prompt_set.prompt_set_id,
        "prompt_set_sha256": prompt_set.hash,
        "dataset_sha256": dataset_hash,
        "scenario": prompt_set.scenario,
        "items": len(items),
        "conditions": list(selected_names),
        "rater_models": model_ids,
        "raters": len(model_ids),
        "planned_requests": planned,
        "executed_requests": len(jobs),
        "resumed_requests": planned - len(jobs),
        "model_matches": list(model_matches),
        "resolved_models": model_ids,
        "available_models": model_catalog,
        "replicate_design": "one_fixed_call_per_model",
        "manifest_hashes": {
            name: stable_hash(manifest_value) for name, manifest_value in manifests.items()
        },
    }
    write_json(manifest_path, manifest)
    return manifest