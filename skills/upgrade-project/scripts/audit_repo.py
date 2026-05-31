#!/usr/bin/env python3
"""Audit whether a repo matches the agent-ready Linear-first project shape."""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path


KEY_FILES = [
    "AGENTS.md",
    "CLAUDE.md",
    "GUIDEPOST.md",
    "GOAL.md",
    "README.md",
    "CONTEXT.md",
    "CONTEXT-MAP.md",
    "docs/agents/issue-tracker.md",
    "docs/agents/triage-labels.md",
    "docs/agents/domain.md",
]


def run_git(repo: Path, *args: str) -> str:
    try:
        return subprocess.check_output(
            ["git", *args],
            cwd=repo,
            text=True,
            stderr=subprocess.STDOUT,
        ).strip()
    except Exception as exc:  # noqa: BLE001 - audit should not fail hard.
        return f"UNAVAILABLE: {exc}"


def run_gh(repo: Path, *args: str) -> str:
    try:
        return subprocess.check_output(
            ["gh", *args],
            cwd=repo,
            text=True,
            stderr=subprocess.STDOUT,
            timeout=15,
        ).strip()
    except Exception as exc:  # noqa: BLE001 - audit should not fail hard.
        return f"UNAVAILABLE: {exc}"


def contains(path: Path, needle: str) -> bool:
    if not path.exists() or not path.is_file():
        return False
    try:
        return needle.lower() in path.read_text(errors="replace").lower()
    except OSError:
        return False


def has_linear_canonical(path: Path) -> bool:
    if not path.exists() or not path.is_file():
        return False
    try:
        text = path.read_text(errors="replace").lower()
    except OSError:
        return False
    return "linear" in text and ("canonical" in text or "source of truth" in text)


def has_github_issues_tracker(path: Path) -> bool:
    if not path.exists() or not path.is_file():
        return False
    try:
        lines = path.read_text(errors="replace").lower().splitlines()
    except OSError:
        return False
    for line in lines:
        if "github issues" not in line:
            continue
        negative = "not github issues" in line or "do not create github issues" in line
        if not negative:
            return True
    return False


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("repo", nargs="?", default=".")
    args = parser.parse_args()

    repo = Path(args.repo).resolve()
    print(f"# Agent-Ready Project Audit: {repo}")
    print()

    print("## Git")
    remotes = run_git(repo, "remote", "-v") or "(no remotes)"
    print(remotes)
    print()

    print("## GitHub")
    visibility = run_gh(repo, "repo", "view", "--json", "visibility", "--jq", ".visibility")
    print(f"- Repository visibility: {visibility}")
    print("- Codex cloud environment: manual gate in Codex settings")
    print()

    print("## Files")
    for rel in KEY_FILES:
        path = repo / rel
        print(f"- [{'x' if path.exists() else ' '}] {rel}")
    print()

    print("## Signals")
    signal_paths = [repo / rel for rel in KEY_FILES if (repo / rel).exists()]
    linear = any(contains(path, "linear") for path in signal_paths)
    github_issues = any(has_github_issues_tracker(path) for path in signal_paths)
    local_markdown = any(contains(path, "local markdown") for path in signal_paths)
    goal_helper = contains(repo / "GOAL.md", "local helper")
    goal_canonical_linear = has_linear_canonical(repo / "GOAL.md")
    guidepost_file = contains(repo / "GUIDEPOST.md", "permission-guarded") or contains(
        repo / "GUIDEPOST.md", "scope charter"
    )
    guidepost_rules = contains(repo / "AGENTS.md", "## Project Guidepost") or contains(
        repo / "CLAUDE.md", "## Project Guidepost"
    )
    agent_skills = contains(repo / "AGENTS.md", "## Agent skills") or contains(repo / "CLAUDE.md", "## Agent skills")
    goal_loop = contains(repo / "AGENTS.md", "## Goal-Loop Conventions") or contains(
        repo / "CLAUDE.md", "Goal-Loop Conventions"
    )
    scope_guard = (repo / "scripts/check_scope_guards.py").exists()
    allocation_budget = contains(repo / "GUIDEPOST.md", "allocation budget")

    print(f"- Linear mentioned: {'yes' if linear else 'no'}")
    print(f"- GitHub Issues mentioned: {'yes' if github_issues else 'no'}")
    print(f"- Local markdown tracker mentioned: {'yes' if local_markdown else 'no'}")
    print(f"- Agent skills block present: {'yes' if agent_skills else 'no'}")
    print(f"- Goal-loop conventions present: {'yes' if goal_loop else 'no'}")
    print(f"- Scope guard script present: {'yes' if scope_guard else 'no'}")
    print(f"- Allocation budgets in GUIDEPOST: {'yes' if allocation_budget else 'no'}")
    print(f"- Project guidepost file present: {'yes' if guidepost_file else 'no'}")
    print(f"- Project guidepost rules present: {'yes' if guidepost_rules else 'no'}")
    print(f"- GOAL.md says local helper: {'yes' if goal_helper else 'no'}")
    print(f"- GOAL.md says Linear canonical: {'yes' if goal_canonical_linear else 'no'}")
    print()

    print("## Likely Work")
    print("- Record the manual Codex cloud environment gate for the GitHub repo.")
    if not linear:
        print("- Add Linear project/tracker references.")
    if github_issues or local_markdown:
        print("- Resolve tracker conflict; preferred default is Linear, not GitHub Issues or local markdown.")
    if not (repo / "docs/agents/issue-tracker.md").exists():
        print("- Create docs/agents/issue-tracker.md.")
    if not (repo / "docs/agents/triage-labels.md").exists():
        print("- Create docs/agents/triage-labels.md.")
    if not (repo / "docs/agents/domain.md").exists():
        print("- Create docs/agents/domain.md.")
    if not agent_skills:
        print("- Add ## Agent skills block to AGENTS.md and/or CLAUDE.md.")
    if not goal_loop:
        print("- Add goal-loop conventions.")
    if not scope_guard:
        print("- Add scripts/check_scope_guards.py + .github/workflows/scope-guards.yml.")
    if (repo / "GUIDEPOST.md").exists() and not allocation_budget:
        print("- Add a Roadmap Allocation Budgets section to GUIDEPOST.md.")
    if not guidepost_file:
        print("- Create GUIDEPOST.md as the permission-guarded project scope charter.")
    if not guidepost_rules:
        print("- Add ## Project Guidepost rules to AGENTS.md and/or CLAUDE.md.")
    if (repo / "GOAL.md").exists() and not goal_canonical_linear:
        print("- Update GOAL.md to state Linear canonical / GOAL.md helper.")
    print()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
