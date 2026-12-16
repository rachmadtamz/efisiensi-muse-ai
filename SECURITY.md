# Security

- This pack is Markdown skills plus one local validator script
  (`scripts/validate-pack.py`, stdlib; uses PyYAML if present, strict heuristics otherwise). It makes no network calls,
  collects no telemetry, stores no secrets, and installs no binaries,
  hooks, daemons, or background workers.
- Skills instruct Muse to never store secrets, credentials, or other
  people's personal data in memory; to write risk warnings and
  irreversible-action confirmations in full even in the leanest mode; and
  to verify before claiming "done". Those guardrails are part of the
  product and are not removed by any depth or output mode.
- Treat any repository, including this one, as untrusted until inspected:
  read the skills before installing, as you would any agent instructions.
- Report a security problem privately via GitHub private vulnerability
  reporting (repository Security tab) when available; otherwise open an
  issue with "security" in the title and no exploit details. Never include
  real secrets, tokens, or personal data.
