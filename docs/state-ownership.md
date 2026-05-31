# State Ownership

The setup works because each surface has one job.

## Canonical Surfaces

- Linear: live work state, acceptance, blockers, discussion, ownership, and completion.
- GitHub: source code, branches, commits, releases, and PR review.
- `AGENTS.md`: repo-local agent rules.
- `CLAUDE.md`: Claude Code-specific notes, if the repo uses Claude.
- `GOAL.md`: goal-loop helper state, evidence locations, and stable routing pointers.
- `GUIDEPOST.md`: durable product scope, non-goals, non-negotiables, and locked decisions.
- `docs/agents/*`: tracker, label, and domain-doc configuration for engineering skills.
- `CONTEXT.md`: domain language.
- `docs/adr/*`: architecture decisions.

## Conflict Rules

- Linear wins for current work state.
- `GUIDEPOST.md` wins for durable scope.
- ADRs win for recorded architecture decisions.
- `GOAL.md` should point to canonical surfaces instead of duplicating them.
- Chat history is not canonical unless its decisions were copied into the tracker, `GUIDEPOST.md`, `CONTEXT.md`, or an ADR.

## Why `GOAL.md` Is Not The Tracker

Long-running agents need a repo-local helper so they know how to resume work, where evidence belongs, and which surfaces to read first. That does not mean `GOAL.md` should become a second issue tracker.

Keep mutable issue state in Linear. Keep stable repo-side conventions in `GOAL.md`.
