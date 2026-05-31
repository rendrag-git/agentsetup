# Existing Repo Upgrade Flow

Use this flow when a repo already has code, docs, issues, or conventions.

## 1. Audit First

Before writing, inspect:

- Git remotes and default branch.
- Existing `AGENTS.md` and `CLAUDE.md`.
- Existing `README.md`, `GOAL.md`, `GUIDEPOST.md`, and `CONTEXT.md`.
- Existing `docs/agents/`, `docs/adr/`, and `docs/prd/`.
- Existing tracker references.
- Existing scope decisions and non-goals.

## 2. Preserve Repo-Specific Rules

Do not replace local rules with generic templates. Merge the setup shape into what already exists.

If the repo already uses a different tracker, either preserve it or make an explicit decision to move work state.

## 3. Add Skill Context

Add or update:

- `docs/agents/issue-tracker.md`
- `docs/agents/triage-labels.md`
- `docs/agents/domain.md`
- the `## Agent skills` block in `AGENTS.md` or `CLAUDE.md`
- `scripts/check_scope_guards.py` and `.github/workflows/scope-guards.yml` when missing

## 4. Add Goal And Scope Files

Add `GOAL.md` as helper state.

Add `GUIDEPOST.md` if missing. If it already exists, treat changes to scope, non-goals, non-negotiables, or locked decisions as approval-required.

## 5. Verify

Before calling the upgrade done:

- Review the diff.
- Confirm tracker routing.
- Confirm `GUIDEPOST.md` is created or intentionally unchanged.
- Confirm `GOAL.md` does not duplicate the live work queue.
- Confirm scope guards exist and either pass as no-op or reflect the `GUIDEPOST.md` allocation budgets.
- Confirm GitHub and Linear routing.
- Run the repo's normal docs or test checks if available.
