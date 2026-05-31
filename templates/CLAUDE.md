# Claude Code Instructions

Read `AGENTS.md` first. This file only adds Claude Code-specific behavior.

## Goal Loops

Claude `/goal` work should be evaluated against transcript-visible evidence and the canonical tracker state.

At the end of each turn, surface the acceptance or progress evidence needed for the evaluator.

## Shared State

- Linear owns live work state.
- `GUIDEPOST.md` owns durable scope.
- `GOAL.md` is helper state, not a duplicate tracker.
