# Agent Instructions

## Source Of Truth

- Linear is canonical for work state, blockers, acceptance, and completion.
- GitHub is canonical for code, commits, branches, and PRs.
- `GUIDEPOST.md` is canonical for durable scope.
- `GOAL.md` is helper state for goal loops and evidence pointers.

If Linear and local markdown disagree about current work state, trust Linear.

## Agent skills

### Issue Tracker

Issues are tracked in Linear for `<linear-project>`. See `docs/agents/issue-tracker.md`.

### Triage Labels

Use the configured issue-state vocabulary. See `docs/agents/triage-labels.md`.

### Domain Docs

Use the configured domain-doc layout. See `docs/agents/domain.md`.

## Project Guidepost

Read `GUIDEPOST.md` before major planning, scope changes, or completion claims.

Do not edit `GUIDEPOST.md` without explicit human approval. If completed work implies a scope change, report the proposed change instead of quietly updating it.

## Goal-Loop Conventions

- Read Linear, `GOAL.md`, and `GUIDEPOST.md` at the start of long-running work.
- Keep `/goal` prompts stable and free of mutable issue IDs when possible.
- Put mutable identifiers in Linear, `GOAL.md`, or `docs/agents/issue-tracker.md`.
- Verify before marking acceptance complete.
- If a fix fails twice, stop and reassess.
