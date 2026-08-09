from __future__ import annotations

import argparse
import asyncio
from pathlib import Path

from .analysis import analyze_results
from .config import load_prompt_set
from .runner import DEFAULT_RATER_MODELS, list_available_models, load_items, run_experiment
from .synthetic import generate_synthetic

ROOT = Path(__file__).resolve().parents[2]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="MetricForge benchmark experiments")
    subparsers = parser.add_subparsers(dest="command", required=True)

    prepare = subparsers.add_parser("prepare", help="Prepare the synthetic datasets")
    prepare.add_argument("--samples", type=int, default=50)
    prepare.add_argument("--seed", type=int, default=42)
    prepare.add_argument("--output-dir", type=Path, default=ROOT / "datasets")

    models = subparsers.add_parser("models", help="List models available to Copilot SDK")
    models.add_argument("--base-directory", type=Path, default=ROOT / "results" / ".copilot-models")

    run = subparsers.add_parser("run", help="Run judge conditions through Copilot SDK")
    run.add_argument("--data", type=Path, required=True, help="One canonical JSONL dataset")
    run.add_argument(
        "--prompt-set",
        type=Path,
        required=True,
        help="Folder containing experiment.json and Markdown prompt templates",
    )
    run.add_argument("--output", type=Path, default=ROOT / "results" / "raw_results.jsonl")
    run.add_argument(
        "--models",
        nargs="+",
        default=list(DEFAULT_RATER_MODELS),
        help="Exact model IDs or substrings; each model is one independent rater",
    )
    run.add_argument(
        "--conditions",
        nargs="+",
        help="Condition names from experiment.json; defaults to all configured conditions",
    )
    run.add_argument("--concurrency", type=int, default=4)
    run.add_argument("--timeout", type=float, default=180.0)
    run.add_argument("--max-items", type=int)
    run.add_argument("--confirm-full-run", action="store_true")

    analyze = subparsers.add_parser("analyze", help="Compute reliability and score summaries")
    analyze.add_argument("--results", type=Path, required=True)
    analyze.add_argument("--data", type=Path, required=True)
    analyze.add_argument("--output-dir", type=Path, default=ROOT / "results" / "analysis")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.command == "prepare":
        output = args.output_dir.resolve()
        generate_synthetic(
            "simulated_user",
            output / "synthetic" / "simulated_user.jsonl",
            args.samples,
            args.seed,
        )
        generate_synthetic(
            "agent_response",
            output / "synthetic" / "agent_response.jsonl",
            args.samples,
            args.seed,
        )
        print(f"Prepared {args.samples} items for each synthetic dataset")
    elif args.command == "models":
        models = asyncio.run(list_available_models(args.base_directory.resolve()))
        for model in models:
            print(f"{model['id']}\t{model['name']}")
    elif args.command == "run":
        prompt_set = load_prompt_set(args.prompt_set)
        items = load_items(args.data.resolve(), prompt_set.scenario)
        if args.max_items is not None:
            items = items[: args.max_items]
        manifest = asyncio.run(
            run_experiment(
                items,
                prompt_set,
                args.output.resolve(),
                tuple(args.models),
                tuple(args.conditions) if args.conditions else None,
                args.concurrency,
                args.timeout,
                confirm_full_run=args.confirm_full_run,
            )
        )
        print(
            f"Completed {manifest['executed_requests']} requests across "
            f"{', '.join(manifest['resolved_models'])}"
        )
    elif args.command == "analyze":
        report = analyze_results(
            args.results.resolve(), [args.data.resolve()], args.output_dir.resolve()
        )
        print(f"Wrote {len(report['groups'])} analysis groups to {args.output_dir.resolve()}")


if __name__ == "__main__":
    main()