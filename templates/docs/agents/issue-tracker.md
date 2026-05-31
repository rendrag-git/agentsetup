# Issue Tracker

Issues, PRDs, blockers, acceptance, and long-running execution state live in Linear.

`GOAL.md` is helper state. `GUIDEPOST.md` owns durable scope.

## Linear

- Project: `<linear-project-name-or-url>`
- Team: `<linear-team-name-or-id>`
- Canonical state: Linear issues and project state

## GitHub

GitHub is code hosting and PR review unless this repo explicitly chooses GitHub Issues.

- Repository: `<github-owner>/<repo>`
- Default branch: `main`

## Codex Routing

Record these lines in the Linear project description or project doc:

```text
Repository: <github-owner>/<repo>
Codex environment: <codex-environment>
Default branch: main
```

Every Codex-ready issue should include:

```text
Repo: <github-owner>/<repo>
```

When tagging Codex, use:

```text
@Codex work on this in <github-owner>/<repo>.
```
