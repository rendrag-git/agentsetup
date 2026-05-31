# New Project Flow

Use this flow when a repo is new or effectively blank.

## 1. Create The Repo

Create the GitHub repo, choose the default branch, and push the first commit.

Use private or public visibility based on the project. Do not publish private operational details by accident.

## 2. Create Or Confirm The Tracker

Create or confirm the Linear project. Record the routing lines in the Linear project description or project doc:

```text
Repository: <github-owner>/<repo>
Codex environment: <codex-environment>
Default branch: main
```

## 3. Copy Templates

Copy the files from `templates/` into the repo:

- `AGENTS.md`
- `CLAUDE.md`, if Claude Code will be used
- `GOAL.md`
- `GUIDEPOST.md`
- `docs/agents/issue-tracker.md`
- `docs/agents/triage-labels.md`
- `docs/agents/domain.md`
- `scripts/check_scope_guards.py`
- `.github/workflows/scope-guards.yml`

## 4. Fill The Placeholders

At minimum, fill:

- GitHub owner and repo.
- Linear project.
- Default branch.
- Codex environment name, if used.
- Scope owner or decision owner.
- Any known domain-doc layout.

Leave unknown product intent as `NEEDS-USER`. Do not invent scope decisions.

## 5. Verify

Before delegating work:

- Confirm the GitHub remote.
- Confirm the Linear project exists.
- Confirm the routing lines are present in Linear.
- Confirm `docs/agents/*` exists.
- Confirm `AGENTS.md` points to those files.
- Confirm `GUIDEPOST.md` exists.
- Confirm `GOAL.md` says Linear is canonical for live work state.
- Confirm the scope guard script exists and passes as a no-op or configured check.
