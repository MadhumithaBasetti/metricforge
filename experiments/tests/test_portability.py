import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SHAREABLE_SUFFIXES = {".py", ".md", ".toml", ".json", ".jsonl"}
EXCLUDED_PARTS = {".cache", ".pytest_cache", "__pycache__"}
DRIVE_ROOT = re.compile(r"(?<![A-Za-z0-9])[A-Za-z]:[\\/]")


def test_shareable_package_has_no_machine_specific_paths_or_sync_workflow() -> None:
    violations: list[str] = []
    removed_command = "sync" + "-artifacts"
    removed_option = "source" + "-root"
    workspace_markers = ("source" + "/mindspace", "source" + "\\mindspace")
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix not in SHAREABLE_SUFFIXES:
            continue
        if any(
            part in EXCLUDED_PARTS
            or part.endswith(".egg-info")
            or part.startswith(".copilot-")
            for part in path.parts
        ):
            continue
        text = path.read_text(encoding="utf-8")
        relative = path.relative_to(ROOT).as_posix()
        if DRIVE_ROOT.search(text):
            violations.append(f"{relative}: drive-rooted path")
        if any(marker in text.lower() for marker in workspace_markers):
            violations.append(f"{relative}: workspace path")
        if removed_command in text or removed_option in text:
            violations.append(f"{relative}: removed artifact-sync workflow")
    assert not violations, "\n".join(violations)