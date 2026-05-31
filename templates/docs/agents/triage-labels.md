# Triage Labels

The engineering workflow uses five canonical state roles. Unless the tracker overrides them, the label string equals the role name.

| Role | Label | Meaning |
| --- | --- | --- |
| `needs-triage` | `needs-triage` | Maintainer needs to evaluate. |
| `needs-info` | `needs-info` | Waiting on reporter. |
| `ready-for-agent` | `ready-for-agent` | Fully specified and ready for agent work. |
| `ready-for-human` | `ready-for-human` | Needs human implementation or judgment. |
| `wontfix` | `wontfix` | Will not be actioned. |

Every triaged issue should have exactly one state role.
