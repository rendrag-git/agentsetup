# Agent Instructions

## Source Of Truth

- Linear is canonical for work state, blockers, acceptance, and completion.
- GitHub is canonical for code, commits, branches, and PRs.
- `GUIDEPOST.md` is canonical for durable scope.
- `GOAL.md` is helper state for goal loops and evidence pointers.

If Linear and local markdown disagree about current work state, trust Linear.

## Core Rules

- Verify before claiming done. Run the test, check the logs, confirm the output.
- If a fix fails twice, stop and reassess instead of thrashing.
- Preserve user changes. Do not revert or overwrite unrelated work.
- Do not touch shared config, credentials, or deployment state without calling it out first.
- A slice is "done" only when integrated against the running core: a runtime/source module (not a test, not a script) imports and exercises it, or an end-to-end test drives the real entrypoint through it. Slice-test-green alone is not done.

## Agent skills

### Issue Tracker

Issues are tracked in Linear for `<linear-project>`. See `docs/agents/issue-tracker.md`.

### Triage Labels

Use the configured issue-state vocabulary. See `docs/agents/triage-labels.md`.

### Domain Docs

Use the configured domain-doc layout. See `docs/agents/domain.md`.

## Project Guidepost

Read `GUIDEPOST.md` after setup, after durable planning decisions, before major planning pivots, and after completing any major feature, vertical slice, milestone, or goal-loop acceptance item.

Do not edit `GUIDEPOST.md` without explicit human approval. If completed work implies a scope change, report the proposed change instead of quietly updating it.

Use Linear, the configured tracker, or `GOAL.md` for live execution state. Use `GUIDEPOST.md` for the project north star, durable scope boundaries, non-goals, non-negotiables, and locked user decisions.

After a major completion, run a guidepost check and report completed work, evidence, alignment, drift finding, and required action.

## Goal-Loop Conventions

- Read Linear, `GOAL.md`, and `GUIDEPOST.md` at the start of long-running work.
- Keep `/goal` prompts stable and free of mutable issue IDs when possible.
- Put mutable identifiers in Linear, `GOAL.md`, or `docs/agents/issue-tracker.md`.
- Verify before marking acceptance complete.
- If a fix fails twice, stop and reassess.
- Only call a goal complete when the configured tracker and verified evidence agree the goal is finished. Budget exhaustion, elapsed effort, or a plausible final answer are not completion signals.
- If the repo has `scripts/check_scope_guards.py`, run it before extending any roadmap item and on each progress turn. On breach, do not write more code for that item. Record a HALT block in the tracker or `GOAL.md` and stop until the operator responds. The loop may not raise its own budget; only the operator may, by editing `GUIDEPOST.md`.
