## What changed
<!-- New skill / edit to an existing skill / eval / docs -->

## Why
<!-- The support problem this solves. Link the ticket or Slack thread if there is one. -->

## Trigger check
- **Should trigger on:** <!-- 2–3 example requests -->
- **Should NOT trigger on:** <!-- requests that belong to a neighbouring skill -->

## Testing
- [ ] `python scripts/validate_skills.py` passes
- [ ] Added or updated an eval in `evals/<skill>-*/`
- [ ] Ran `claude plugin eval .` and the with-plugin arm beats the baseline
- [ ] Bumped the version in `.claude-plugin/plugin.json` and added a `CHANGELOG.md` entry

## Data safety
- [ ] Examples and evals contain no real client names, student IDs, payment refs or credentials
