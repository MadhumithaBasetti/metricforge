from pathlib import Path

import pytest

from metricforge_exp.cli import build_parser


def test_run_requires_one_dataset_and_explicit_prompt_set() -> None:
    parser = build_parser()
    removed_command = "sync" + "-artifacts"
    assert removed_command not in parser._subparsers._group_actions[0].choices
    args = parser.parse_args(
        [
            "run",
            "--data",
            "dataset.jsonl",
            "--prompt-set",
            "prompts/example",
        ]
    )
    assert args.data == Path("dataset.jsonl")
    assert args.prompt_set == Path("prompts/example")
    assert args.conditions is None
    assert args.concurrency == 4


def test_run_rejects_a_second_dataset_argument() -> None:
    parser = build_parser()
    with pytest.raises(SystemExit):
        parser.parse_args(
            [
                "run",
                "--data",
                "first.jsonl",
                "second.jsonl",
                "--prompt-set",
                "prompts/example",
            ]
        )