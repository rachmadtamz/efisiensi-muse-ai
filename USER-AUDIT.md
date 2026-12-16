# User-side audit — 2026-12-16 (v0.3.0)

Audited as a new user, not as the author, against the coding-muse-ai
standard and then past it. Findings and fixes:

| # | User side | Found | Fixed |
|---|---|---|---|
| 1 | First 60 seconds | Install prompt below the skill table; no who/why/difference up top | Badges, 60-seconds section, copy-paste install EN+ID at the very top |
| 2 | Quickstart | Only "try mode max" | Quickstart table: say this -> mode/skill -> expected behaviour |
| 3 | Cheat sheet | Triggers scattered across 6 descriptions | CHEATSHEET.md: depth modes, output modes, skill triggers EN+ID |
| 4 | Indonesian users | Summary paragraph only | Full Bahasa Indonesia section: install, modes, first try, honest claims |
| 5 | FAQ/troubleshooting | Four questions inside README | FAQ.md EN+ID: install failure, no-trigger, conflicts, update, uninstall, privacy |
| 6 | End-to-end example | Before/after snippets only | WALKTHROUGH.md: one session from mode switch to memory recall |
| 7 | Source coverage | Attribution named sources, no per-item proof | SOURCE-COVERAGE.md: per-item audit of all five sources, gaps filled |
| 8 | Trust | Evidence existed but scattered; no security note | SECURITY.md, CODE_OF_CONDUCT.md; evidence and honest limits linked up front |
| 9 | GitHub polish | No CI, templates, badges, or docs index | validate-pack workflow (paste-ready), issue + PR templates, dependabot for Actions, badges, docs/README.md index |
| 10 | Validator | None; pack integrity checked by hand | scripts/validate-pack.py: skill set, frontmatter, links, placeholders, version consistency, hard-cap/secret guardrails; deliberate-failure tests prove it rejects a broken pack |
| 11 | Accuracy | Numbers/versions checked against repo | Version consistent in README, badge, CHANGELOG; no measured-100x claim anywhere |
| 12 | Sharpness/overlap | Router owns functions; coding-muse-ai owns coding lifecycle | No duplicate function found; boundary stated in README and FAQ |

Still not proven from here: first-run experience in another person's Muse,
real-user feedback, controlled blind benchmarks. The CI workflow file is
prepared locally (.github/workflows/validate.yml, checkout@v7 +
setup-python@v7); the GitHub App used for pushing lacks the workflows
permission, so the repository owner adds it once via the GitHub web UI —
paste-ready text is in RELEASE-v0.3.0.md. Repository description, topics,
and the release itself likewise need one owner paste each; all texts are
ready in that file.
