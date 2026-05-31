# Domain Docs

Use the single-context domain-doc layout unless this repo is a monorepo.

## Read Before Exploration

- `CONTEXT.md` at the repo root, if present.
- `docs/adr/`, if present.
- `CONTEXT-MAP.md`, if present, to find per-context docs in a multi-context repo.

Proceed silently if these files do not exist. Create them only when the work resolves domain language or architecture decisions.

## Rules

- Use vocabulary from `CONTEXT.md` in issue titles, PRDs, tests, and architecture notes.
- If output contradicts an ADR, flag the conflict explicitly.
- For multi-context repos, read the context-specific `CONTEXT.md` and ADRs for the area being changed.
