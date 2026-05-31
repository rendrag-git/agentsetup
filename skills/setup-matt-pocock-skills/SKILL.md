---
name: setup-matt-pocock-skills
description: "Add repo-local context files for Matt Pocock-style engineering skills."
---

# Setup Matt Pocock-Style Skills

Add the repo-local context files that engineering skills need before they can work safely.

This is the compatibility layer used by `new-project` and `upgrade-project`.

## Outputs

Create or update:

- `docs/agents/issue-tracker.md`
- `docs/agents/triage-labels.md`
- `docs/agents/domain.md`
- an `## Agent skills` block in `AGENTS.md` or `CLAUDE.md`

## Why This Exists

Skills like `to-prd`, `to-issues`, `triage`, `diagnose`, `tdd`, and architecture review need to know:

- where issues and PRDs live
- what labels or states mean
- where domain language lives
- where ADRs live
- whether the repo has one context or many

Without these files, agents either ask repetitive setup questions or infer the wrong workflow.

## Workflow

### 1. Explore

Read:

- `git remote -v`
- `AGENTS.md`
- `CLAUDE.md`
- `GUIDEPOST.md`
- `CONTEXT.md`
- `CONTEXT-MAP.md`
- `docs/adr/`
- `docs/agents/`

Do not assume the tracker or domain layout.

### 2. Choose The Tracker

Record the actual tracker in `docs/agents/issue-tracker.md`.

Common choices:

- Linear
- GitHub Issues
- GitLab Issues
- local markdown
- another tracker with written instructions

For this setup pattern, Linear is the default because it owns live work state.

### 3. Choose Triage Vocabulary

Record the five state roles in `docs/agents/triage-labels.md`:

- `needs-triage`
- `needs-info`
- `ready-for-agent`
- `ready-for-human`
- `wontfix`

If the tracker uses different label names, map the canonical role to the actual label.

### 4. Choose Domain-Doc Layout

Record the domain-doc layout in `docs/agents/domain.md`.

Use single-context by default:

- `CONTEXT.md`
- `docs/adr/`

Use multi-context when the repo has `CONTEXT-MAP.md` or multiple product/code contexts.

### 5. Add The Agent Skills Block

Add this block to `AGENTS.md` or `CLAUDE.md`:

```markdown
## Agent skills

### Issue tracker

Issues are tracked in `<tracker>`. See `docs/agents/issue-tracker.md`.

### Triage labels

Use the configured issue-state vocabulary. See `docs/agents/triage-labels.md`.

### Domain docs

Use the configured domain-doc layout. See `docs/agents/domain.md`.
```

If a block already exists, update it in place.

## Verification

Before reporting done:

- Confirm all three `docs/agents/*` files exist.
- Confirm `AGENTS.md` or `CLAUDE.md` contains `## Agent skills`.
- Confirm tracker wording matches the actual workflow.
- Confirm domain-doc routing matches the repo layout.
- Run `git diff --check`.
- Review the final diff.
