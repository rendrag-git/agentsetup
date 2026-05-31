# Skill Compatibility

This repo includes public versions of the setup skills and the templates they write.

## Included Setup Skills

- `skills/new-project/SKILL.md`: scaffold a fresh repo into the agent-ready shape.
- `skills/upgrade-project/SKILL.md`: normalize an existing repo without erasing repo-specific rules.
- `skills/upgrade-project/scripts/audit_repo.py`: inspect an existing repo against the expected setup shape.
- `skills/setup-matt-pocock-skills/SKILL.md`: add the `docs/agents/*` compatibility files.
- `skills/setup-matt-pocock-skills/*.md`: seed tracker, triage, and domain-doc templates used by the setup skill.

These are scrubbed public versions. They use placeholders such as `<github-owner>/<repo>`, `<linear-project>`, and `<codex-environment>` instead of personal or organization-specific defaults.

## Downstream Skills This Supports

This setup is meant to support engineering skills such as:

- `to-prd`
- `to-issues`
- `triage`
- `diagnose`
- `tdd`
- architecture review and refactoring skills
- goal-loop skills

Those downstream skills are not bundled here. The point of this repo is the setup pattern they can rely on:

- issue-tracker routing in `docs/agents/issue-tracker.md`
- state vocabulary in `docs/agents/triage-labels.md`
- domain-doc routing in `docs/agents/domain.md`
- durable scope in `GUIDEPOST.md`
- goal-loop helper state in `GOAL.md`
- optional anti-drift scope guards in `scripts/check_scope_guards.py`

## Public Boundary

Do not put private tracker URLs, local filesystem paths, machine names, secrets, or organization-specific defaults in the public skill files.

Keep public files generic and put local details in the repo that uses the setup.
