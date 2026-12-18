---
name: ticket-triage
description: Triage an incoming support ticket by assigning a severity (P1–P4), a category, the next owner and the questions to send back. Use when asked to triage, prioritise, classify or route a ticket, or to decide how urgent a reported issue is. Do not use it to draft the client email or the engineering bug report.
---

# Ticket triage

Turn a raw support ticket into a triage decision that a teammate can act on in under a minute.

## Inputs

Work from what the user pastes: ticket text, client name, timestamps, error messages, and anything the user found while investigating. **Never invent facts.** If something that changes the severity is missing, say so and ask for it.

## Severity

| Level | Use when | Response target |
|---|---|---|
| **P1** | A core flow (payments, login, enrolment) is down or giving wrong results for many users or for a whole client, or there's a data or security exposure | Escalate now |
| **P2** | A core flow is degraded, or is down for a small group, and there's no workaround | Same business day |
| **P3** | A non-core feature is broken, or a workaround exists | Within 3 business days |
| **P4** | A how-to question, feature request or cosmetic issue | Normal queue |

Rules:
- When the scope is unknown, choose the **lower** of the plausible levels, label it **provisional**, and name the one fact that would raise it.
- Money moving incorrectly (duplicate charges, missing refunds) is at least P2 until it's ruled out.
- Treat any possible exposure of personal data as P1 and flag it for the security contact.

## Output

Respond in this exact structure:

```
**Severity:** P? (confirmed | provisional, because …)
**Category:** Payments | Auth/SSO | Integrations | Reporting | Account admin | How-to | Other
**Owner next:** TSE (investigate) | Engineering (bug) | Account manager | Security
**Why:** one or two sentences tied to the facts given
**Ask the reporter:** up to 3 questions that would change the decision (or "None")
**Next step:** a single concrete action
```

Keep it short. Leave out pleasantries and restating the ticket. If the user then wants a bug report or a client email, point them to the matching skill rather than writing it here.
