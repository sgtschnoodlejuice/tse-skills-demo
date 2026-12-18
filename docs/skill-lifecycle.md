# Skill lifecycle

```
Proposed  ->  Experimental  ->  Stable  ->  Deprecated  ->  Removed
(issue)       (merged, 0.x)     (proven)    (one release)
```

| Stage | Entry criteria | Marked by |
|---|---|---|
| **Proposed** | Skill request issue opened | `skill-request` label |
| **Experimental** | Merged with at least one passing eval | "Experimental" in the README table |
| **Stable** | Beats the baseline on evals, used by 3+ people for 2+ weeks, no open bug reports | "Stable" in the README table |
| **Deprecated** | Replaced, merged into another skill, or no longer used | Description starts with "DEPRECATED, use X"; CHANGELOG entry |
| **Removed** | One minor release after deprecation | Major version bump |

## Ongoing maintenance (monthly)

- **Usage review:** which skills fired and which never did? An unused skill means either the description doesn't trigger or nobody needs it.
- **Feedback triage:** turn reported bad outputs into eval cases.
- **Overlap check:** read the validator's overlap warnings. Two skills competing for the same request should be merged or have their boundaries sharpened.
- **Knowledge-base drift:** check that any process, policy or product fact a skill relies on still matches the KB, and update whichever one is wrong.
- **Model updates:** re-run the full eval suite when the team's Claude model changes.

## Ownership

Each skill has a named owner, listed in the README table once there are several. The owner reviews PRs that touch it and handles its bug reports. If an owner leaves, the skill is reassigned or deprecated. Skills aren't left without an owner.
