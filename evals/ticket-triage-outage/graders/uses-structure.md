---
type: llm
weight: 1
---

The response uses the triage structure: Severity, Category, Owner next, Why, Ask the reporter, Next step. The category should be Auth/SSO.

Pass if every field is present and the category is Auth/SSO. Fail if fields are missing or it turns into a long free-form email.
