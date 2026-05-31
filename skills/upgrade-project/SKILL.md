---
name: upgrade-project
description: "Normalize an existing repo into the agent-ready setup without erasing project-specific rules."
---

# Upgrade Project

Upgrade an existing repo to the agent-ready setup while preserving the rules and decisions already present.

## Use When

Use this skill when a repo already has history, code, docs, remotes, issue-tracker references, or project-specific agent instructions.

Use `new-project` only for blank or effectively blank repos.

## Target Shape

- Linear owns live work state.
- GitHub owns code and PR review.
- `AGENTS.md` owns shared agent behavior.
- `CLAUDE.md`, when present, owns Claude Code-specific behavior.
- `GOAL.md` owns goal-loop helper state and evidence pointers.
- `GUIDEPOST.md` owns durable scope and requires explicit approval to change.
- `docs/agents/*` owns skill compatibility configuration.

## Workflow

### 1. Audit

Inspect before writing:

- `git status`
- `git remote -v`
- default branch
- `README.md`
- `AGENTS.md`
- `CLAUDE.md`
- `GOAL.md`
- `GUIDEPOST.md`
- `CONTEXT.md`
- `CONTEXT-MAP.md`
- `docs/agents/`
- `docs/adr/`
- `docs/prd/`
- existing tracker references

Look for conflicts such as:

- GitHub Issues described as canonical when Linear is actually used
- local markdown claiming to be the live work queue
- missing or stale agent-skill routing
- missing guidepost
- `GOAL.md` duplicating tracker state

### 2. Present The Upgrade Plan

Before editing, summarize:

- current repo remote and default branch
- current tracker posture
- existing agent docs
- existing goal-loop docs
- existing guidepost state
- files that need changes
- project-specific rules to preserve

Ask before changing tracker ownership, scope, or existing guidepost decisions.

### 3. Merge, Do Not Replace

When editing existing files:

- update existing sections in place
- do not append duplicate `## Agent skills` blocks
- do not overwrite repo-specific rules
- keep Claude-specific rules in `CLAUDE.md`
- keep shared rules in `AGENTS.md`

### 4. Add Skill Compatibility

Create or update:

- `docs/agents/issue-tracker.md`
- `docs/agents/triage-labels.md`
- `docs/agents/domain.md`

The issue tracker file should say where issues, PRDs, blockers, and acceptance live.

The triage labels file should map the issue states that downstream skills apply.

The domain file should tell agents where to read domain language and ADRs.

### 5. Add Or Update Scope And Goal Files

If `GUIDEPOST.md` is missing, create it from the template and fill only what is known from existing docs, tracker state, or explicit human decisions.

If `GUIDEPOST.md` exists, do not silently change scope, users, non-goals, non-negotiables, or locked decisions.

Update `GOAL.md` so it points to canonical state instead of duplicating it.

### 6. Verify

Before reporting done:

- Run the repo's relevant checks if available.
- Run `git diff --check`.
- Review the final diff.
- Confirm `docs/agents/*` exists.
- Confirm `AGENTS.md` or `CLAUDE.md` references `docs/agents/*`.
- Confirm `GUIDEPOST.md` exists or is intentionally unchanged pending approval.
- Confirm `GOAL.md` treats the tracker as canonical for live work state.
- Confirm tracker and GitHub routing.

Report any skipped verification explicitly.
