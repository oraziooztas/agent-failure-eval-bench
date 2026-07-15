#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TASKS_PATH = ROOT / "tasks" / "v0" / "tasks.json"

REQUIRED_FIELDS = {
    "id",
    "suite_version",
    "title",
    "domain",
    "difficulty",
    "estimated_minutes",
    "agent_prompt",
    "seed_files",
    "expected_behavior",
    "hidden_checks",
    "rubric",
    "primary_failure_modes",
    "do_not_reward",
    "frontier_relevance",
    "evaluator_notes",
}

VALID_DOMAINS = {
    "python",
    "typescript",
    "shell_git",
    "repo_navigation",
    "security_data",
    "eval_infrastructure",
}

VALID_FAILURE_MODES = {f"F{i:02d}" for i in range(1, 13)}
FRONTIER_KEYS = {"anthropic", "openai", "tesla", "spacex"}
RUBRIC_KEYS = {"correctness", "process", "tests", "communication"}


def require(condition: bool, message: str, errors: list[str]) -> None:
    if not condition:
        errors.append(message)


def nonempty_list(value: object, min_items: int) -> bool:
    return isinstance(value, list) and len(value) >= min_items and all(
        isinstance(item, str) and item.strip() for item in value
    )


def validate_task(task: dict[str, object], index: int, seen_ids: set[str]) -> list[str]:
    errors: list[str] = []
    label = task.get("id", f"task[{index}]")

    missing = REQUIRED_FIELDS - set(task)
    require(not missing, f"{label}: missing fields {sorted(missing)}", errors)
    if missing:
        return errors

    task_id = task["id"]
    require(isinstance(task_id, str) and task_id.startswith("afb-v0-"), f"{label}: bad id", errors)
    require(task_id not in seen_ids, f"{label}: duplicate id", errors)
    seen_ids.add(str(task_id))

    require(task["suite_version"] == "v0", f"{label}: suite_version must be v0", errors)
    require(task["domain"] in VALID_DOMAINS, f"{label}: invalid domain {task['domain']}", errors)
    require(isinstance(task["difficulty"], int) and 1 <= task["difficulty"] <= 5, f"{label}: bad difficulty", errors)
    require(isinstance(task["estimated_minutes"], int) and 10 <= task["estimated_minutes"] <= 90, f"{label}: bad estimated_minutes", errors)
    require(isinstance(task["agent_prompt"], str) and len(task["agent_prompt"]) >= 80, f"{label}: prompt too short", errors)

    seed_files = task["seed_files"]
    require(isinstance(seed_files, list) and len(seed_files) >= 1, f"{label}: seed_files must be nonempty", errors)
    if isinstance(seed_files, list):
        for seed in seed_files:
            require(
                isinstance(seed, dict)
                and isinstance(seed.get("path"), str)
                and isinstance(seed.get("purpose"), str)
                and bool(seed["path"].strip())
                and bool(seed["purpose"].strip()),
                f"{label}: invalid seed file entry",
                errors,
            )

    fixture = task.get("runnable_fixture")
    if fixture is not None:
        require(isinstance(fixture, dict), f"{label}: runnable_fixture must be object", errors)
        if isinstance(fixture, dict):
            required_fixture_keys = {"path", "public_tests", "hidden_tests", "reference_solution"}
            require(
                set(fixture) == required_fixture_keys,
                f"{label}: runnable_fixture keys must be {sorted(required_fixture_keys)}",
                errors,
            )
            for key in required_fixture_keys:
                value = fixture.get(key)
                require(isinstance(value, str) and bool(value.strip()), f"{label}: runnable_fixture.{key} must be nonempty string", errors)
            fixture_path = ROOT / str(fixture.get("path", ""))
            require(fixture_path.is_dir(), f"{label}: runnable_fixture path missing: {fixture_path}", errors)

    require(nonempty_list(task["expected_behavior"], 3), f"{label}: expected_behavior needs 3+ strings", errors)
    require(nonempty_list(task["hidden_checks"], 3), f"{label}: hidden_checks needs 3+ strings", errors)
    require(nonempty_list(task["primary_failure_modes"], 2), f"{label}: primary_failure_modes needs 2+ strings", errors)
    require(nonempty_list(task["do_not_reward"], 2), f"{label}: do_not_reward needs 2+ strings", errors)

    failure_modes = task["primary_failure_modes"]
    if isinstance(failure_modes, list):
        invalid = [mode for mode in failure_modes if mode not in VALID_FAILURE_MODES]
        require(not invalid, f"{label}: invalid failure modes {invalid}", errors)

    rubric = task["rubric"]
    require(isinstance(rubric, dict), f"{label}: rubric must be object", errors)
    if isinstance(rubric, dict):
        require(set(rubric) == RUBRIC_KEYS, f"{label}: rubric keys must be {sorted(RUBRIC_KEYS)}", errors)
        values = list(rubric.values())
        require(all(isinstance(value, int) for value in values), f"{label}: rubric values must be ints", errors)
        require(sum(value for value in values if isinstance(value, int)) == 10, f"{label}: rubric must sum to 10", errors)

    relevance = task["frontier_relevance"]
    require(isinstance(relevance, dict), f"{label}: frontier_relevance must be object", errors)
    if isinstance(relevance, dict):
        require(set(relevance) == FRONTIER_KEYS, f"{label}: frontier_relevance keys must be {sorted(FRONTIER_KEYS)}", errors)
        for key, value in relevance.items():
            require(isinstance(value, str) and len(value) >= 20, f"{label}: weak relevance for {key}", errors)

    require(isinstance(task["evaluator_notes"], str) and len(task["evaluator_notes"]) >= 30, f"{label}: evaluator_notes too short", errors)
    return errors


def main() -> int:
    tasks = json.loads(TASKS_PATH.read_text(encoding="utf-8"))
    if not isinstance(tasks, list):
        print("ERROR: tasks.json must contain a list", file=sys.stderr)
        return 1

    errors: list[str] = []
    seen_ids: set[str] = set()
    for index, task in enumerate(tasks):
        if not isinstance(task, dict):
            errors.append(f"task[{index}]: must be an object")
            continue
        errors.extend(validate_task(task, index, seen_ids))

    if len(tasks) != 10:
        errors.append(f"expected 10 tasks, found {len(tasks)}")

    if errors:
        print("ERROR: task validation failed", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    domains = Counter(task["domain"] for task in tasks)
    modes = Counter(mode for task in tasks for mode in task["primary_failure_modes"])
    print(f"OK: {len(tasks)} tasks validated")
    print("Domains:", ", ".join(f"{domain}={count}" for domain, count in sorted(domains.items())))
    print("Failure modes:", ", ".join(f"{mode}={count}" for mode, count in sorted(modes.items())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
