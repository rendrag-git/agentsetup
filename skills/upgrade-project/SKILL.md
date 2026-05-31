---
name: upgrade-project
description: "Normalize an existing repo into the agent-ready setup without erasing project-specific rules."
---

# Upgrade Project

Upgrade an existing repo to the agent-ready setup while preserving the rules and decisions already present.

## Quick Start

Run from the target repo root:

```bash
python3 <path-to-this-skill>/scripts/audit_repo.py .
```

Use the audit to start an interactive upgrade. Do not write until the user confirms the intended tracker/project and which files may be edited.

## Preferred Method

- Linear owns live work state.
- A Linear gatekeeper issue owns the live gate, active acceptance target, blockers, next checkpoint, and completion state when an active goal exists.
- GitHub owns code and PR review.
- `AGENTS.md` owns shared agent behavior.
- `CLAUDE.md`, when present, owns Claude Code-specific behavior.
- `GOAL.md` is a compact local helper for repo-side conventions, tracker pointers, evidence locations, and loop convenience. It is not a duplicate work queue.
- `GUIDEPOST.md` owns durable scope and requires explicit approval to change.
- `docs/agents/*` owns skill compatibility configuration.
- `scripts/check_scope_guards.py` and `.github/workflows/scope-guards.yml` provide anti-drift scope guards; they are no-op until configured.

## Workflow

### 1. Audit

Inspect before changing anything: git remotes/config, GitHub repo status, Codex cloud manual gate status, `AGENTS.md`, `CLAUDE.md`, `GUIDEPOST.md`, `GOAL.md`, `README.md`, `CONTEXT.md`, `CONTEXT-MAP.md`, `docs/agents/`, `docs/adr/`, `docs/prd/`, `.scratch/`, existing Linear references, and tracker wording that says GitHub Issues, local markdown, or another tracker is canonical.

Look for conflicts such as:

- GitHub Issues described as canonical when Linear is actually used
- local markdown claiming to be the live work queue
- missing or stale agent-skill routing
- missing guidepost
- `GOAL.md` duplicating tracker state
- missing anti-drift scope guards
- missing allocation budgets in `GUIDEPOST.md`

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

If no Linear project can be inferred, ask whether to create one.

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

If `GUIDEPOST.md` is missing, create it from the template and fill only what is known from existing docs, tracker state, or explicit human decisions. Use `NEEDS-USER` markers for unknown product intent.

If `GUIDEPOST.md` exists, do not silently change scope, users, non-goals, non-negotiables, or locked decisions.

Update `GOAL.md` so it points to canonical state instead of duplicating it.

### 6. Add Scope Guards

Add `scripts/check_scope_guards.py` and `.github/workflows/scope-guards.yml` when missing.

The script is a no-op until configured. If `GUIDEPOST.md` has allocation budgets, configure the script to mirror them. Do not invent budget numbers.

### 7. Linear

Before claiming completion:

1. Search Linear for the repo project.
2. If missing and user approved creation, create the project.
3. If a root issue or PRD is needed and user approved it, create one.
4. Record Linear identifiers in `docs/agents/issue-tracker.md`, `GOAL.md`, and the relationship section of `GUIDEPOST.md`.

Do not create placeholder work just to fill Linear.

## Verification

Before reporting done:

- Run the repo's relevant checks if available.
- Run `git diff --check`.
- Review the final diff.
- Run `python3 <path-to-this-skill>/scripts/audit_repo.py .`.
- Run `test -f scripts/check_scope_guards.py && python3 scripts/check_scope_guards.py`.
- Confirm `docs/agents/*` exists.
- Confirm `AGENTS.md` or `CLAUDE.md` references `docs/agents/*`.
- Confirm `GUIDEPOST.md` exists or is intentionally unchanged pending approval.
- Confirm `GOAL.md` treats the tracker as canonical for live work state.
- Confirm tracker and GitHub routing.

Report any skipped verification explicitly.
