# Guidepost

This file is the permission-guarded project scope charter. Agents must not edit it without explicit user approval.

It is not the live execution tracker. Use Linear, the configured issue tracker, or `GOAL.md` for active gates, blockers, acceptance state, and progress evidence.

## Project North Star

- Outcome: NEEDS-USER
- Primary users: NEEDS-USER
- Primary value: NEEDS-USER
- Done means: NEEDS-USER

## Scope Boundaries

### In Scope

- NEEDS-USER

### Out Of Scope

- NEEDS-USER

### Deferred / Parking Lot

- NEEDS-USER

### Roadmap Allocation Budgets (permission-guarded)

Each roadmap item or subsystem carries a footprint budget. A budget is a tripwire that forces an operator conversation when a subsystem outgrows its allocation, not a target. The goal loop may not raise a budget; only the operator may, by editing this section. The In/Out lists above bound what may be built; this bounds how much, catching drift that grows a permitted item without limit.

- Default for any "later" / few-bullet roadmap item: NEEDS-USER (suggested starting point: 6 source modules, 2,500 source lines).
- Per-subsystem overrides (module-name prefix -> max modules / max lines): NEEDS-USER

Eval, proof, calibration, and simulator scaffolding counts against the owning item's budget; it is not exempt. The mechanical check is `scripts/check_scope_guards.py` (configure it to mirror these numbers; run it in CI and as a goal-loop scope check). On breach the goal loop must HALT and escalate per `AGENTS.md`.

## Non-Negotiables

- Verify before claiming done.
- Preserve user-approved scope boundaries unless the user explicitly changes this file.
- A slice is "done" only when integrated against the running core: a runtime/source module (not a test, not a script) imports and exercises it, or an end-to-end test drives the real entrypoint through it. Slice-test-green alone is not done.
- Promoting any roadmap item to a blocker on final completion requires explicit operator authorization recorded in this file. The goal loop may propose such a gate and must HALT for sign-off; it may not enact, self-resolve, or self-waive a completion blocker.

## Locked Decisions

- NEEDS-USER: Record durable project-scope decisions here with date, decision, and source.

## Relationship To Repo State

- Agent conventions: `AGENTS.md`
- Claude conventions: `CLAUDE.md`
- Execution tracker: Linear project `<linear-project-name-or-url>`
- Goal-loop helper: `GOAL.md`
- Issue tracker routing: `docs/agents/issue-tracker.md`
- Domain vocabulary: `CONTEXT.md` or `CONTEXT-MAP.md`
- Architecture decisions: `docs/adr/`

## Drift Check

Agents must check this guidepost after completing a major feature, vertical slice, milestone, or goal-loop acceptance item.

Each drift check should report:

- completed work and evidence
- alignment with the Project North Star
- whether scope boundaries, non-goals, constraints, or locked decisions changed
- tracker or `GOAL.md` updates needed
- proposed guidepost change, if any

If the completed work implies this file should change, stop and ask for explicit permission before editing it.

## Change Control

Changes to this file require explicit user permission. If an agent believes the guidepost is wrong, stale, or incomplete, it must propose the change and wait.
