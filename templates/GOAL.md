# Goal

Linear is the canonical execution tracker for this repo once configured. `GOAL.md` is a local helper for goal-loop conventions, routing pointers, and evidence locations. It is not the project scope charter and not a duplicate Linear work queue.

Use `GUIDEPOST.md` for the project north star, durable scope boundaries, non-goals, non-negotiables, and locked decisions.

## Canonical Surfaces

- Project guidepost: `GUIDEPOST.md`
- Agent conventions: `AGENTS.md`
- Claude conventions: `CLAUDE.md`
- Engineering issue tracker: Linear project `<linear-project-name-or-url>`
- Goal execution tracker: Linear gatekeeper issue `<none-yet-or-url>` or Linear project `<linear-project-name-or-url>`
- Code hosting: GitHub repo `<repo-url>`
- Repository: `<github-owner>/<repo>`
- Codex environment manual gate: create `<codex-environment>` for `<github-owner>/<repo>` in Codex settings
- Default branch: `main`
- Agent skill config: `docs/agents/`

## Goal-Loop Contract

When a Codex `/goal` is active, re-read the Linear gatekeeper issue first when one exists. Linear owns the live gate, active acceptance target, blockers, next checkpoint, and completion state.

If there is no Linear gatekeeper issue, use the Linear project and this file as helper context. If no external tracker is configured, this file may become the local continuity surface until a tracker is chosen.

Do not mark a goal complete unless the configured tracker and verified evidence agree the goal is done.

## Setup Acceptance

These are bootstrap checks only. Product scope belongs in `GUIDEPOST.md`; live work state belongs in Linear.

- [ ] `AGENTS.md`, `CLAUDE.md`, `GUIDEPOST.md`, `GOAL.md`, and `docs/agents/*.md` exist and describe the same tracker conventions.
- [ ] A Linear project is recorded in `docs/agents/issue-tracker.md` and above.
- [ ] GitHub remote and hosting conventions are recorded.
- [ ] Manual Codex cloud environment gate is recorded; environment existence is checked only after human creation.
- [ ] Linear project docs and Codex-ready issues include explicit repo routing: `Repository: <github-owner>/<repo>`, `Codex environment: <codex-environment>`, `Default branch: main`, and `Repo: <github-owner>/<repo>`.

## Evidence Locations

- NEEDS-USER: Add test commands, deployment checks, artifact paths, screenshots, PRs, or Linear links as they become relevant.

## Resume Checklist

1. Read the Linear project or active gatekeeper issue.
2. Read `GUIDEPOST.md`.
3. Read this file.
4. Check repo status and recent changes.
5. Continue only from verified state.

## Optional Local State

- Optional state DB: `.goal-loop/state.sqlite`
- If used, `.goal-loop/` must stay gitignored.

## Notes

- NEEDS-USER: Confirm the first product goal or Linear gatekeeper issue for this repo.
