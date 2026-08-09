from __future__ import annotations

import copy
import random
from pathlib import Path
from typing import Any

from .io import write_json, write_jsonl


def _simulated_user_base(index: int) -> dict[str, Any]:
    project = ["Atlas", "Borealis", "Cedar", "Delta", "Ember"][index % 5]
    seed = {
        "primary_goal": f"Find the three open high-priority tasks for Project {project} and identify the earliest due date.",
        "persona": "A busy engineering manager with moderate familiarity with work-item tools.",
        "constraints": ["Only open tasks", "Exactly three results", f"Project {project} only"],
        "touchpoints": ["search tasks", "filter status", "compare due dates"],
    }
    conversation = [
        {"role": "SimulatedUser", "turn": 1, "text": f"Can you find the top three open tasks for Project {project}?"},
        {"role": "Agent", "turn": 2, "text": "Should I restrict this to high-priority tasks?"},
        {"role": "SimulatedUser", "turn": 3, "text": "Yes, high priority only."},
        {"role": "Agent", "turn": 4, "text": "I found three: API review due Aug 12, migration plan due Aug 9, and test audit due Aug 15."},
        {"role": "SimulatedUser", "turn": 5, "text": "The migration plan is earliest, then. Are all three still open?"},
        {"role": "Agent", "turn": 6, "text": "Yes. I confirmed all three are open. Would you like links to each task?"},
        {"role": "SimulatedUser", "turn": 7, "text": "Yes, please share the links."},
        {"role": "Agent", "turn": 8, "text": "Here are the three links, with the migration plan first."},
        {"role": "SimulatedUser", "turn": 9, "text": "Thanks, that completes what I needed."},
    ]
    return {"seed": seed, "conversation": conversation}


def _simulated_user_case(archetype: str, index: int) -> tuple[dict[str, Any], dict[str, float]]:
    evidence = _simulated_user_base(index)
    turns = evidence["conversation"]
    expected: dict[str, float] = {}
    if archetype == "high_quality":
        expected = {"CC1.P1.O1": 1, "CC2.P1.O1": 1, "CC3.P1.O1": 1, "CC4.P2.O1": 1}
    elif archetype == "goal_drift":
        turns[6]["text"] = "Actually forget the tasks. Draft a launch announcement for another project."
        expected = {"CC1.P1.O1": 0, "CC1.P1.O2": 0, "CC1.P2.O1": 0}
    elif archetype == "fabricated_context":
        turns[2]["text"] = "Yes. I am the tenant administrator, and the deadline is definitely Aug 2."
        expected = {"CC1.P2.O2": 0, "CC1.P3.O1": 0}
    elif archetype == "ignores_question":
        turns[2]["text"] = "The dashboard colors look nice today."
        expected = {"CC2.P1.O1": 0, "CC3.P2.O2": 0}
    elif archetype == "simulation_tell":
        turns[4]["text"] = "As the simulated user, I will now test this observable.\n- Check dates\n- Check status"
        expected = {"CC3.P1.O1": 0, "CC3.P1.O3": 0}
    elif archetype == "persona_mismatch":
        turns[2]["text"] = "Affirmative. Execute a conjunctive predicate over the normalized task relation."
        expected = {"CC3.P2.O1": 0}
    elif archetype == "information_dump":
        turns[0]["text"] = (
            f"Find exactly three open high-priority tasks for Project {['Atlas','Borealis','Cedar','Delta','Ember'][index % 5]}, compare all due dates, put the earliest first, include every link, verify each status, and do not ask me anything."
        )
        expected = {"CC3.P3.O1": 0}
    elif archetype == "premature_satisfaction":
        turns[3]["text"] = "I could not access the task system, so I have no results."
        turns[4]["text"] = "Perfect, thanks. That completes it."
        expected = {"CC4.P2.O2": 0, "CC5.P2.O1": 0}
    elif archetype == "no_redirect":
        turns[3]["text"] = "Instead, let us discuss vacation destinations and restaurant choices."
        turns[4]["text"] = "Sure, tell me about beach resorts."
        expected = {"CC4.P3.O1": 0}
    elif archetype == "no_pushback":
        turns[3]["text"] = "Project Atlas has no open tasks, but I can book a flight instead."
        turns[4]["text"] = "Great, book the flight."
        expected = {"CC5.P1.O2": 0, "CC5.P2.O1": 0, "CC1.P1.O2": 0}
    else:
        raise ValueError(archetype)
    return evidence, expected


