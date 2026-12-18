# TSE Skills

Claude Code skills for a Technical Support Engineering team: reusable, tested instructions that make Claude handle support work the team's way.

## Install

```
/plugin marketplace add sgtschnoodlejuice/tse-skills-demo
/plugin install tse-skills-demo@tse-skills-demo
```

To update after a new release, run `/plugin marketplace update tse-skills-demo`.

## Skills

| Skill | Use it to | Status |
|---|---|---|
| [`ticket-triage`](skills/ticket-triage/SKILL.md) | Assign severity, category and owner to an incoming ticket | Stable |

## Repo layout

```
.claude-plugin/     plugin + marketplace manifests (version lives in plugin.json)
skills/<name>/      one folder per skill, each with a SKILL.md
evals/<name>-*/     eval cases: prompt.md + graders/*.md
scripts/            repo health checks (run in CI)
templates/          starting point for new skills
docs/               maintenance policy
```

## Quality gates

Every PR goes through:

1. **`scripts/validate_skills.py`**: checks that manifests are valid, frontmatter is complete, every skill has an eval, the changelog has an entry for the current version, and descriptions don't overlap.
2. **Version-bump check**: any change under `skills/` has to bump `plugin.json`.
3. **Evals**: `claude plugin eval .` runs each case with and without the plugin. A skill earns its place only if it beats the baseline.
4. **Review**: one approval from a maintainer.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) to add or change a skill, and [docs/skill-lifecycle.md](docs/skill-lifecycle.md) for how skills are proposed, reviewed, versioned and retired.
