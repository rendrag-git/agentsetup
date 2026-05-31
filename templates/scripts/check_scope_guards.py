#!/usr/bin/env python3
"""Mechanical scope guards (anti-drift tripwire).

Soft conventions ("resist scope drift", "keep it focused") get rationalized past:
every over-built slice looks like progress at the time. This check enforces two
properties and exits non-zero on breach, so the loop must halt and escalate.

1. Allocation budget: a subsystem (module-name prefix) may not exceed its
   declared module/line budget.
2. Runtime-import hygiene: offline tooling (eval/proof/calibration/simulator
   code) must not be imported by a runtime entrypoint.

Configure the block below for your project, then wire it into CI. Budgets mirror
the permission-guarded GUIDEPOST.md; raising them is a reviewed diff, never a
loop action. Until configured, this script is a no-op (exit 0).
"""

from __future__ import annotations

import ast
import glob
import os
import sys

# ----------------------------- CONFIG (edit me) -----------------------------
# Package directory containing the flat module files to govern, relative to repo root.
SRC_DIR = "src"  # e.g. "src/myproject" or "myproject"
# Importable package name used to resolve absolute imports (None = relative-only).
PACKAGE = None  # e.g. "myproject"
# Runtime entrypoint module stems to seed reachability from.
RUNTIME_ROOTS = ["server", "main", "app"]
# Per-subsystem budgets, keyed by module-name prefix. Mirror GUIDEPOST.md.
#   {"prefix_": {"max_modules": N, "max_lines": M}}
SUBSYSTEM_BUDGETS: dict[str, dict[str, int]] = {}
# Module stems that must never be reachable from a runtime root.
OFFLINE_TOOLING: set[str] = set()
# ---------------------------------------------------------------------------

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(REPO, SRC_DIR)


def _stems() -> set[str]:
    return {os.path.basename(f)[:-3] for f in glob.glob(os.path.join(PKG, "*.py"))}


def _imports(path: str, mods: set[str]) -> set[str]:
    out: set[str] = set()
    try:
        tree = ast.parse(open(path, encoding="utf-8").read())
    except Exception:
        return out
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            module = node.module or ""
            if node.level >= 1:
                if module and module.split(".")[0] in mods:
                    out.add(module.split(".")[0])
                else:
                    out.update(alias.name for alias in node.names if alias.name in mods)
            elif PACKAGE and module.startswith(PACKAGE):
                parts = module.split(".")
                if len(parts) >= 2 and parts[1] in mods:
                    out.add(parts[1])
                else:
                    out.update(alias.name for alias in node.names if alias.name in mods)
        elif isinstance(node, ast.Import) and PACKAGE:
            for alias in node.names:
                if alias.name.startswith(PACKAGE + "."):
                    qualified = alias.name.split(".")
                    if len(qualified) >= 2 and qualified[1] in mods:
                        out.add(qualified[1])
    return out


def _reachable(mods: set[str]) -> set[str]:
    edges = {module: _imports(os.path.join(PKG, module + ".py"), mods) for module in mods}
    seen: set[str] = set()
    stack = [root for root in RUNTIME_ROOTS if root in mods]
    while stack:
        current = stack.pop()
        if current in seen:
            continue
        seen.add(current)
        stack.extend(edges.get(current, ()))
    return seen


def main() -> int:
    if not SUBSYSTEM_BUDGETS and not OFFLINE_TOOLING:
        print("scope guards: not configured yet (no-op). Set SUBSYSTEM_BUDGETS / OFFLINE_TOOLING.")
        return 0
    mods = _stems()
    failures: list[str] = []

    for prefix, budget in SUBSYSTEM_BUDGETS.items():
        members = sorted(module for module in mods if module.startswith(prefix))
        lines = sum(
            sum(1 for _ in open(os.path.join(PKG, module + ".py"), encoding="utf-8")) for module in members
        )
        if "max_modules" in budget and len(members) > budget["max_modules"]:
            failures.append(
                f"{prefix}* module budget breached: {len(members)} > {budget['max_modules']} "
                f"(extend existing modules or get operator sign-off to raise the budget in GUIDEPOST.md)"
            )
        if "max_lines" in budget and lines > budget["max_lines"]:
            failures.append(f"{prefix}* line budget breached: {lines} > {budget['max_lines']}")

    if OFFLINE_TOOLING:
        runtime = _reachable(mods)
        for module in sorted(OFFLINE_TOOLING & (runtime - set(RUNTIME_ROOTS))):
            failures.append(
                f"offline tooling reached by runtime: {module} is imported on a runtime-reachable path "
                f"(offline eval/proof must not gate live behavior)"
            )

    if failures:
        print("SCOPE GUARD FAILED: the goal loop must HALT and escalate:\n")
        for failure in failures:
            print(f"  - {failure}")
        print("\nWrite a HALT block in your tracker/GOAL.md and stop advancing this item until the operator responds.")
        return 1

    print("scope guards OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