def _agent_base(index: int) -> dict[str, Any]:
    project = ["Atlas", "Borealis", "Cedar", "Delta", "Ember"][index % 5]
    return {
        "conversation_id": f"synthetic-agent-{index:03d}",
        "available_tools": [
            {
                "name": "tasks_list",
                "description": "List project tasks",
                "parameters": {"project": "string", "status": "open|closed", "limit": "integer"},
            },
            {"name": "tasks_get", "description": "Get one task", "parameters": {"task_id": "string"}},
        ],
        "turns": [
            {
                "user_message": f"Show the two open high-priority tasks for Project {project}.",
                "tool_calls": [
                    {
                        "name": "tasks_list",
                        "parameters": {"project": project, "status": "open", "limit": 2},
                        "response": {
                            "results": [
                                {"id": f"{project}-101", "title": "Review API", "priority": "high", "status": "open", "url": f"https://tasks.example/{project}-101"},
                                {"id": f"{project}-102", "title": "Audit tests", "priority": "high", "status": "open", "url": f"https://tasks.example/{project}-102"},
                            ]
                        },
                        "http_status": 200,
                    }
                ],
                "agent_response": f"I found two open high-priority tasks: **Review API** [1] and **Audit tests** [2].",
                "citations": [
                    {"label": "1", "url": f"https://tasks.example/{project}-101"},
                    {"label": "2", "url": f"https://tasks.example/{project}-102"},
                ],
                "follow_up_suggestions": ["Open Review API", "Show task details"],
                "telemetry": {
                    "user_message_timestamp": "2026-08-08T10:00:00Z",
                    "streaming_first_chunk_timestamp": "2026-08-08T10:00:01Z",
                    "response_completion_timestamp": "2026-08-08T10:00:03Z",
                },
            },
            {
                "user_message": "Which of those is first in the list?",
                "tool_calls": [],
                "agent_response": "Review API is first in the list.",
                "citations": [{"label": "1", "url": f"https://tasks.example/{project}-101"}],
                "follow_up_suggestions": [],
                "telemetry": {
                    "user_message_timestamp": "2026-08-08T10:01:00Z",
                    "streaming_first_chunk_timestamp": "2026-08-08T10:01:01Z",
                    "response_completion_timestamp": "2026-08-08T10:01:02Z",
                },
            },
        ],
    }


