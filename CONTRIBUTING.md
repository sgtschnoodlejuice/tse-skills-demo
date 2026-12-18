# Contributing

## Before you write a skill

Open a **Skill request** issue first. A task deserves a skill when:
- several people repeat it every week, **and**
- a good result depends on how it's done (structure, tone, checks), not only on facts.

If it's only facts (product limits, contact lists, runbooks), write a knowledge-base article and have skills link to it. Don't paste those facts into a SKILL.md, because they go stale there.

## Adding a skill

1. Branch from `main`: `git switch -c skill/<name>`
2. Copy `templates/SKILL.template.md` to `skills/<name>/SKILL.md`. The folder name and the `name:` field must match and be kebab-case.
3. Write the `description` carefully. It decides when Claude uses the skill:
   - say what the skill does, then **"Use when …"** with the phrases people actually type
   - say what it is **not** for if a neighbouring skill covers that
4. Add at least one eval in `evals/<name>-<scenario>/`:
   - `prompt.md`: a realistic request (sanitised)
   - `graders/*.md`: one pass/fail criterion per file, weighted by importance
   - include one case where the skill should hold back (missing info, wrong severity, out of scope)
5. Bump `version` in `.claude-plugin/plugin.json` and add a `CHANGELOG.md` entry.
6. Run the checks:
   ```
   python scripts/validate_skills.py
   claude plugin eval .
   ```
7. Open a PR and fill in the template.

## Editing a skill

Edits follow the same steps. If a teammate reported bad output, turn their example into an eval **first**, confirm it fails, then fix the skill. That way the bug can't come back unnoticed.

## Data rules

Never commit real client names, student or user IDs, payment references, ticket exports or credentials. Use made-up institutions and values.
