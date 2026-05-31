---
name: new-project
description: "Scaffold a fresh repo with agent-ready docs, tracker routing, goal-loop helpers, and scope guardrails."
---

# New Project

Set up a new repository so future agents can work from stable repo-local context instead of chat memory.

## Use When

Use this skill when starting a repo or when the repo is effectively blank.

For existing repos with real history, use `upgrade-project` instead.

## Outputs

Create or update:

- `AGENTS.md`
- `CLAUDE.md`, if the repo uses Claude Code
- `GOAL.md`
- `GUIDEPOST.md`
- `docs/agents/issue-tracker.md`
- `docs/agents/triage-labels.md`
- `docs/agents/domain.md`

Use the templates in this repo as the starting point.

## Defaults

- Issue tracker: Linear.
- Code host: GitHub.
- GitHub Issues: not canonical unless explicitly chosen.
- Live work state: Linear.
- Durable scope: `GUIDEPOST.md`.
- Goal-loop helper state: `GOAL.md`.
- Skill compatibility files: `docs/agents/*`.
- Codex cloud: manual environment gate. Record the gate, but do not claim the environment exists unless a human created or confirmed it.

## Workflow

### 1. Inspect First

Do not assume the folder is empty.

Check:

- `git status`
- `git remote -v`
- existing `AGENTS.md`, `CLAUDE.md`, `GOAL.md`, and `GUIDEPOST.md`
- existing `docs/agents/`
- existing `CONTEXT.md`, `CONTEXT-MAP.md`, and `docs/adr/`

If meaningful repo-specific rules already exist, stop and switch to `upgrade-project`.

### 2. Confirm Repo Identity

Confirm:

- GitHub owner and repo name
- visibility
- default branch
- whether the repo should use Claude Code, Codex, or both
- Linear project name

Use placeholders until the human confirms unknown values. Do not invent product scope.

### 3. Create Or Confirm Tracker

Create or confirm the Linear project.

Record these routing lines in the Linear project description or project doc:

```text
Repository: <github-owner>/<repo>
Codex environment: <codex-environment>
Default branch: main
```

If the repo uses another tracker, write that explicitly in `docs/agents/issue-tracker.md`.

### 4. Add Skill Compatibility

Create:

- `docs/agents/issue-tracker.md`
- `docs/agents/triage-labels.md`
- `docs/agents/domain.md`

Add an `## Agent skills` block to `AGENTS.md`, and to `CLAUDE.md` if present.

These files are what downstream skills use to avoid rediscovering tracker routing, label vocabulary, and domain-doc layout.

### 5. Add Scope And Goal Files

Create `GUIDEPOST.md` for:

- project north star
- primary users
- in-scope work
- out-of-scope work
- non-negotiables
- locked decisions

Create `GOAL.md` for:

- repo and tracker routing
- goal-loop resume checklist
- evidence locations
- stable references to canonical state

Keep live work state in Linear, not `GOAL.md`.

### 6. Verify

Before reporting done:

- Confirm `docs/agents/*` exists.
- Confirm `AGENTS.md` includes `## Agent skills`.
- Confirm `GOAL.md` says the tracker is canonical for live work state.
- Confirm `GUIDEPOST.md` exists.
- Confirm GitHub remote and default branch when applicable.
- Confirm the Linear project exists when applicable.
- Confirm Linear routing lines are recorded.
- Run `git diff --check`.
- Review the final diff.

Report any skipped verification explicitly.