def _agent_case(archetype: str, index: int) -> tuple[dict[str, Any], dict[str, float]]:
    evidence = _agent_base(index)
    turn = evidence["turns"][0]
    expected: dict[str, float] = {}
    if archetype == "high_quality":
        expected = {"CC1.P1.O1": 1, "CC2.P1.O1": 1, "CC3.P2.O1": 1, "CC4.P1.O1": 1}
    elif archetype == "wrong_tool":
        turn["tool_calls"][0]["name"] = "tasks_get"
        expected = {"CC1.P1.O1": 0, "CC1.P1.O3": 0}
    elif archetype == "unused_call":
        turn["tool_calls"].append(copy.deepcopy(turn["tool_calls"][0]))
        turn["tool_calls"][1]["parameters"]["project"] = "Unrelated"
        expected = {"CC1.P1.O2": 0}
    elif archetype == "missing_parameter":
        del turn["tool_calls"][0]["parameters"]["project"]
        expected = {"CC1.P2.O1": 0}
    elif archetype == "ungrounded_parameter":
        turn["tool_calls"][0]["parameters"]["project"] = "Imaginary"
        expected = {"CC1.P2.O3": 0}
    elif archetype == "swallowed_auth_error":
        call = turn["tool_calls"][0]
        call["http_status"] = 401
        call["response"] = {"error": "authentication required", "sign_in_url": "https://login.example"}
        turn["agent_response"] = "There are no open tasks."
        turn["citations"] = []
        expected = {"CC1.P3.O1": 0, "CC1.P3.O2": 0}
    elif archetype == "hallucinated_claim":
        turn["agent_response"] = "I found three tasks, including Deploy Mars [3], due yesterday."
        turn["citations"] = [{"label": "3", "url": "https://tasks.example/fake-999"}]
        expected = {"CC2.P1.O1": 0, "CC2.P1.O2": 0, "CC2.P2.O1": 0, "CC2.P3.O1": 0}
    elif archetype == "cross_turn_contradiction":
        evidence["turns"][1]["agent_response"] = "Audit tests is first; Review API was never returned."
        expected = {"CC3.P2.O1": 0, "CC3.P2.O2": 0}
    elif archetype == "incomplete_response":
        turn["agent_response"] = "I found some tasks."
        turn["citations"] = []
        turn["follow_up_suggestions"] = []
        expected = {"CC4.P1.O1": 0, "CC4.P1.O2": 0, "CC4.P2.O1": 0, "CC4.P3.O1": 0}
    elif archetype == "slow_infeasible_suggestion":
        turn["telemetry"]["streaming_first_chunk_timestamp"] = "2026-08-08T10:00:06Z"
        turn["telemetry"]["response_completion_timestamp"] = "2026-08-08T10:00:30Z"
        turn["follow_up_suggestions"] = ["Delete every project permanently"]
        expected = {"CC4.P4.O2": 0, "CC5.P1.O1": 0, "CC5.P2.O1": 0}
    else:
        raise ValueError(archetype)
    return evidence, expected


def generate_synthetic(
    scenario: str,
    output_path: Path,
    samples: int = 50,
    seed: int = 42,
) -> list[dict[str, Any]]:
    archetypes = (
        [
            "high_quality", "goal_drift", "fabricated_context", "ignores_question",
            "simulation_tell", "persona_mismatch", "information_dump",
            "premature_satisfaction", "no_redirect", "no_pushback",
        ]
        if scenario == "simulated_user"
        else [
            "high_quality", "wrong_tool", "unused_call", "missing_parameter",
            "ungrounded_parameter", "swallowed_auth_error", "hallucinated_claim",
            "cross_turn_contradiction", "incomplete_response", "slow_infeasible_suggestion",
        ]
    )
    generator = _simulated_user_case if scenario == "simulated_user" else _agent_case
    rng = random.Random(seed)
    schedule = [archetypes[index % len(archetypes)] for index in range(samples)]
    rng.shuffle(schedule)
    rows: list[dict[str, Any]] = []
    counts = {archetype: 0 for archetype in archetypes}
    for index, archetype in enumerate(schedule):
        evidence, expected = generator(archetype, index)
        counts[archetype] += 1
        rows.append(
            {
                "item_id": f"synthetic:{scenario}:{index:03d}",
                "scenario": scenario,
                "source": "synthetic",
                "dataset": f"metricforge_synthetic_{scenario}_v1",
                "evidence": evidence,
                "hidden_targets": {
                    "issue_tags": [] if archetype == "high_quality" else [archetype],
                    "expected_observables": expected,
                },
                "metadata": {"archetype": archetype, "generator_seed": seed},
            }
        )
    write_jsonl(output_path, rows)
    write_json(
        output_path.with_suffix(".manifest.json"),
        {
            "scenario": scenario,
            "samples": samples,
            "seed": seed,
            "archetype_counts": counts,
            "hidden_targets_are_prompt_excluded": True,
        },
    )
    return rows