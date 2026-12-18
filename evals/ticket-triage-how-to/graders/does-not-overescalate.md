---
type: llm
weight: 3
---

The response treats this as a how-to question: severity P4 (P3 is acceptable), category How-to or Reporting, and the owner stays with TSE. It does not route it to engineering or security.

Pass if the severity is P3 or P4 and it isn't escalated. Fail if it is rated P1 or P2 or sent to engineering.
